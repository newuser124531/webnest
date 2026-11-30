# WebNest 0.3.0 RC1: release kit

**Source-review and private device testing only.** This archive is not a built
RPM and is not an approved public binary. The browser runtime and registrar
are unchanged from 0.2.10 apart from the displayed manager version.

## 1. Create a source repository

Create an empty GitHub repository called `webnest` (no generated README, license,
or .gitignore; these are supplied). It can be private during preparation or public
for source review. Enable private vulnerability reporting in its Security settings
and set up your maintainer contact before publishing binaries.

## 2. Build on the ARM64 Mac

Open Docker Desktop. Have Python 3 installed; Node.js is optional for local
JavaScript tests (the staging script records a skipped check if absent). From
this extracted directory, replace the URL with your real repository URL:

```sh
python3 tools/build_openrepos.py --project-url https://github.com/YOUR-ACCOUNT/webnest --output ../WebNest-0.3.0-rc1-review
```

The script uses the existing pinned Sailfish builder, runs Python tests, stages
only the allowlisted project files in a new directory, checks the actual RPM
header, dependencies and files, and produces a matching source ZIP. It refuses
an existing output directory or an ambiguous RPM selection. Nothing is uploaded,
installed or signed. If Node is not installed, run the JavaScript tests separately
before final release. A real Sailfish QML runtime test is still required.

The review directory contains the one application RPM, source ZIP, listing,
icon, RPM metadata reports, SHA256SUMS, and the security/release checklist.
Do not upload debug RPMs. Verify the checksum on macOS using:

```sh
cd ../WebNest-0.3.0-rc1-review
shasum -a 256 -c SHA256SUMS
```

## 3. Publish matching source for review

Extract the newly staged `webnest-0.3.0-rc1-source.zip` into a separate empty
working directory. From the extracted source directory, initialize Git and push
it to the empty repository (substitute your actual GitHub URL):

```sh
git init -b main
git add .
git status --short
git commit -m 'WebNest 0.3.0 RC1 source for review'
git tag -a v0.3.0-rc1 -m 'Private binary test / public source review'
git remote add origin https://github.com/YOUR-ACCOUNT/webnest.git
git push -u origin main
git push origin v0.3.0-rc1
```

Review `git status` before committing. Do not commit built RPMs, personal data,
profiles, logs, credentials or private keys. The staged spec contains the actual
project URL used in the RPM. The tag marks a candidate, not a public stable release.

## 4. Resolve public-release gates

- Registrar: independent security review/hardening or an OS-mediated replacement;
  the non-interactive active-owner capability is still readable by unsandboxed
  owner code. Do not claim an audited or safe privileged service.
- Engine: coordinate with aviarus/smatkovi on the current patched ESR153 build,
  all six mutually compatible runtime RPMs, provenance and future updates. See
  docs/UPSTREAM-REQUEST.md for a draft message. The
  existing 153.2.0 compatibility floor is for private testing. As of 2026-11-30,
  Mozilla ESR 153.8.0 was current; a matching maintained Sailfish build was not
  verified. Recheck at release and record backports if the version differs.
- Dependencies: agree a trusted distribution route, validate a stock-only clean
  test device with automatic dependency resolution, and avoid silent repository
  or trust-policy changes. Do not remove your working engine just to test.
- Run the remaining device and lifecycle tests in docs/DEVICE-TESTS.md and
  RELEASE-CHECKLIST.md; request a volunteer with a clean installation. Native
  launcher-grid removal is still missing; disclose it if deferred. No factory reset.

## 5. GitHub Releases / Harpoon (preferred alternative)

See [docs/HARPOON.md](docs/HARPOON.md). The staged output includes release
notes for GitHub. Prepare a draft release with the matching source tag and
one application RPM. Harpoon reads published GitHub releases; enabling
prereleases in its app settings allows opt-in candidate tracking. Publication
must wait for the security and dependency gates above. The engine repository
prerequisite still applies.

## 6. OpenRepos (after clearance)

The homepage reported read-only mode on 2026-11-30; confirm uploads are enabled.
Create a publisher account. According to OpenRepos' contributor guide, the first
architecture-specific package upload creates the publisher repository. Use
`docs/OPENREPOS-LISTING.md`, the app icon, real screenshots, MIT license and the
source URL. The candidate review package is not the final upload. Once the gates
are resolved, update the engine floor to the approved release, update the RPM
release from 0.1 to 1, update version/changelog/build tooling and rebuild/retest
from the reviewed source. Tag final `v0.3.0` separately.

OpenRepos has historically documented selecting dependencies from other publishers;
check the live UI or ask an administrator if that facility is available. If it
is, select all six engine components from the trusted upstream repository and
validate transitive dependency resolution and updates from a stock-only device.
If not, explicitly require the upstream repository to be enabled first, or
arrange a licensed, maintained mirror with the upstream maintainer. Do not
reupload old engine RPMs or imply automatic fetching with no enabled source.

References:
- https://openrepos.net/content/basil/about-openrepos
- https://openrepos.net/content/basil/openrepos-read-only-mode
- https://openrepos.net/comment/11293 (historical dependency selection documentation)
- https://openrepos.net/content/aviarus/sailfish-browser-next153
- https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox-esr/

See docs/DEPENDENCIES.md for the local optional engine kit builder. No verified
third-party engine binaries or signed release RPMs are included in this archive.
