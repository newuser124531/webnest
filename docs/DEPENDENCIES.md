# Installation and dependencies

[Back to WebNest](../README.md) · [Harpoon](HARPOON.md) · [Security](../SECURITY.md)

> **Before installing:** WebNest 0.3.0 RC1 is a personal-use candidate, not a security-cleared release. Review the root registrar and engine limitations in [SECURITY.md](../SECURITY.md). Do not install an unreviewed/outdated engine just to satisfy dependencies or use this build for sensitive accounts. The commands below document the actual compatibility requirements, not a recommendation to install vulnerable versions.

## 1. Check the target

The supplied WebNest RPM is for Sailfish OS 5.2, ARM64 (`aarch64`). Check **Settings → About product** for your OS version. If you already use the terminal, `uname -m` checks the processor architecture. A stock browser alone (including a stock ESR115 installation) does not provide the `-next153` QML modules. A newer desktop Firefox binary or a different Sailfish ESR branch is not a substitute. The upstream community ESR153 port has its own packages and paths; no stock browser replacement is required.

The standalone community browser UI `sailfish-browser-next153` is **optional**. Installing it from the upstream repository is a convenient way to obtain the required libraries, but WebNest only depends on the six runtime RPMs. Harpoon itself is optional if installing the WebNest RPM directly.

## 2. Install the engine: choose one route

### Route A — package manager / trusted upstream repository (preferred)

1. Open the [community ESR153 port's page](https://openrepos.net/content/aviarus/sailfish-browser-next153). Read the maintainer's compatibility, security and installation notes. Check that the repository is available and that the engine version/patches are acceptable to you. The port is separate from WebNest and is not maintained by this project.
2. In Storeman, if available, locate the upstream publisher **aviarus** and enable that repository after checking you trust it. Do not enable a random mirror or change signature settings to make an installation work. Keep the standard Sailfish repositories enabled for OS dependencies.
3. Now install WebNest using Harpoon or the local RPM (section 4). Its six explicit dependencies should be resolved in the same package-manager transaction. If you prefer to install the engine first through Storeman, install the upstream `sailfish-browser-next153` application; the maintainer documents that this pulls in all six components. It adds an optional separate browser, not a replacement for the stock one.
4. Experienced users who already have developer access can instead request the six libraries directly from the enabled repository:

```sh
devel-su pkcon refresh
devel-su pkcon install xulrunner-qt5-next153 qtmozembed-qt5-next153 embedlite-components-qt5-next153 sailfish-components-webview-qt5-next153 sailfish-components-webview-qt5-next153-pickers sailfish-components-webview-qt5-next153-popups
```

This is one dependency-resolving transaction, not six independent forced installs. If the repository is unavailable or the solver cannot find a compatible set, stop and use a trusted, reviewed local set (Route B) or wait for a maintained package source. Do not uninstall your stock browser or an existing working engine merely to test a clean installation.

### Route B — local upstream RPM set (manual fallback)

Use a **matched** aarch64 set from the upstream maintainer, not arbitrary packages with similar names. The [upstream GitHub release](https://github.com/smatkovi/gecko-dev/releases/tag/esr153-alpha1) demonstrates the six components and direct downloads. That release is an older alpha; use a reviewed, currently patched compatible set if one is available. The links below identify the packages; they do not certify security or endorse installing the historical assets.

| RPM name | WebNest compatibility minimum | Purpose | Upstream package page |
| --- | --- | --- | --- |
| `xulrunner-qt5-next153` | 153.2.0 | Gecko engine and runtime resources | [Engine](https://openrepos.net/content/aviarus/xulrunner-qt5-next153) |
| `qtmozembed-qt5-next153` | 1.56.0 | Qt/Gecko embedding library | [QtMozEmbed](https://openrepos.net/content/aviarus/qtmozembed-next153) |
| `embedlite-components-qt5-next153` | 2.0.0 | EmbedLite integration components | [EmbedLite](https://openrepos.net/content/aviarus/embedlite-components-next153) |
| `sailfish-components-webview-qt5-next153` | 1.7.0 | Sailfish WebView and engine QML integration | [WebView](https://openrepos.net/content/aviarus/sailfish-components-webview-next153) |
| `sailfish-components-webview-qt5-next153-pickers` | 1.7.0 | Native file/media picker integration | [Pickers](https://openrepos.net/node/12531) |
| `sailfish-components-webview-qt5-next153-popups` | 1.7.0 | Native browser dialogue box/pop-up integration | [Popups](https://openrepos.net/node/12530) |

For reference, the [GitHub asset list](https://github.com/smatkovi/gecko-dev/releases/expanded_assets/esr153-alpha1) lists the following exact historical filenames (22 August 2026). The six names are supplied for identification and reproducibility, not as the current secure set:

| Historical asset (ARM64) | Download page |
| --- | --- |
| `xulrunner-qt5-next153-153.2.0-2.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/xulrunner-qt5-next153-153.2.0-2.aarch64.rpm) |
| `qtmozembed-qt5-next153-1.56.0-1.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/qtmozembed-qt5-next153-1.56.0-1.aarch64.rpm) |
| `embedlite-components-qt5-next153-2.0.0-1.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/embedlite-components-qt5-next153-2.0.0-1.aarch64.rpm) |
| `sailfish-components-webview-qt5-next153-1.7.0-1.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/sailfish-components-webview-qt5-next153-1.7.0-1.aarch64.rpm) |
| `sailfish-components-webview-qt5-next153-pickers-1.7.0-1.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/sailfish-components-webview-qt5-next153-pickers-1.7.0-1.aarch64.rpm) |
| `sailfish-components-webview-qt5-next153-popups-1.7.0-1.aarch64.rpm` | [Asset](https://github.com/smatkovi/gecko-dev/releases/download/esr153-alpha1/sailfish-components-webview-qt5-next153-popups-1.7.0-1.aarch64.rpm) |

1. Obtain all six RPMs from the same reviewed compatible upstream release. Select `aarch64`, not `armv7hl`. Check publisher provenance, release hashes and package signatures/trust; a checksum alone is not proof of publisher identity. Do not downgrade a newer installed engine.
2. Put only those six RPMs into a new directory on the phone, e.g. `Downloads/webnest-engine/`. If using a computer, transfer the files via USB or your chosen trusted method. [Sailfish file transfer documentation](https://docs.sailfishos.org/Support/Help_Articles/Moving_Files_between_PC_and_Sailfish_Device/) describes options.
3. If the graphical installer cannot install the matched set as one transaction, the following is an advanced fallback on Sailfish (developer access required). It has not yet been verified end-to-end on a stock-only phone:

```sh
cd ~/Downloads/webnest-engine
ls -1 *.rpm
rpm -qp --qf '%{NAME} %{VERSION}-%{RELEASE} %{ARCH}\n' *.rpm
devel-su pkcon install-local *.rpm
```

Review the listing before proceeding: exactly six intended packages, and no unrelated RPMs. The package manager must resolve all transitive OS requirements and any trust prompts normally. Stop on a signature, conflict or dependency error; do not use `--nodeps`, `--force`, `--nogpgcheck` or disable Sailjail. Do not attempt individual installations in a guessed order when the solver needs the whole set.

## 3. Other required platform packages

The RPM specification [lists these requirements](../rpm/harbour-webnest.spec). The normal Sailfish repositories supply these platform components; a supported phone often already has many of them. The package manager also resolves required shared-library dependencies (Qt, libc, libsailfishapp, etc.).

| RPM | Role |
| --- | --- |
| `sailfishsilica-qt5` | Native QML controls, pages and covers |
| `sailjail` | Runtime sandbox and permission enforcement |
| `python3-base` | Registrar and registry worker interpreter |
| `python3-dbus` | System D-Bus service bindings |
| `python3-gobject` | GLib event loop integration |
| `polkit` | Caller authorisation |

Normally there is nothing to do manually. If an experienced user needs to install these separately from the enabled official repositories:

```sh
devel-su pkcon install sailfishsilica-qt5 sailjail python3-base python3-dbus python3-gobject polkit
```

Use the solver's actual error to identify missing packages rather than installing unofficial replacements. The official Sailfish system repositories and firmware must remain compatible. Developer build dependencies (`pkgconfig(Qt5...)`, `pkgconfig(sailfishapp)`, `desktop-file-utils`) are for the build container, not end users.

## 4. Install WebNest itself

**Via Harpoon:** follow the [Harpoon installation guide](HARPOON.md), add `https://github.com/newuser124531/webnest`, enable pre-releases if intentionally tracking an RC and select the correct published ARM64 build. If you see No builds, check that a published release contains a real `harbour-webnest-…aarch64.rpm` asset and that pre-releases are enabled. Drafts and source ZIPs are not builds. Harpoon downloads the app RPM; it does not make unrelated GitHub assets into a dependency repository.

**Direct local installation:** download the main WebNest RPM (not source ZIP, `debuginfo` or `debugsource`) from [WebNest Releases](https://github.com/newuser124531/webnest/releases). Open the download and approve the OS installer after reviewing provenance. Alternatively, place the one intended WebNest RPM in a separate `Downloads/webnest-app/` directory and run:

```sh
cd ~/Downloads/webnest-app
ls -1 harbour-webnest-*.aarch64.rpm
devel-su pkcon install-local harbour-webnest-*.aarch64.rpm
```

Ensure the listing shows exactly one intended build first. If you are upgrading, close WebNest and its generated apps; **do not uninstall first**. Open WebNest after installation and follow [the usage guide](../README.md#using-webnest). Restart the phone if a previous registrar process persists after upgrading; use **Repair registrations** with generated apps closed if necessary.

## 5. Verify installed packages / troubleshooting

On Sailfish, this read-only command lists the main package and every declared named requirement:

```sh
rpm -q harbour-webnest xulrunner-qt5-next153 qtmozembed-qt5-next153 embedlite-components-qt5-next153 sailfish-components-webview-qt5-next153 sailfish-components-webview-qt5-next153-pickers sailfish-components-webview-qt5-next153-popups sailfishsilica-qt5 sailjail python3-base python3-dbus python3-gobject polkit
```

| Symptom | What to check |
| --- | --- |
| Missing `-next153` dependency | Is the trusted upstream repo enabled/available, or was the full local engine set installed? Stock packages do not satisfy these names. |
| Wrong architecture or conflicts | Match aarch64 and one coherent release; do not force or downgrade. |
| App shows security check failure | Close wrapper, use Repair registrations, reopen; report a sanitised error if persistent. Never disable the sandbox. |
| Native picker not opening | Check pickers package, JavaScript, relevant folder grant and optionally Media library index / File picker compatibility. |
| No Harpoon builds | Published release asset, pre-release opt-in, architecture, package version; see Harpoon guide. |

## 6. Security, updates and redistribution

Checked 30 November 2026: the latest verified OpenRepos ARM64 engine listing was 153.2.0-12 (27 August), whereas [Mozilla ESR 153.8.0](https://www.firefox.com/en-US/firefox/153.8.0/releasenotes/) (24 November) contains additional security fixes. A matching patched Sailfish release or documented backports were not verified. Read the [Mozilla security advisories](https://www.mozilla.org/en-US/security/known-vulnerabilities/firefox-esr/) and the port's release notes. **Compatibility floors are not minimum safe versions.** Keep the engine updated through a trusted maintainer; if security updates are unavailable, do not rely on it for sensitive activity. WebNest has no updater for Gecko and no commitment to active maintenance.

Upstream: [Gecko port](https://github.com/smatkovi/gecko-dev), [EmbedLite components](https://github.com/smatkovi/embedlite-components), [browser UI](https://github.com/smatkovi/sailfish-browser), [Sailfish packaging](https://docs.sailfishos.org/Develop/Apps/Packaging/). No engine binaries are redistributed here. The components have independent licence/source obligations; do not republish them without verifying rights, provenance, corresponding source, and a maintained update route.

### Maintainer-only bundle tool

`tools/assemble_bundle.py` assembles an optional local kit from one WebNest RPM and six approved, coherent ARM64 engine RPMs. It validates names, versions, architectures and independently approved SHA-256 hashes. It does not fetch, build, authenticate or install the engine. Obtain an approved set and independently establish the hashes first; merely hashing untrusted downloads does not make them trusted.

```sh
python3 tools/assemble_bundle.py --app /path/to/webnest.rpm --engine-dir /path/to/approved-engine-rpms --approved-sha256 /path/to/approved.sha256 --output WebNest-0.3.0-aarch64-kit.zip
```

The existing assembler's default security-version floor is 153.8.0, not proof of patch completeness. Its `--allow-older-engine` override is explicitly private testing only. The generated kit uses normal PackageKit local installation and still depends on compatible platform packages. Validate on a disposable stock-only test setup before treating it as an installation solution.
