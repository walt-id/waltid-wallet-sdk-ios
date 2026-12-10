"""Use the distribution commit in the Identity demo and its two local support packages."""

import hashlib
import json
import os
from pathlib import Path
import subprocess

repo = os.environ["GITHUB_REPOSITORY"]
revision = os.environ["GITHUB_SHA"]
version = os.environ["VERSION"]
url = f"https://github.com/{repo}"
binary = f"{url}/releases/download/walletcore-{version}/WalletCore.zip"
manifest = json.loads(subprocess.check_output(["swift", "package", "dump-package"]))
core = next(t for t in manifest["targets"] if t["name"] == "WalletCore")
if core["url"] != binary:
    raise ValueError(f"Expected {binary}")


def replace(path, old, new):
    text = path.read_text()
    if old not in text:
        raise ValueError(f"Missing {old} in {path}")
    path.write_text(text.replace(old, new))


apps = Path("identity/waltid-applications")
for folder, prefix in [("waltid-wallet-demo-shared-ios", "../../"),
                       ("waltid-wallet-demo-test-fixtures/key-attestation", "../../../")]:
    package = apps / folder / "Package.swift"
    replace(package, f'.package(path: "{prefix}waltid-libraries/protocols/waltid-wallet-sdk-ios")',
            f'.package(url: "{url}.git", revision: "{revision}")')
    replace(package, '.iOS("15.4")', '.iOS("18.5")')

project = apps / "waltid-wallet-demo-ios/iosApp/iosApp.xcodeproj"
pbx = project / "project.pbxproj"
local = "../../../waltid-libraries/protocols/waltid-wallet-sdk-ios"
replace(pbx, f'isa = XCLocalSwiftPackageReference;\n\t\t\trelativePath = "{local}";',
        f'isa = XCRemoteSwiftPackageReference;\n\t\t\trepositoryURL = "{url}.git";\n'
        f'\t\t\trequirement = {{kind = revision; revision = "{revision}"; }};')
replace(pbx, f'XCLocalSwiftPackageReference "{local}"', 'XCRemoteSwiftPackageReference "waltid-wallet-sdk-ios"')
replace(pbx, "IPHONEOS_DEPLOYMENT_TARGET = 15.4;", "IPHONEOS_DEPLOYMENT_TARGET = 18.5;")

# Only the pre-publication run serves the reviewed ZIP on loopback.
if archive := os.environ.get("ARCHIVE"):
    if hashlib.sha256(Path(archive).read_bytes()).hexdigest() != core["checksum"]:
        raise ValueError("The reviewed manifest and downloaded ZIP differ")
    mirrors = project / "project.xcworkspace/xcshareddata/swiftpm/configuration/mirrors.json"
    mirrors.parent.mkdir(parents=True, exist_ok=True)
    mirrors.write_text(json.dumps({"version": 1, "object": [
        {"original": binary, "mirror": "http://127.0.0.1:48973/WalletCore.zip"}
    ]}))
