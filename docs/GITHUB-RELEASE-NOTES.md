# WebNest 0.3.0 RC1 — personal-use preview

Turn websites into separate Sailfish apps with their own launcher icon, profile, permissions and native controls. This is a personal project that I use myself. Feedback is welcome, but active maintenance, security updates and support are not promised. Please feel free to reuse, improve or fork the MIT-licensed code.

**Security notice:** this candidate is not independently audited or approved for general binary distribution. The root registrar has a known active-owner authorisation limitation; unsandboxed owner code may invoke its fixed management operations without fresh authentication. The community ESR153 engine's current security-patch status is not verified. Do not rely on this build for sensitive accounts or high-risk browsing. See [Security](https://github.com/newuser124531/webnest/blob/main/SECURITY.md) and [Dependencies](https://github.com/newuser124531/webnest/blob/main/docs/DEPENDENCIES.md).

## Release overview

- Refine interface text, user-facing messages and documentation.
- Clarify the current architecture and upgrade instructions.
- RPM release `0.2` replaces the initial RC1 build in place. Close WebNest and its generated apps first; do not uninstall.
- No changes to the browser engine, permissions, authorisation policy or private profile locations.

## Installation

Target: Sailfish OS 5.2, ARM64 (`aarch64`). Stock Gecko (including ESR115) alone is not sufficient. The following six community engine RPMs are mandatory (compatibility minimums, **not safe-version guarantees**):

| Dependency | Minimum |
| --- | --- |
| xulrunner-qt5-next153 | 153.2.0 |
| qtmozembed-qt5-next153 | 1.56.0 |
| embedlite-components-qt5-next153 | 2.0.0 |
| sailfish-components-webview-qt5-next153 | 1.7.0 |
| sailfish-components-webview-qt5-next153-pickers | 1.7.0 |
| sailfish-components-webview-qt5-next153-popups | 1.7.0 |

The other named platform requirements are `sailfishsilica-qt5`, `sailjail`, `python3-base`, `python3-dbus`, `python3-gobject` and `polkit`; normal package management resolves these and transitive libraries. The engine can be installed via a trusted enabled upstream repository or a matching local six-RPM set. No engine binaries are bundled. The separate community browser UI is optional. The [full dependency guide](https://github.com/newuser124531/webnest/blob/main/docs/DEPENDENCIES.md) links every component and explains both install methods. As of 30 November 2026, 153.2.0 was the latest verified community ARM64 engine listing while Mozilla had issued 153.8.0; verify current patches/backports before use.

Install the [Harpoon app](https://github.com/JuhaniLehtimaeki/Harpoon/releases), pull down **Add app**, paste `https://github.com/newuser124531/webnest`, enable pre-releases for this candidate and select the ARM64 WebNest package. Alternatively download/open the main WebNest RPM directly from this release. Harpoon cannot supply missing engine dependencies from arbitrary GitHub assets. Close the manager and wrappers before upgrading; upgrade in place, without uninstalling. See the [Harpoon guide](https://github.com/newuser124531/webnest/blob/main/docs/HARPOON.md).

## Usage

- Open WebNest, select **Add web app**, enter the HTTPS address and **App name (shown in launcher)**, optionally enable JavaScript and icon discovery, then tap **Add app**. Launch from Sailfish's app grid. Tap an app's row in WebNest to expand settings. Close that app before saving; confirm new grants and relaunch.
- **JavaScript:** off initially unless selected; many modern sites (including ChatGPT) require it.
- **Authentication:** temporarily enable **Open other websites inside this app** for cross-domain sign-in, keep all-cookie blocking off, save and reopen. Verify the displayed hostname, complete sign-in, then optionally disable cross-domain navigation again. Other HTTPS sites inherit this app's existing permissions. Third-party-cookie or pop-up restrictions can still break authentication.
- **Files/photos:** grant the relevant folder (Pictures, Documents, Downloads, etc.) before selecting a file. Enable Media library index if needed for discovery; it exposes metadata. If the picker still fails, try File picker compatibility only with a shared-file grant; it relaxes a Gecko safeguard. Restart after settings changes. Select only intended files. Downloads, microphone and camera are optional and depend on the backend.
- **Remove:** expand the app → Data and removal. Clear browsing data signs out without removing the launcher; Remove launcher only retains private data; Remove app and erase data removes both. Confirm a second time. Removal requests cooperative closure and refuses unsafe deletion. Per-wrapper launcher-grid × is not supported. Retained profiles are not automatically restored; shared downloads are not erased.

## Features

Separate Sailjail identities and persistent profiles; website icons / letter fallback; notch-aware native navigation; private, preview or minimal native covers; per-app Max/custom frame rate (15–240 FPS), page scale and text size (50–200%); session zoom controls; native share/download/picker integration where supported; optional shared-directory, media-index, audio, microphone and camera permissions; JavaScript, cookies, tracking protection and cross-domain navigation controls. Each fresh launch starts at the configured homepage while retaining login state. No cloud sync, independent ad-blocking engine or reader-mode extraction.

## Architecture and limitations

WebNest defines permissions; Sailjail enforces them. Prior two-app tests showed separation of selected files and persistent cookies, not complete isolation against compromised engines or same-user unsandboxed software. Shared folders and Internet can provide communication paths. The root registrar accepts fixed validated operations but is not audited; fresh authentication was removed after a device compatibility regression. Native page previews can reveal private content. Some optional hardware/download/share paths and final uninstall recovery still require device testing. No active-maintenance guarantee.

[Full illustrated README](https://github.com/newuser124531/webnest#readme) · [Code guide](https://github.com/newuser124531/webnest/blob/main/docs/CODE-GUIDE.md) · [Privacy](https://github.com/newuser124531/webnest/blob/main/PRIVACY.md) · [Release checklist](https://github.com/newuser124531/webnest/blob/main/RELEASE-CHECKLIST.md)

The public source and this personal-use preview are intended for feedback and review. A release label does not certify safety. Report ordinary issues with sanitised device/engine versions; report vulnerabilities privately and never post cookies, capabilities or personal logs.
