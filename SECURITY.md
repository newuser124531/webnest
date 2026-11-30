# Security model and review status

WebNest 0.3.0 RC1 is a personal-use release candidate, not a security-audited product. Its registrar uses the authorisation model restored in 0.2.7. Public binary distribution remains blocked pending review. Do not rely on this build for sensitive or high-risk browsing. Active maintenance and security updates are not guaranteed.

## Intended boundary

A generated web app has a distinct process, Sailjail identity and private
configuration, data and cache locations. The default runtime launcher requests
Internet plus a minimal custom Gecko-resource profile; Sailfish's Base policy
also applies. No optional file or hardware grants are enabled by default.
Separate cookie storage is a browser-level consequence of separate Gecko
profiles, not a replacement for OS isolation. Prior device tests showed that
tested synthetic files and cookies were isolated across two runtimes.

The preflight checks validate expected identity, NoNewPrivs and seccomp,
profile readiness and access to synthetic files; they fail closed on failure.
They do not establish complete filesystem, IPC, hardware or network isolation.
The trusted base includes Sailfish, Sailjail/Firejail, the Gecko/QML engine,
Qt, OS services and the WebNest code. A vulnerability in any of these can
invalidate assumptions. No formal guarantee against a compromised browser,
root, physical attacker, or other unsandboxed owner-UID code is made.

## Optional permissions

The manager maps typed booleans to a fixed allowlist: Downloads, Pictures,
Documents, Videos, Music, Audio, Camera, Microphone and MediaIndexing. Other requested flags
are rejected. Downloads additionally enables limited native transfer-engine
integration and shared transfer metadata access. Neither the full stock
WebView profile nor arbitrary caller-supplied profile snippets are accepted.
The actual OS permission definitions, including transitive grants (e.g. Audio
and Microphone), must be reviewed on the supported firmware. Shared directory
access is read/write, not limited to one picked file. Permission grants affect
all sites/code in that app. Closing and relaunching is required for revocation;
revocation cannot undo previous access or disclosure. The native file picker and covers were reported working on the original phone; wider validation, including camera/microphone prompts and downloads, remains necessary. Never assume a website
permission prompt is equivalent to a narrowly scoped OS file permission.
The optional MediaIndexing grant permits metadata queries to the media index
and may reveal names and metadata outside the granted folders. It is disabled
by default; the actual platform scope must be tested. The native window cover
preview is opt-in and may disclose private page contents to the app switcher.

## Network and content policy

Internet allows network access, including potentially local network services.
HTTPS-only mode, cookie policy, tracking protection, pop-up policy and media
preferences are requested from Gecko. Test their actual enforcement. The
packaged link-click hook is limited to trusted clicks in the top-level document,
provides only a URL candidate, and cannot open an external app by itself. The
native URL-change fallback can be late. A confirmation dialogue box protects the
handover to the system browser; it does not guarantee zero external requests.
Subresources, redirects, iframe activity, custom navigation mechanisms and
Gecko vulnerabilities are not fully controlled. Optional cross-domain HTTPS
navigation disables the click-interception hook for that app, preserves native
navigation and displays the other hostname. It does not change Sailjail grants,
origin protections, pop-up or cookie settings. Every visited website runs in
the same app sandbox, so only enable the option for apps whose cross-domain
navigation you trust. External OAuth flows may still fail; this is not a
pop-up or identity-provider compatibility fix.
The app is not a VPN, network firewall or full content-blocking engine.
The share action explicitly warns about sensitive parameters in the full URL.

## Privileged registrar: required review

The on-demand system D-Bus registrar runs as root to create/update/remove
system launchers, restricted profiles and root-owned registration metadata.
The manager itself is not root. The registrar accepts fixed typed actions,
validated HTTPS start URLs and generated identities; it does not accept
arbitrary commands, write paths or permission directives. It uses a fixed
permission allowlist, path/symlink checks, registry locking and per-file
atomic writes. Owner-directory operations drop to the device owner's UID.
The root service neither fetches nor decodes remote images.

Remaining risks and review tasks:

- The 0.2.7 registrar restores the 0.2.3 `org.webnest.manage-webapps` policy: active sessions `yes`, inactive and other sessions `no`, and a non-interactive PolicyKit request (flags 0). It still checks the device-owner UID, the capability, the affirmative policy result, and the caller UID again before executing an operation. No fallback is used on denial, challenge, or timeout. **This removes the fresh authentication requirement intended in 0.2.4-0.2.6.** Unsandboxed owner code can read the mode-0644 capability and may invoke fixed management operations in the active session without asking the user, including destructive operations. The manager-only D-Bus grants and runtime isolation checks are unchanged; they are not comprehensive security guarantees. This trade-off is for private testing only. System policy overrides and privileged attackers remain outside this assurance.
- Verify D-Bus policy against untrusted apps, including denied method calls
  with a valid capability in a controlled test. Never publish the capability.
- Audit filesystem ownership, symlink/hardlink and race conditions, owner-worker
  transitions, process/session lock ordering, cancellation and concurrent
  launch/configuration/erase. Multi-file updates are not a single transaction;
  ordinary failure rollback tests do not prove crash/power-loss recovery.
- Review manager icon downloads and decoder limits, redirects, URL parsing,
  DNS rebinding/private addresses, TLS, browser media prompts, native file
  pickers and sharing. Review the community ESR153 engine's update path.
- Verify final-uninstall clean-up and profile-retention/recovery on-device. The new clean-up validates known registration paths, requests app closure, checks locks, and retains owner files. The package scriptlet is not a fully atomic multi-app transaction.

Prefer elimination of the custom root registrar in favour of a supported OS
registration/package mechanism; do not sacrifice independent sandboxes for
rootless convenience. See docs/REGISTRATION-REDESIGN.md. The custom service remains; the earlier authorisation action is restored in 0.2.7, not independently audited or proven in this build.

The included registry and mocked authorisation tests exercise local, temporary filesystem operations
including permissions and rollback. They do not exercise the live D-Bus service
as root, the OS sandbox, the C++/QML runtime or device hardware. Independent
review and device verification are release gates.

## Reporting

Please report suspected vulnerabilities privately to the repository maintainer.
A maintainer contact or private vulnerability-reporting channel must be set up
before public distribution. Do not post exploits, authorisation tokens, cookie
values, personal URLs or personal files in public issues. Include version,
firmware, engine version and a synthetic reproduction when possible.

## File-picker compatibility (introduced in 0.2.5)

The opt-in is available only with at least one explicit shared-file grant. It
sets Gecko's `browser.disable_pickers_background_tabs` to false in that app's
profile, relaxing the guard against background pages opening picker dialogue boxes.
The guard is explicitly restored on restart when disabled or when all file
grants are revoked. It adds no Sailjail permissions and does not select or upload
a file automatically. It may nevertheless permit misleading or unexpected picker
dialogue boxes; cancel unexpected prompts. This workaround is not a permanent security
fix. Verify foreground/focus handling in the upstream embedding before public
release. No changes to root service authorisation or the native isolation checks.

### Authorisation compatibility regression (0.2.6)

On a Jolla Phone 2026, 0.2.5 returned a generic system authorisation error even when adding an app after reinstall. 0.2.6 uses a separate system bus connection and explicit call signatures, with stage-specific diagnostics and bounded authorisation timeout. This does not prove an authentication agent is available; no mutation may proceed without an affirmative authorisation result and a rechecked caller UID. Mocked unit tests cover these checks but are not device integration tests. No new permissions or fallback are introduced.

### Private recovery (0.2.7)

The 0.2.6 device journal establishes that the interactive authorisation call was reached; it does not establish the cause of the authentication failure. To recover functionality, 0.2.7 restores the earlier non-interactive authorisation policy rather than attempting fresh authentication or weakening the browser sandbox. The earlier policy was reported working in 0.2.3. Replacement of the custom root registrar or independent review of a stronger compatible authorisation mechanism remains a release blocker.

## Engine distribution (0.2.10)

The six community engine RPMs are declared as runtime dependencies. Missing
packages must be resolved by the normal trusted package manager, not by the root
registrar. See docs/DEPENDENCIES.md for the verified 153.2.0 community listing
versus Mozilla's 153.8.0 release as of 30 November 2026. The private compatibility
floor is not a safe-version assertion. A current, patched engine and maintainable
update route are additional release blockers. The kit assembler checks approved
hashes and RPM metadata; it does not authenticate the source of those hashes,
verify security backports, or install packages. No third-party binaries ship here.

The temporary picker diagnostics and frame observer have been removed from the
normal runtime. Native picker integration, mandatory preflight and optional
background-picker compatibility remain. Registrar and Sailjail profiles are unchanged.
