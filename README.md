# walt.id Wallet SDK for iOS

Receive, store and share digital credentials in a Swift app. The SDK runs on **iOS 18.5 or later** on arm64 devices and Apple silicon simulators.

**Evaluation alpha.** Use a fresh wallet and test credentials. Alpha releases make no compatibility guarantees for APIs, binaries or stored data. Upgrading may require a new wallet and reissued credentials.

## Install in Xcode

1. Choose **File → Add Package Dependencies** and enter `https://github.com/walt-id/waltid-wallet-sdk-ios.git`.
2. Select **Exact Version** and enter `1.4.0-alpha01`.
3. For a single app, select **WalletSDK**. For extensions, use the [shared products](#extensions-and-optional-features).
4. Use `import WalletSDK`. SwiftPM downloads the wallet engine automatically.

The [Getting started](https://docs.walt.id/community-stack/mobile-wallet/getting-started) guide and [Swift API reference](https://ios-sdk.docs.walt.id/documentation/walletsdk/) may lag behind published alpha releases. For this version, see the [Swift examples for this alpha](https://github.com/walt-id/waltid-identity/blob/9606e8e3cf2703f76d57da7bf1766cf49ac0cbed/waltid-libraries/protocols/waltid-wallet-sdk-ios/Tests/WalletSDKTests/WalletJourney.swift) and use Xcode Quick Help for the API you installed.

<details>
<summary>Install with Package.swift</summary>

```swift
// Package dependencies
.package(url: "https://github.com/walt-id/waltid-wallet-sdk-ios.git", exact: "1.4.0-alpha01")
```

```swift
// Target dependencies
.product(name: "WalletSDK", package: "waltid-wallet-sdk-ios")
```

</details>

For a Release build on a simulator, select a specific simulator and enable **Build Active Architecture Only** for that build.

## Extensions and optional features

Choose products from one column. Recovery and custody are optional.

| Feature | App only | App and extensions |
| --- | --- | --- |
| Wallet | `WalletSDK` | `WalletSDKShared` |
| Keychain recovery | `WalletSDKKeychainRecoveryStatic` | `WalletSDKKeychainRecovery` |
| Enterprise custody | `WalletSDKEnterpriseCustodyStatic` | `WalletSDKEnterpriseCustody` |

Link shared products in each target that uses them. Embed and sign them once in the containing app. Identity Document Provider requires iOS 26 or later.

Omit `Static` when importing optional modules.

## Support

We develop the SDK in [waltid-identity](https://github.com/walt-id/waltid-identity). [Report an issue](https://github.com/walt-id/waltid-identity/issues) or [report a security concern privately](https://github.com/walt-id/waltid-identity/blob/main/SECURITY.md).

[License](LICENSE) · [Third-party notices](THIRD-PARTY-NOTICE.md) · [License texts](LICENSES/) · [SQLCipher notice](LICENSES/SQLCipher.md)
