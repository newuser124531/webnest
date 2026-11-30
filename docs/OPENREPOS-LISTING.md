# WebNest — proposed OpenRepos listing

**DRAFT. Hold until the final release gates are cleared.**

Title: WebNest
Category: Applications / Utilities
Platform: Sailfish OS
Architecture: aarch64
Tags: webapps, browser, sailfish, privacy, aarch64
License: MIT (WebNest source; third-party engine licenses separate)
Source and support: PROJECT_URL

## Description

Turn websites into native Sailfish applications. WebNest creates individual
launchers with separate browser profiles and Sailjail identities. Configure
website icons, native covers, navigation, display settings and optional
permissions for each app. It uses the community Gecko ESR153 embedding and
runs alongside the stock Sailfish browser.

- Native app launcher, website icons and generated letter fallbacks.
- Independent browser profiles, with persistent logins.
- Compact navigation, notch avoidance and per-app display settings.
- Configurable external-domain navigation for sign-in flows.
- Native file selection, sharing and download integration on supported devices.
- Optional file, media and device permissions; shared grants apply app-wide.

Initial target: Jolla Phone (2026), Sailfish OS 5.2, ARM64. Not validated across
all Sailfish devices. The manager uses a restricted privileged registration
service; generated apps run as ordinary sandboxed processes. Separate profiles
and sandbox restrictions do not guarantee complete security or network isolation.
Native removal of generated apps is through the WebNest manager, not the
launcher-grid X. Hardware permissions and other integrations may vary.

The final package will require the reviewed community Gecko runtime from a
trusted enabled repository. It will not install a second browser application
or replace the stock browser. See the source project's security, privacy,
dependency and installation documentation for the actual supported configuration.

Before posting: replace this draft with the tested final version, exact engine
security/update statement, actual installation/repository instructions, support
contact and real device screenshots. Do not claim an audit that did not occur.
