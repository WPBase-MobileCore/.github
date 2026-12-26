#!/usr/bin/env python3
"""Validate known app callers against the reusable workflow contracts."""

from __future__ import annotations

import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import yaml


ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
RAW_ROOT = "https://raw.githubusercontent.com/WPBase-MobileCore"
IMMUTABLE_REF = re.compile(r"^(?:[0-9a-f]{40}|v\d+\.\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)$")
CALLERS = {
    "Voyage": ("master", "uwp-ci.yml"),
    "Project-Messages": ("main", "uwp-ci.yml"),
    "Project-Petrichor": ("main", "uwp-ci.yml"),
    "Screenlocker-UWP": ("main", "uwp-ci.yml"),
    "Project-Goofish": ("main", "ci.yml"),
    "NovReader-UWP": ("main", "ci.yml"),
    "NovelGenerator-UWP": ("main", "ci.yml"),
    "AgentsAnywhere-UWP": ("main", "ci.yml"),
}


def load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name}: workflow must be a mapping")
    return data


def triggers(workflow: dict) -> dict:
    # PyYAML 1.1 parses the unquoted key "on" as boolean True.
    value = workflow.get("on", workflow.get(True, {}))
    return value if isinstance(value, dict) else {}


def fetch_text(url: str) -> str:
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            request = Request(url, headers={"User-Agent": "mobilecore-caller-contract-validator"})
            with urlopen(request, timeout=20) as response:
                return response.read().decode("utf-8")
        except (HTTPError, URLError, TimeoutError) as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(attempt + 1)
    raise RuntimeError(f"Could not fetch {url}: {last_error}")


def validate_local_references(errors: list[str]) -> None:
    for path in sorted(WORKFLOWS.glob("*.yml")):
        workflow = load_yaml(path)
        for job_id, job in (workflow.get("jobs") or {}).items():
            uses = job.get("uses") if isinstance(job, dict) else None
            if not isinstance(uses, str) or not uses.startswith("./"):
                continue
            target = ROOT / uses.removeprefix("./")
            if not target.is_file():
                errors.append(f"{path.name}: job {job_id} references missing {uses}")


def validate_release_passthrough(errors: list[str]) -> None:
    release = load_yaml(WORKFLOWS / "uwp-release.yml")
    build = (release.get("jobs") or {}).get("build") or {}
    if (build.get("with") or {}).get("msbuild-path") != "${{ inputs.msbuild-path }}":
        errors.append("uwp-release.yml: build job must pass msbuild-path through to uwp-ci.yml")


def validate_caller(
    repo: str,
    branch: str,
    ci_file: str,
    schemas: dict[str, dict],
    errors: list[str],
) -> int:
    checked = 0
    for filename in (ci_file, "release.yml"):
        url = f"{RAW_ROOT}/{repo}/{branch}/.github/workflows/{filename}"
        try:
            workflow = yaml.safe_load(fetch_text(url))
        except (RuntimeError, yaml.YAMLError) as exc:
            errors.append(f"{repo}/{filename}: {exc}")
            continue
        if not isinstance(workflow, dict):
            errors.append(f"{repo}/{filename}: workflow must be a mapping")
            continue
        for job_id, job in (workflow.get("jobs") or {}).items():
            if not isinstance(job, dict):
                continue
            uses = job.get("uses")
            if not isinstance(uses, str) or "WPBase-MobileCore/.github/" not in uses:
                continue
            target, _, ref = uses.partition("@")
            workflow_name = Path(target).name
            schema = schemas.get(workflow_name)
            if schema is None:
                errors.append(f"{repo}/{filename}: unknown reusable workflow {target}")
                continue
            checked += 1
            if not IMMUTABLE_REF.fullmatch(ref):
                errors.append(
                    f"{repo}/{filename}: job {job_id} must pin a full commit SHA or version tag, got {ref!r}"
                )
            call = schema.get("workflow_call") or {}
            inputs = call.get("inputs") or {}
            secrets = call.get("secrets") or {}
            provided_inputs = job.get("with") or {}
            if not isinstance(provided_inputs, dict):
                errors.append(f"{repo}/{filename}: job {job_id} inputs must be a mapping")
                provided_inputs = {}
            unknown = sorted(set(provided_inputs) - set(inputs))
            if unknown:
                errors.append(f"{repo}/{filename}: job {job_id} has unknown inputs: {', '.join(unknown)}")
            missing = sorted(name for name, spec in inputs.items() if spec.get("required") and name not in provided_inputs)
            if missing:
                errors.append(f"{repo}/{filename}: job {job_id} is missing required inputs: {', '.join(missing)}")
            provided_secrets = job.get("secrets")
            if provided_secrets != "inherit":
                provided_secrets = provided_secrets or {}
                if not isinstance(provided_secrets, dict):
                    errors.append(f"{repo}/{filename}: job {job_id} secrets must be a mapping or inherit")
                    provided_secrets = {}
                unknown_secrets = sorted(set(provided_secrets) - set(secrets))
                if unknown_secrets:
                    errors.append(
                        f"{repo}/{filename}: job {job_id} has unknown secrets: {', '.join(unknown_secrets)}"
                    )
                missing_secrets = sorted(
                    name for name, spec in secrets.items() if spec.get("required") and name not in provided_secrets
                )
                if missing_secrets:
                    errors.append(
                        f"{repo}/{filename}: job {job_id} is missing required secrets: {', '.join(missing_secrets)}"
                    )
    return checked


def main() -> int:
    errors: list[str] = []
    schemas: dict[str, dict] = {}
    for name in ("uwp-ci.yml", "uwp-release.yml"):
        workflow = load_yaml(WORKFLOWS / name)
        call = triggers(workflow).get("workflow_call")
        if not isinstance(call, dict):
            errors.append(f"{name}: missing workflow_call contract")
            continue
        msbuild_path = (call.get("inputs") or {}).get("msbuild-path")
        if not isinstance(msbuild_path, dict) or msbuild_path.get("required") or msbuild_path.get("default") != "":
            errors.append(f"{name}: msbuild-path must be optional with an empty-string default")
        schemas[name] = {"workflow_call": call}
    validate_local_references(errors)
    validate_release_passthrough(errors)
    checked = 0
    for repo, (branch, ci_file) in CALLERS.items():
        checked += validate_caller(repo, branch, ci_file, schemas, errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {checked} reusable workflow calls across {len(CALLERS)} caller repositories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
