# Device acceptance tests (0.3.0)

Use the existing Jolla for upgrade tests; independent volunteers can later test
clean installation. Never factory-reset or uninstall a working setup containing
valuable registrations. Use only synthetic files and disposable web apps for tests.

## Upgrade and ordinary operation

1. Close all WebNest apps. Install 0.3.0 as an upgrade. Open the manager and
   verify IDs, icons, settings and existing login sessions survive. Refresh app
   list needs no authorisation; use Repair registrations only when required.
2. Create a disposable HTTPS web app. Verify native launcher, homepage on cold
   launch, independent persistent cookies, icons, orientation, keyboard and
   viewport. Confirm no diagnostic picker, debug counters or Wake menu item.
3. Test Max/custom FPS, page scale, text size, notch and auto-hide. Check all three
   native covers; private/minimal must not show webpage content.
4. Test external links with the default confirmation; cancel, then confirm and
   verify the browser actually opens. Manual Open current page in browser also
   requires confirmation. With cross-domain mode enabled, test HTTPS sign-in and
   redirects, current hostname indicator and Home; keep non-HTTPS guard intact.
   Confirm other apps' settings and browser profiles are unchanged.

## Native picker, downloads, permissions and sharing

- Use the MDN file input example at https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/file
  with a synthetic JPEG. Verify Browse opens, selecting a file returns its name,
  Cancel works, and no new permissions are required compared with the known
  working configuration. Use a file grant only as needed; compare the opt-in
  compatibility setting off/on and revoke after testing if unnecessary.
- Verify the guard is restored when all file grants or the compatibility option
  are revoked. Test media indexing scope and unexpected picker dialogue boxes. The
  removed debug picker is not required for ordinary file selection.
- Test a synthetic file download with Downloads on/off and after revocation;
  verify no automatic execution. Test camera and microphone separately, with
  site-level deny/allow, indicators and revocation, then shared file grants and
  Audio. Do not expose personal files or real subjects.
- Verify native link sharing consent and cancellation. Test a synthetic URL
  with query/fragment; copy strips these, full sharing warns about disclosure.
- Verify startup checks and denied file access across distinct apps; confirm
  runtime cannot invoke registrar. Test live D-Bus and network/IPC scope
  independently. Never disclose the authorisation capability in logs.

## Lifecycle and dependency release gates

- Add two disposable apps. Leave both running, remove one in WebNest and verify
  only that runtime closes. Test retain-data and erase-data modes separately;
  if closure fails, removal must be refused rather than delete a live profile.
- Test final package removal only with disposable profiles after recovery and
  backup planning. Check launchers, profiles, records, owner data and reinstall.
  Upgrade must not run final-uninstall clean-up.
- On a clean supported test environment install WebNest with no next153 packages
  preinstalled, using the intended trusted repository or approved complete kit.
  Confirm all six resolve, native picker opens, stock browser is unchanged,
  no extra community browser launcher is needed, updates work and uninstall
  does not remove an engine still needed by another installed app.
- Check actual engine patch level and current security fixes before publishing.
  Use the ordinary installer, never bypass package/dependency verification.
