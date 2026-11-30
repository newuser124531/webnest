# Privacy notice - development preview

WebNest is a local website-app manager. Its source implements no WebNest account,
analytics, telemetry endpoint, cloud storage, sync or sale of personal data.
This does not describe the policies of Sailfish OS, the rendering engine, the
sites loaded in WebNest, or other apps opened by the user.

## Data kept on the device

- The manager/registrar store app names, HTTPS start addresses, generated IDs,
  settings and icons. System registration metadata is not a secret vault; it
  is deliberately readable by the manager and may be readable by other local
  software outside the sandboxes. Do not use private tokens or personal data
  in app names or configured URLs. Query/fragment and embedded credentials are
  rejected in start addresses.
- Each runtime keeps its own Gecko profile (cookies, website storage, browsing
  data, cache), private config and synthetic isolation test results. Persistent
  profiles are intended to retain logins across restarts, even though the app
  always opens at its configured homepage after closing. Website storage may
  include personal information. WebNest is not a dedicated encrypted vault.
- Browser and OS services may independently keep logs or history. The manager
  does not intentionally copy session cookies to other apps or a server.

## Network and sharing

Opening a site sends ordinary browser requests to the site and its third-party
resources, exposing network and browser information as on the web. Its own
privacy policy applies. Icon discovery requests public resources directly from
the website in the manager without using the generated app's cookie jar;
letter icons avoid such discovery. There is no third-party favicon API.

By default external links are confirmed before native browser dispatch. An
optional per-app navigation setting allows other HTTPS websites inside the
same app, including authentication redirects. They use that app's existing
browser profile and OS grants; ordinary browser origin protections still
apply, and other apps' profiles are not shared. Off by default. Earlier redirect
or subresource requests are not guaranteed to be blocked. The external browser
uses its own profile and permissions. Native URL sharing requires confirmation
and hands the full URL (possibly including query/fragment) to the chosen system
share destination. Copy-link strips query and fragment. Review sensitive links.

## Optional access

File and hardware permissions are off by default. Enabling shared directories
allows the entire app process to access the granted directories; enabling
camera/microphone may allow capture, subject to Gecko and system permission
behavior. Downloads also expose shared transfer data. Sites may transmit any
data the user uploads or lets them capture. Revoking access on relaunch cannot
undo a previous disclosure. Review grants individually and enable only what is
needed. The separate, optional MediaIndexing grant exposes indexed file names
and metadata, potentially outside the selected folders. It is off by default.
Location and contacts are not requested by WebNest. The file-picker
compatibility option is off by default and only available with a shared-file grant.
It relaxes Gecko's background-dialog restriction, not filesystem permissions.
Unexpected picker dialogs should be cancelled; only select files you intend to share.

The default multitasking cover displays the app icon and name, not the page.
The optional native window preview may reveal the current page, including
sensitive content, to someone looking at the app switcher.

## Deletion

Clear browsing data removes the selected app's browser profile and signs it
out. Remove app and erase data also removes that app's private storage;
remove launcher only retains it. Files already downloaded to shared folders,
shared transfer records, and data already disclosed to websites or other apps
are not guaranteed to be deleted. Removal requests cooperative closure and refuses to delete an active profile. Clearing browsing data still requires the app to be closed. Final RPM removal in 0.2.4 attempts to remove registered system files and retains private user data. This path is not yet tested on-device; retained IDs are not automatically restored by reinstalling. No guarantee of secure overwriting
of storage blocks, snapshots or external backups is made.

Privacy controls and permission behavior are subject to on-device verification;
see SECURITY.md for current limits and unresolved issues.

## Administration authorization (0.2.7 private preview)

The active-owner policy does not require a new password prompt for management changes. Unsandboxed software running as the device owner may be able to invoke the registrar's fixed operations; do not assume the capability is secret. WebNest's generated browser processes retain their separate Sailjail restrictions. See SECURITY.md for the release-blocking limitation.

Engine packages are obtained through the normal package manager. WebNest does not
operate a separate package-download or update service.
