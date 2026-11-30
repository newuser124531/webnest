# WebNest 0.3.0 RC1 — source review and maintainer testing

**Not approved for public binary distribution.** This candidate prepares
WebNest for distribution via GitHub Releases and Harpoon. The existing browser
runtime, registrar and sandbox policies are unchanged.

WebNest creates website apps with their own launcher, Sailjail identity and
persistent browser profile. Features include website icons, native covers,
notch-aware navigation, per-app rendering/text settings and optional permissions.

## Target

- Sailfish OS 5.2, aarch64 (initial test device: Jolla Phone 2026).
- Requires the six community Gecko ESR153 runtime packages. The stock 115
  engine alone is insufficient; an enabled trusted dependency repository or
  preinstalled compatible engine packages are needed. No engine binaries are
  included in this release.
- License: MIT. Source: PROJECT_URL

## Known limitations and release gates

- The privileged registrar requires independent security review or replacement.
  An unsandboxed process belonging to the device owner may invoke its restricted
  operations without fresh authentication.
- The maintained Gecko security update route and stock-only installation are
  not yet verified. The compatibility floor is not a minimum secure version.
- Native launcher-grid per-site removal is not implemented. Removal is via the
  manager. Some optional permissions and lifecycle paths need device testing.
- Close the manager and generated apps before an upgrade. Do not uninstall to
  upgrade, as uninstall removes the generated registrations; profile recovery
  is not automatic.
- See SECURITY.md, PRIVACY.md, RELEASE-CHECKLIST.md and docs/DEPENDENCIES.md.

This is an opt-in candidate, not a stable public release or a security audit.
A draft can be prepared on GitHub; publication should follow review and testing.
