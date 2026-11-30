# GitHub Releases and Harpoon

Harpoon installs developer-published RPM release assets through the Sailfish
package manager. No OpenRepos account, Harpoon submission, special manifest
or GitHub Packages registry is needed. This project's first candidate targets
Sailfish OS 5.2 on ARM64 only; other devices have not been validated.

## Build and stage

Follow START-HERE.md to create a new, empty GitHub repository, build the RPM
on an ARM64 Mac, verify checksums and push the **matching staged source**. The
existing `tools/build_openrepos.py` script works for GitHub releases as well;
it does not talk to OpenRepos. The output includes `GITHUB-RELEASE-NOTES.md`
and this guide. No publishing or phone installation is automatic.

The staged source ZIP has the actual repository URL in its RPM spec. Push and
tag that source, not the original development tree. If the repository already
contains commits, do not force-push; integrate the candidate in a clean clone
and review the resulting source before rebuilding/tagging.

## GitHub release

1. Open the repository, choose Releases, then Draft a new release.
2. Select the source tag `v0.3.0-rc1`. Name it `WebNest 0.3.0 RC1`.
3. Paste the generated GITHUB-RELEASE-NOTES.md. Attach the one application RPM
   from the staging directory (for example
   `harbour-webnest-0.3.0-0.1.2611300100.aarch64.rpm`) and `SHA256SUMS`, the
   matching source ZIP and other review files if desired. Do not attach
   debuginfo, debugsource or unrelated engine RPMs. Keep all assets required by
   the full SHA256SUMS manifest available if sharing that manifest.
4. Select Set as a pre-release. Save as draft while the release gates are
   outstanding. Draft releases are not offered to general Harpoon users.
   Prerelease status alone is NOT a security safeguard or a private release.
   Publish only after registrar, dependency and device gates are resolved.
   Rebuild and retag if code, dependencies or RPM metadata change; do not
   silently replace a published asset or point an old tag at new source.

This candidate is still for private maintainer testing and public source
review. Do not publish its binary as a stable release. Do not promote this
RC unchanged merely to make it visible in Harpoon. See RELEASE-CHECKLIST.md.

## Install and track (after an appropriate release is published)

Install Harpoon from its official GitHub Releases, choosing the RPM compatible
with your Sailfish version and architecture. If necessary, enable Sailfish's
untrusted-software installation setting knowingly. Open Harpoon, pull down,
choose Add app and paste the WebNest repository's HTTPS URL (not a `.git`
clone URL and not an individual RPM link). Enable prereleases in WebNest's
Harpoon settings if tracking a test release. Check the detected package is
`harbour-webnest` and the correct version and architecture, then install.
Harpoon can track and update an existing installation. Close WebNest and its
created apps before installing updates. Keep auto-updates off during testing.
No separate Harpoon developer account is required. A public repository and
published release are the straightforward public distribution route. Do not
share personal access tokens with testers.

Use standard RPM filenames; Harpoon can distinguish architecture and optional
SFOS markers. Only the 5.2 ARM64 build is supplied here. Keep package name
`harbour-webnest`, increase RPM version/release for updates, and make release
tags point to the matching source. A tag without a higher RPM version/release
may not be offered as an update. Avoid tracking the same package from multiple
installation sources concurrently.

## Engine dependencies

Harpoon selects an application RPM, not a collection of unrelated dependency
assets as a single transaction. The system package manager must still resolve
WebNest's six Gecko ESR153 runtime dependencies. An installed stock 115 engine
does not satisfy these. An enabled trusted repository containing the reviewed
153 components is required unless the dependencies are already installed. Do
not bypass dependency checks. If the repository is unavailable, the RPM will
not install on a stock-only phone. A one-tap fresh installation still requires
an agreed, maintained engine repository; Harpoon alone does not provide one.
The local multi-RPM kit remains an alternative for controlled testing, not an
automatic Harpoon install. See DEPENDENCIES.md and UPSTREAM-REQUEST.md.

## Optional QR code and build provenance

Once you know your actual repository URL, you can add a QR code to a later
README-only commit using `qrencode -o add-to-harpoon.png -s 8 -m 2 "$repo_url"`
and link the image to https://github.com/JuhaniLehtimaeki/Harpoon. The QR
payload should be the GitHub repository URL. Harpoon also supports optional
GitHub Actions build provenance attestations; local builds here are not
attested, signed, or reproducible byte-for-byte. Do not require or advertise
verified build provenance until a genuine reviewed workflow produces it.

References (checked 2026-11-30):
- https://github.com/JuhaniLehtimaeki/Harpoon#for-sailfish-os-app-developers
- https://github.com/JuhaniLehtimaeki/Harpoon/blob/main/docs/add-to-harpoon.md
- https://github.com/JuhaniLehtimaeki/Harpoon/releases
- https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository
