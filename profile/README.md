# WPBase-MobileCore

**Windows Phone / Windows 10 Mobile 第三方应用与服务生态 · Public Beta**

MobileCore 为 Windows Phone、Windows 10 Mobile 与 UWP 应用提供账号、应用分发、
社交和可选 SDK。生态既保留独立客户端的产品身份，也通过公开 HTTP API、开发者
文档和 UWP SDK 支持第三方接入。

[English](#english) · [开发者文档](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/) ·
[账号中心](https://api.mobilecore.win/account) · [Live Store](https://store.wpbase.org/)

## 公开项目

| 项目 | 内容 |
| --- | --- |
| [MobileCore SDK](https://github.com/WPBase-MobileCore/MobileCore-SDK) | 可选 UWP 客户端库、示例、协议与兼容性资料；最低声明 10.0.10240.0，支持 ARM32 / x86 构建 |
| [MobileCore Docs Public](https://github.com/WPBase-MobileCore/MobileCore-Docs-Public) | 公开 HTTP API、OAuth、WP8.x 与客户端接入指南，附 OpenAPI 与 Postman |
| [Petrichor](https://github.com/WPBase-MobileCore/Project-Petrichor) | 独立 Windows UWP 客户端 |
| [Messages](https://github.com/WPBase-MobileCore/Project-Messages) | 独立 Windows UWP 消息客户端 |
| [NovReader](https://github.com/WPBase-MobileCore/NovReader-UWP) | Windows UWP 阅读客户端 |
| [NovelGenerator](https://github.com/WPBase-MobileCore/NovelGenerator-UWP) | Windows UWP 小说生成客户端 |
| [Goofish](https://github.com/WPBase-MobileCore/Project-Goofish) | Windows UWP 移动客户端 |
| [Agents Anywhere](https://github.com/WPBase-MobileCore/AgentsAnywhere-UWP) | Windows UWP 移动客户端与协议测试 |
| [Screenlocker](https://github.com/WPBase-MobileCore/Screenlocker-UWP) | Windows UWP 锁屏工具 |
| [Voyage](https://github.com/WPBase-MobileCore/Voyage) | Windows UWP 客户端，支持 ARM / x86 / x64 |

各项目的设备验收、支持版本和发布状态以对应 README、兼容性记录与 Release 为准。
列入生态不代表所有设备、历史版本或第三方服务均已通过验收。

## 服务与生态

- **Account**：统一账户、会话与应用授权；入口为[账号中心](https://api.mobilecore.win/account)。
- **Live Store**：目录、版本历史、下载、更新与开发者应用管理；入口为[商店网页](https://store.wpbase.org/)和[客户端安装页](https://store.wpbase.org/Client)。
- **Social**：社区动态、消息、好友和状态；客户端与服务端源码按组织访问策略维护。
- **Maps**：面向 Windows 10 Mobile 的原生离线地图探索，内置武汉片区数据，并支持授权在线数据源；当前不应用于安全关键导航。
- **Android 扩展**：在 Windows 生态之外探索 Android 客户端与能力延伸，具体可用功能以公开文档和发布记录为准。
- **开发者平台**：公开 API、OAuth / PKCE、权限矩阵、错误处理和迁移说明见[开发者文档](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/)。

```text
Windows Phone / UWP clients ── HTTPS / OAuth ── MobileCore Platform
           │                                      ├─ Account
           ├─ optional MobileCore SDK             ├─ Live Store
           └─ public HTTP API / documentation     └─ Social / content services
Android extension ────────────────┘
```

私有仓库、未发布功能、内部地址和部署配置不在此公开页面展开。需要源码访问的
开发者应通过对应仓库的访问申请流程，不应在公开 Issue 中粘贴令牌、证书或用户数据。

## 参与

- 开发者：从[公开文档](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/)和 [SDK](https://github.com/WPBase-MobileCore/MobileCore-SDK) 开始。
- 应用开发：先注册应用、配置 OAuth 回调，再使用最小权限范围接入。
- 生态贡献：在各仓库的 Issue 或 Pull Request 中提交问题、文档修正和兼容性反馈。
- 安全报告：请使用各仓库的私人安全报告入口；不要公开漏洞细节或凭据。

本页面仅作项目导航，不承诺未经验证的设备兼容性、下载量或正式版状态。

## English

WPBase-MobileCore is a third-party application and service ecosystem for Windows
Phone, Windows 10 Mobile, and UWP. MobileCore provides accounts, application
distribution, social features, and an optional SDK while preserving the identity
and release cadence of independent clients.

Start with the [public developer reference](https://wpbase-mobilecore.github.io/MobileCore-Docs-Public/),
[MobileCore SDK](https://github.com/WPBase-MobileCore/MobileCore-SDK),
[Account](https://api.mobilecore.win/account), and [Live Store](https://store.wpbase.org/).
Public client repositories are linked above. Service source repositories and
unreleased work remain subject to the organization's access policy.

Compatibility, signing, and release status are defined by each project's own
documentation and releases. This profile is a navigation page, not a claim that
every device or historical OS build has been certified.
