# Release a Swift package

1. Run **Build WalletCore** on main with the full public Identity commit and a fresh version. Keep its run ID and the ZIP checksum from the summary.
2. Prepare a package commit on main. Copy the matching Swift sources, notices and license texts. Check the upstream products, deployment targets and SQLCipher version. Update the README links and the binary URL and checksum in Package.swift. Review the diff before publishing.
3. Run **Release the Swift package** on that commit with the same Identity revision, version and successful build run ID. This authorizes public distribution. It checks the candidate in the native demo, publishes the tested ZIP as a GitHub prerelease, repeats the demo checks against the public URL and tags the verified commit for SwiftPM.
4. Verify an exact-version install. Preserve both commits, the archive checksum and the run links. Update the integration guide. Never replace a published ZIP or move a version tag.

If a check fails after the framework goes public, inspect the failed job before retrying. Retry only failed jobs for transient failures so the existing asset stays intact. Use a fresh version if the package needs to change.
