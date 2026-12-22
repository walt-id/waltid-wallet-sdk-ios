// swift-tools-version: 5.9

import PackageDescription

let package = Package(
    name: "WalletSDK",
    platforms: [.iOS("18.5")],
    products: [
        .library(name: "WalletSDK", targets: ["WalletSDK"]),
        .library(name: "WalletSDKShared", type: .dynamic, targets: ["WalletSDKShared"]),
        .library(name: "WalletSDKKeychainRecovery", type: .dynamic, targets: ["WalletSDKKeychainRecovery"]),
        .library(name: "WalletSDKKeychainRecoveryStatic", type: .static, targets: ["WalletSDKKeychainRecovery"]),
        .library(name: "WalletSDKEnterpriseCustody", type: .dynamic, targets: ["WalletSDKEnterpriseCustody"]),
        .library(name: "WalletSDKEnterpriseCustodyStatic", type: .static, targets: ["WalletSDKEnterpriseCustody"]),
    ],
    dependencies: [
        .package(url: "https://github.com/sqlcipher/SQLCipher.swift.git", exact: "4.19.0"),
    ],
    targets: [
        .binaryTarget(name: "WalletCore", url: "https://github.com/walt-id/waltid-wallet-sdk-ios/releases/download/walletcore-1.4.0-alpha02/WalletCore.zip", checksum: "bd8933c79f26f4801290ce5c4fdf41be84e012e4a52e49e2a3327a4859a7999d"),
        .target(
            name: "WalletSDK",
            dependencies: [
                .target(name: "WalletCore", condition: .when(platforms: [.iOS])),
                .product(name: "SQLCipher", package: "SQLCipher.swift", condition: .when(platforms: [.iOS])),
            ]
        ),
        .target(name: "WalletSDKShared", dependencies: ["WalletSDK"]),
        .target(name: "WalletSDKKeychainRecovery", dependencies: ["WalletSDK"]),
        .target(name: "WalletSDKEnterpriseCustody", dependencies: ["WalletSDK"]),
    ]
)
