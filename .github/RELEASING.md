# Releasing the iOS Wallet SDK

The [Identity repository](https://github.com/walt-id/waltid-identity) owns release preparation, consumer checks and publication. Follow the [mobile wallet release guide](https://github.com/walt-id/waltid-identity/blob/main/scripts/mobile-wallet/CI.md) there.

Submit Swift changes in [Identity’s iOS SDK](https://github.com/walt-id/waltid-identity/tree/main/waltid-libraries/protocols/waltid-wallet-sdk-ios). Identity generates this repository’s Swift sources, package manifest, README and notices from the same revision as the WalletCore binary and API references.

Do not edit snapshots by hand or rerun the retired workflows. Preserve every published version tag and release asset. Use a new version for corrections.
