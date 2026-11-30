# Registration redesign (release blocker)

WebNest's current on-demand root D-Bus service is an implementation choice,
not the source of sandbox isolation. Sailjail enforces the runtime's declared
identity and permissions. The 0.2.4-0.2.6 interactive PolicyKit authorisation failed on the original phone. 0.2.7 restores the 0.2.3 active-owner authorisation as a private recovery measure only. An owner-readable capability is not strong authentication. Eliminating or independently hardening the service remains a release blocker.

## Preferred route: OS-supported registration without a custom root service

The stock browser's removable shortcuts use desktop Type=Link. That is not
itself an independently sandboxed application. First verify whether supported
user-level launcher registration can dispatch to an independently identified
Sailjail runtime. Test the launcher grid, native removal, unique sandbox
identity, and enforcement of the restricted profile. A user-writable desktop
file is not by itself evidence of enforced isolation. Do not use a plain URL
shortcut to the system browser or an unsandboxed runtime as a substitute.

If this cannot be achieved, investigate individual minimal packages installed
and removed through Sailfish's existing PackageKit/launcher infrastructure,
with OS authorisation. Each package would own its launcher and fixed profile;
the common browser runtime would remain a dependency. Verify whether supported
package creation/installation can occur without a custom elevated service or
an excessively broad manager grant. This design is not yet implemented or
validated. Do not modify the system launcher or grant arbitrary package
installation rights merely to implement a convenient UI.

If neither route meets the requirements, minimise and independently audit any
remaining registrar. Require appropriately scoped OS-mediated authorisation
for mutations, rather than trusting an owner-readable capability or merely an
active owner session. Keep generated web runtimes unable to invoke it.

## Lifecycle and isolation acceptance tests

- Per-app start, permissions and profile identity verified at the OS level.
- Native launcher removal acts only on the selected web app, including
  reconciliation with manager state and a clear data-retention policy.
- In-manager removal requests graceful closure of the exact runtime, waits for
  process exit and profile-lock release, then removes registration. If closure
  fails, refuse deletion; never use broad process-name matches or force-delete
  a live profile. Do not disrupt another web app's session.
- Test positive and negative file access, cookie persistence, D-Bus access,
  process isolation and permission grant/revocation with synthetic data.
  Shared granted directories and network access remain potential communication
  paths; do not claim complete IPC or network isolation without evidence.
- Test clean upgrade/uninstall, interrupted transactions, and recovery before
  publishing a binary. Keep existing user profiles intact during migration.

## 0.2.4 finding and implementation

Sailjaild's application registry watches system application directories; the
stock browser's user-home Type=Link shortcut is not an independently registered
Sailjail application. A user-level descriptor supplied directly to sailjail is
not sufficient evidence that Lipstick will recognise it and preserve its
identity. Native application removal uses a package ownership lookup; see
https://forum.sailfishos.org/t/4-0-1-45-bash-regression-request-to-include-it-as-standard-again/4659 .

Preferred next experiment: create an independently owned minimal test RPM with
a unique Sailjail descriptor using the existing OS installation handler; verify
native X removal and independent sandbox enforcement without adding broad
ApplicationInstallation privileges or a custom root package-signing path. Then
investigate safe per-app package generation and migration of existing IDs.
Do not patch Lipstick or use plain URL shortcuts as a substitute. No claim that
on-device dynamic RPM creation/installation is currently supported.

The interim close protocol uses one root-owned marker under the selected app's
system directory, plus process-exit and unprivileged session-lock checks; no
new D-Bus grants to peer runtimes. Package removal attempts scoped clean-up and
retains owner profiles. Native launcher X and root-service elimination remain
release blockers. These mechanisms require testing on the target device.

References:
- https://docs.sailfishos.org/Develop/Apps/Sandboxing/
- https://github.com/sailfishos/sailjail
- https://github.com/sailfishos/sailfish-browser
- https://github.com/sailfishos/lipstick
