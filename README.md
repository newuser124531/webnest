# WebNest

Native, independently sandboxed website applications for Sailfish OS.

**0.3.0 RC1 — private release-preparation candidate.** MIT-licensed WebNest source.
Target: Sailfish OS 5.2, aarch64, Jolla Phone (2026), using the community Gecko
ESR153 embedding. The core application, native covers and file picker have been
reported working on the original device. This release is not an audited public
binary; see [release checklist](RELEASE-CHECKLIST.md).

## Features

- Create, name, configure and remove HTTPS web apps directly in WebNest.
- Separate Sailjail identities, processes and persistent browser profiles.
- Website icons with generated letter fallback; compact native navigation,
  notch avoidance, optional auto-hide and keyboard-aware viewport.
- Per-app display-driven or custom FPS, page scale, text size and native
  multitasking cover (private icon, page preview or minimal name/domain).
- Start at the configured homepage after closing; retain browsing sessions.
- Confirm external browser handoff by default, or allow other HTTPS sites
  inside the app for cross-domain sign-in. Show the foreign hostname in native
  chrome. This is not a network firewall; popups and cookie policy may affect login.
- Native sharing and downloads, where supported by the device and engine.
- Optional per-app shared directories, media index, audio, microphone and camera.
  Grants default to off. Shared-folder grants are app-wide, not scoped to one file;
  media-index access can reveal filenames and metadata beyond granted folders.
  Native hardware capture/download behaviour still needs device verification.
- File picker compatibility option for pages classified as background by Gecko.
  Off by default; requires a shared-file grant and relaxes a browser safeguard.
  The ordinary native picker remains available without diagnostic controls.
- JavaScript control, third-party cookie blocking, optional all-cookie blocking
  and tracking protection. No independent filter-list/ad-blocking engine.

Page preview may disclose page content in the app switcher and may be blank on
some compositor/engine combinations. No account, telemetry, cloud sync,
configuration export/import or reader-mode extraction is implemented.

## Engine and installation

The community Gecko ESR153 embedding runs alongside the stock browser. WebNest
requires all six runtime components through RPM dependencies; the separate
community browser application is not needed. See [dependency guide](docs/DEPENDENCIES.md)
for repository installation, versions, the optional complete local RPM kit
and upstream security-update limitations. A repository containing the necessary
packages must be enabled, or the approved RPMs supplied together. WebNest never
silently downloads/install system packages or changes repositories.

## GitHub and Harpoon

[Harpoon](https://github.com/JuhaniLehtimaeki/Harpoon) can track and install
WebNest RPMs attached to GitHub Releases, without OpenRepos. See the
[GitHub/Harpoon guide](docs/HARPOON.md) for release staging, opt-in test
releases and the separate engine dependency prerequisite. No public binary
has been approved; the repository can be published for source review now.

## Build and test

Docker on an ARM64 development computer is required for the supplied build
script. The pinned builder is Sailfish OS 5.2.0.15; the original test device is
5.2.0.22. The WebNest binary is built against Qt/Silica; the engine is a runtime
requirement. The normal installer resolves missing platform/engine dependencies.

```sh
python3 -m unittest discover -s tests -v
node tests/test_external_links.js
sh build.sh
```

Transfer only the matching `harbour-webnest-0.3.0-*.aarch64.rpm` (not debuginfo
or debugsource) to the test device and install using the normal package manager.
Close the manager and all generated apps first. Upgrade directly, **without
uninstalling first**. The RPM refreshes closed registrations in place, preserving
app IDs, settings, icons and profiles. If the update is interrupted, close the
affected app and use Repair registrations. Restart the device if an older
registrar remains active. No need to recreate apps.

## Architecture and security

WebNest defines permissions; Sailjail enforces them. Generated applications
are ordinary user processes with unique identities and independent Gecko
profiles. Shared grants and Internet access can provide communication paths;
this is not proof of complete IPC or network isolation. Startup checks fail
closed rather than disabling the sandbox.

The on-demand root-owned D-Bus registrar maintains system launchers and fixed
Sailjail profiles. The manager is sandboxed; generated runtimes are not granted
registrar access. Icon decoding and fetching happen outside the registrar.
The registrar checks the owner UID, capability and active-owner system policy;
no fresh password prompt is required. Its capability is readable by unsandboxed
owner processes, which may invoke the restricted management operations. This
is a known release blocker; the working 0.2.7 authorization is deliberately
unchanged. An OS-mediated replacement or independent review remains necessary.
See [SECURITY.md](SECURITY.md), [PRIVACY.md](PRIVACY.md) and
[registration redesign](docs/REGISTRATION-REDESIGN.md).

System metadata lives under `/usr/share/webnest-registry`; each generated app
has unique launcher/QML/runtime files. The persistent Gecko profile is under
`~/.local/share/org.webnest/<ID>/engine-cache/org.webnest/<ID>/.mozilla`.
Storage migration is designed to preserve prior profiles and refuse conflicts.

Removal through WebNest requests closure of the selected app before deleting
its registration, and refuses deletion if its profile remains in use. Choose
whether to retain or erase its private data. Final RPM uninstall attempts
scoped cleanup and retains browsing data; automatic recovery of removed
registrations is not implemented. Native per-app launcher-grid removal is
not yet implemented. Do not uninstall the manager with valuable registrations
or test destructive operations on real logins.

## Source and release

Use [START-HERE.md](START-HERE.md) and `tools/build_openrepos.py` to build and
stage the candidate, record the actual RPM metadata and generate matching source.
The resulting directory is for review and testing, not public binary upload.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) ·
[Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md) ·
[Device tests](docs/DEVICE-TESTS.md) · [OpenRepos](docs/OPENREPOS.md)

Source review is welcome. Public binaries require the release gates to be
resolved, notably registrar authorization, the engine's security-update path,
clean dependency installation and lifecycle validation. No source repository or
OpenRepos binary has been published by this archive.

MIT licence; see [LICENSE](LICENSE). Gecko and its Sailfish components have
separate upstream licenses. WebNest is independent of Jolla and wrapped sites;
website icons and brand names remain their owners' marks.
