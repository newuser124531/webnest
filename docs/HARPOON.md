# Install and track WebNest with Harpoon

Harpoon reads RPM assets attached to developer releases and installs via Sailfish's package manager. It is not a separate application store or a replacement for the engine repository. Read [security limitations](../SECURITY.md) and [dependency instructions](DEPENDENCIES.md) first.

## Install Harpoon

1. Check your Sailfish version in Settings → About product and your architecture. See [Harpoon's official instructions](https://github.com/JuhaniLehtimaeki/Harpoon#installing).
2. Open [Harpoon releases](https://github.com/JuhaniLehtimaeki/Harpoon/releases) on the phone and select the compatible RPM (for Sailfish 5.2 ARM64, the documented `sfos5.1.aarch64.rpm` series, subject to the current release's instructions).
3. Open the download or Settings → Transfers and confirm the OS installer. Sailfish may require enabling third-party/untrusted software installation; understand this system setting and only install from trusted sources. Do not disable signature/dependency checks.

## Install WebNest

1. Install or make available the six Gecko runtime packages using [Dependencies](DEPENDENCIES.md). The stock browser is insufficient. You can use the upstream repository or a reviewed matching local set.
2. Open Harpoon, pull down **Add app** and paste `https://github.com/newuser124531/webnest` (not the `.git` clone URL or source ZIP).
3. Open WebNest's Harpoon entry, enable pre-releases if you intentionally want the RC, and check now. Select the appropriate published `harbour-webnest` ARM64 RPM. A draft release will not appear. Review notes and confirm installation. No build or commit is necessary for ordinary users.
4. Open WebNest from the launcher. [User instructions](../README.md#using-webnest) explain creating, configuring and removing wrappers.

If Harpoon reports **No builds**, verify that the release is published, has the actual `.aarch64.rpm` asset, pre-releases are enabled, and your architecture/version matches. If it reports missing dependencies, enable a trusted repository or install the reviewed upstream RPM set; adding an arbitrary upstream release URL to Harpoon does not install its six different packages as a dependency transaction.

## Updates

Harpoon can track an existing installation and check for later published versions. Close WebNest and its generated apps before updating. **Upgrade in place**; do not uninstall first. The RPM refreshes closed registrations and retains existing private profiles. Restart if the old registrar persists; repair closed registrations if needed. Harpoon updates the app RPM, not necessarily the separately sourced engine. There is no commitment to active WebNest maintenance or ongoing engine security updates. Avoid relying on automatic updates as a guarantee of security.

## For developers / maintainers

Follow [START-HERE](../START-HERE.md) to build, stage and verify source and RPM. Draft a release on GitHub, select the matching immutable tag, add the notes and one `harbour-webnest-<version>-<release>.aarch64.rpm` asset. Use a new tag and an increased RPM version/release for a new build. Do not publish debug/source RPMs as installable assets or mix unrelated engine packages in the application release. Mark candidate releases as pre-releases; keep drafts until security and dependency review is complete. Harpoon's [developer instructions](https://github.com/JuhaniLehtimaeki/Harpoon#for-sailfish-os-app-developers) explain naming, QR links, pre-releases and optional build provenance. This project's local staging does not attest or sign the build. See the [release checklist](../RELEASE-CHECKLIST.md).
