# Browser engine and installation dependencies

WebNest uses the community Gecko ESR153 Sailfish embedding, not the stock
Sailfish browser. It imports `SailfishNext153.WebView` and
`SailfishNext153.WebEngine`. The stock engine and its profiles are not replaced.
The separate `sailfish-browser-next153` browser application is **not** a
WebNest dependency; it is not necessary to install its launcher.

## RPM installation

WebNest 0.3.0 declares these six engine dependencies explicitly:

| RPM name | Minimum compatible version |
| --- | --- |
| xulrunner-qt5-next153 | 153.2.0 |
| qtmozembed-qt5-next153 | 1.56.0 |
| embedlite-components-qt5-next153 | 2.0.0 |
| sailfish-components-webview-qt5-next153 | 1.7.0 |
| sailfish-components-webview-qt5-next153-pickers | 1.7.0 |
| sailfish-components-webview-qt5-next153-popups | 1.7.0 |

The normal Sailfish RPM transaction also resolves platform requirements
(Qt/Silica, Sailjail, Python/D-Bus/GObject, PolicyKit and engine dependencies).
The six version floors allow the currently tested branch and later compatible
patch releases. They are NOT minimum safe browser versions. Existing satisfying
packages are reused; ordinary repository updates can provide newer ones.

For a new installation, enable the upstream publisher's repository in Storeman
only after reviewing and trusting that source. Install WebNest; PackageKit should
resolve the six missing RPMs automatically from enabled repositories. It will
report missing dependencies if the appropriate repository is unavailable. No
need to install the alternate browser UI first. No silent repository addition,
key import, unsigned-package override, or root download script in WebNest.

For a single-repository Storeman release, the maintainer must make the compatible
engine packages available in the same repository (or document the trusted upstream
repository prerequisite), after reviewing redistribution rights, license/source
obligations, package signing, upstream version compatibility, and security updates.
Test a clean dependency transaction on the intended firmware before publication.

## What is actually current?

Checked 30 November 2026: the upstream OpenRepos listing for aarch64 shows
`xulrunner-qt5-next153-153.2.0-12` dated 27 August 2026. The upstream port calls
its release alpha. Mozilla's ESR 153.8.0 was released 24 November 2026 with
additional security fixes. A later compatible, security-maintained Sailfish
RPM set was not verified during this review. Do not claim the community RPM is
fully patched or distribute an outdated copy as the latest secure engine.
The private RPM compatibility floor remains 153.2.0 to avoid breaking the
existing device. Public distribution requires verification of current fixes
(or documented backports) and an ongoing update route. A version label alone
cannot prove that all upstream security fixes are present. Re-evaluate at release.

Upstream links:
- https://openrepos.net/content/aviarus/sailfish-browser-next153
- https://openrepos.net/content/aviarus/xulrunner-qt5-next153
- https://openrepos.net/content/aviarus/qtmozembed-next153
- https://openrepos.net/node/12527
- https://openrepos.net/content/aviarus/sailfish-components-webview-next153
- https://openrepos.net/node/12531
- https://openrepos.net/content/aviarus/sailfish-components-webview-popups-next153
- https://github.com/smatkovi/gecko-dev/releases/tag/esr153-alpha1
- https://www.firefox.com/en-US/firefox/153.8.0/releasenotes/
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox-esr/
- https://docs.sailfishos.org/Develop/Apps/Packaging/

## Optional complete local RPM kit (maintainer workflow)

`tools/assemble_bundle.py` creates an archive with the WebNest RPM, six approved
engine RPMs, checksums and instructions for a single local package-manager
transaction. It does not build Gecko, fetch RPMs, enable repositories, or install
anything. The current source archive contains no third-party RPM binaries.
Obtain a mutually compatible aarch64 set from a trusted upstream release or
an authorized build. Verify provenance/signatures and record the independently
approved SHA-256 values in `approved.sha256` (one standard SHA256SUMS line per
engine RPM: digest, two spaces, RPM basename). Do not generate the approved
manifest from unverified downloads and treat that as proof of provenance.

After `sh build.sh`, provide the exact WebNest RPM and the six engine RPMs:

```sh
rpm_file=$(find RPMS -type f -name 'harbour-webnest-0.3.0-[0-9]*.aarch64.rpm' | sort | tail -n 1)
python3 tools/assemble_bundle.py --app "$rpm_file" --engine-dir /path/to/approved-engine-rpms --approved-sha256 /path/to/approved.sha256 --output WebNest-0.3.0-aarch64-kit.zip
```

The kit builder checks the approved hashes, actual RPM header names, architecture,
version and package set. It uses the host rpm tool or the pinned Docker builder
without network access for header queries. The default engine version floor for
assembling a kit is 153.8.0, the recorded upstream security release; this does
not establish patch completeness or public-release readiness. The explicit
`--allow-older-engine` option is for private compatibility testing only and marks
the kit accordingly. Update the recorded floor after checking upstream advisories.

After independently verifying the archive provenance and `SHA256SUMS`, the normal
PackageKit local-files installer can receive the seven RPM paths in one transaction
(e.g. on Sailfish, from the extracted kit directory, `devel-su pkcon install-local *.rpm`).
This multi-file CLI path must be tested on the target device; do not disable package
signature verification or dependency checks. Platform dependencies may still need
Sailfish's repositories. Do not downgrade a newer installed engine to match a kit.
This is not an end-user one-tap installer for an unconfigured Storeman repository.

Before redistributing any engine package, retain its licenses/notices, provide the
required corresponding source and build information, and verify the upstream
publisher's package redistribution terms. Prefer collaborating with the upstream
maintainer instead of creating a second unmaintained Gecko distribution.
