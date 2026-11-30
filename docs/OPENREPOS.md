# OpenRepos / Storeman distribution

Follow [START-HERE.md](../START-HERE.md) for the maintainer procedure.
The source is ready for public review, not public binary distribution.
See [the draft listing](OPENREPOS-LISTING.md), [security](../SECURITY.md),
[release checklist](../RELEASE-CHECKLIST.md) and [dependencies](DEPENDENCIES.md).

The candidate staging tool produces the ARM64 application RPM, exact matching
source, RPM metadata, dependency list, checksums, draft listing and icon. It does
not install, sign or upload. The separate engine kit builder only assembles
approved packages supplied by the operator. It never fetches or installs packages.

As of 2026-11-30 OpenRepos reports read-only mode. Its historical dependency
selection mechanism should be verified against the live publisher interface.
Storeman is the client; OpenRepos is the publishing service. No end-user terminal
commands should be necessary once repository dependencies are configured.
