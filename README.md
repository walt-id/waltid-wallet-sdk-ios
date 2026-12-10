# walt.id Wallet SDK for iOS

Use the Wallet SDK to receive, store and share digital credentials in a native Swift app. This repository distributes the package. Development and [issue tracking](https://github.com/walt-id/waltid-identity/issues) live in waltid-identity. For security reports, follow the [private reporting instructions](https://github.com/walt-id/waltid-identity/blob/main/SECURITY.md).

**Evaluation alpha.** Mobile APIs, binaries and stored wallet formats can change between alphas and before the stable release. Use test credentials and a separate wallet. An upgrade may require code changes, a fresh wallet and credential reissuance.

## Add the package

1. Set the deployment target to **iOS 18.5 or later**. The optional Identity Document Provider extension requires iOS 26.
2. In Xcode, add `https://github.com/walt-id/waltid-wallet-sdk-ios.git` as a package dependency. Choose **Exact Version** and enter `1.4.0-alpha01`.
3. For a single app, link `WalletSDK`. For an app with extensions, link `WalletSDKShared` in each target and embed the shared runtime once in the app. In both cases, use `import WalletSDK`.

If you maintain a `Package.swift`, add this dependency and use `.product(name: "WalletSDK", package: "waltid-wallet-sdk-ios")` in your target.

```swift
.package(url: "https://github.com/walt-id/waltid-wallet-sdk-ios.git", exact: "1.4.0-alpha01")
```

SwiftPM downloads the matching WalletCore framework and resolves SQLCipher. The framework was built with Xcode 27.2 and supports arm64 devices and Apple silicon simulators. For a Release simulator build, select the simulator and build only its active architecture.

For optional Keychain recovery or Enterprise custody, use `WalletSDKKeychainRecoveryStatic` or `WalletSDKEnterpriseCustodyStatic` with the single-app configuration. With the shared runtime, choose the products without the `Static` suffix. Swift module names always omit that suffix.

## Start integrating

For the exact API in this version, use Xcode Quick Help or browse the [documented Swift sources](Sources/WalletSDK). The [mobile wallet guides](https://docs.walt.id/community-stack/mobile-wallet/getting-started) and [hosted Swift reference](https://ios-sdk.docs.walt.id/documentation/walletsdk/) may describe a different revision. The [matching examples](https://github.com/walt-id/waltid-identity/blob/9606e8e3cf2703f76d57da7bf1766cf49ac0cbed/waltid-libraries/protocols/waltid-wallet-sdk-ios/Tests/WalletSDKTests/WalletJourney.swift) show how to open a wallet, receive credentials and share them.

Use the version `1.4.0-alpha01` in SwiftPM. The separate `walletcore-1.4.0-alpha01` tag hosts the binary that [Package.swift](Package.swift) downloads and verifies automatically.

The [Identity revision](https://github.com/walt-id/waltid-identity/commit/9606e8e3cf2703f76d57da7bf1766cf49ac0cbed) was exercised on an iOS 27.2 simulator and in a native iPhone demo on iOS 27.2.1 using a separately built framework. We have not tested the iOS 18.5 runtime. Verify your oldest supported OS and the flows your app uses.

Review the [third-party notices](THIRD-PARTY-NOTICE.md), [license texts](LICENSES/) and [SQLCipher notice](LICENSES/SQLCipher.md) when preparing app acknowledgements. The Identity inventory includes components outside this package.
