# Public release checklist — 0.3.0

The interface and source packaging have been cleaned up. Public binary release
is still blocked; this is not a security audit or a signed release.

## Completed in source / reported device validation

- Core app creation, independent profile/cookie checks and login persistence:
  previously reported working. Verify again after upgrade.
- Native covers: reported working with 0.2.3. Native file picker: reported
  working with 0.2.8. Preserve both during the release cleanup.
- Removed normal-menu diagnostic picker, counters, debug wake action and manager
  test entry. Internal startup isolation checks remain enforced.
- Six community ESR153 RPM requirements, version floors, dependency/install
  documentation and optional complete local RPM kit builder.
- Source documentation, license, changelog, test plan and package changelog.

## Required before public binary distribution

- **Registrar:** replace the custom root D-Bus service with an OS-supported
  mechanism that preserves independent Sailjail identities, or independently
  audit and harden the existing service. The current non-interactive active-owner
  authorization and readable capability remain known risks. Test denied calls
  from generated runtimes and unrelated applications, sender/session checks,
  filesystem races, destructive operations, concurrent registration and upgrade.
  Interactive authorization failed on the original device in 0.2.4–0.2.6.
- **Engine:** verify the community port contains current Mozilla security fixes
  or documented backports; establish a signed/trusted update route and a
  maintainer responsible for monitoring updates. On 30 November 2026 the
  newest verified OpenRepos engine listing was 153.2.0, while Mozilla had
  released 153.8.0. Do not present the old compatibility floor as current.
  See docs/DEPENDENCIES.md. A current engine binary is not included here.
- **Dependencies:** obtain a reviewed, compatible six-RPM set; confirm all
  transitive OS dependencies resolve through the normal installer on a clean
  supported phone. Test installation from the intended OpenRepos repository
  and from the local kit. No silent trust-policy changes. If mirroring RPMs,
  satisfy licenses, source-distribution requirements, signatures and provenance.
- **Lifecycle:** verify selected-app graceful close, clear data, remove, upgrade,
  final RPM uninstall and retained-profile recovery, including interruption and
  races. Native launcher X removal remains pending. Do not patch the launcher
  or replace the independent sandbox with a shortcut to achieve convenience.
- **Isolation and capabilities:** review per-app permission mappings, file and
  D-Bus isolation, shared directory communication, browser preference enforcement,
  URL handoff, cross-domain login, TLS, file upload/download, media capture and
  native share. Test camera/mic deny/allow/revocation or disable unsupported
  controls in a public build. Keep the background-picker workaround opt-in.
- **Production preflight:** synthetic marker fixtures are still generated;
  replace intrusive fixtures with appropriate release checks or explicit test
  opt-in without removing fail-closed safeguards. Validate cleanup and recovery.
- **Distribution:** create public source repository, add an actual project URL
  and private reporting contact, tag the matching source, build the ARM64 RPM,
  verify package contents and checksums, recruit independent testers. No other
  personally owned device is required. Use a disposable test setup, not a
  factory reset or real profile destruction. Provide accurate screenshots and
  disclose engine, root service, permission scope and supported firmware.

See docs/DEVICE-TESTS.md, docs/OPENREPOS.md and SECURITY.md. OpenRepos/Storeman
is distinct from official Jolla Store/Harbour; do not claim Harbour approval.

## RC1 packaging additions

- Actual project URL is supplied at staging; no invented repository identity.
- Candidate build creates one architecture-specific application RPM, matching
  source ZIP, SHA-256 manifest, RPM metadata and private-review notice.
- OpenRepos homepage reported read-only mode on 30 November 2026. Verify
  uploader availability and live dependency configuration before posting.
- The release candidate retains the private compatibility floor and current
  registrar. A final public release must update and test the approved engine
  requirement, document its provenance, and resolve all gates above.

## GitHub / Harpoon alternative

- Stage one application RPM and matching source; see docs/HARPOON.md.
- Use a draft while gates are open, and opt-in prerelease status for approved
  test builds. Verify Harpoon detects the right release and that dependency
  resolution and upgrades work. Prereleases are public if the repo is public.
- A normal GitHub release does not supply an RPM dependency repository.
