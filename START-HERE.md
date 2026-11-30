# Build and release WebNest via GitHub / Harpoon

For ordinary installation use [README](README.md) and [installation/dependencies](docs/DEPENDENCIES.md). This is a maintainer workflow. The release candidate is not security-cleared for general binary distribution; read [release checklist](RELEASE-CHECKLIST.md) first.

## 1. Set up a source repository

Use a clean clone of the project's GitHub repository, or an empty repository for a new fork. Review Git author/committer/tagger identities before publishing; Git metadata is public and may expose a personal email even when using a pseudonymous account. Use your chosen GitHub account's noreply email if appropriate. Never commit profiles, logs, credentials or registrar capabilities.

## 2. Build on an ARM64 Mac or Linux host

Start Docker Desktop (or Docker Engine). Install Python 3 and Node.js for tests. From the repository root:

```sh
python3 tools/build_openrepos.py --project-url https://github.com/newuser124531/webnest --output ../WebNest-0.3.0-rc1-review
```

For a fork substitute its HTTPS project URL. The historical script filename is retained to avoid breaking tooling; the script does not connect to a distribution site. It runs tests, stages the allowlisted files, builds with the pinned Sailfish image and verifies RPM metadata/dependencies. The output must be a new directory. Use a different output directory for repeat builds. Node tests are skipped if unavailable; run them separately before release. Sailfish QML runtime validation and device tests remain separate.

On macOS, if fixture tests reject paths through `/var`, ensure the fixture root is canonical (`self.root = Path(self.tmp.name).resolve()` in `tests/test_registry.py`). Do not disable runtime symlink checks.

## 3. Check and stage the release

```sh
cd ../WebNest-0.3.0-rc1-review
shasum -a 256 -c SHA256SUMS
```

The output contains one application RPM, matching source ZIP, metadata reports, checksum manifest, icon, GitHub release notes and release/security documentation. Do not upload debuginfo or debugsource. Source and binary should match; if the source is already tagged, do not change that tag to point at a different build. For documentation-only changes on the default branch, leave the existing release tag and binary unchanged; edit the release description separately. If rebuilding with changed source, create a new release tag and increase the RPM version/release appropriately.

## 4. Validate on device and resolve release gates

Follow [Device tests](docs/DEVICE-TESTS.md) and [Release checklist](RELEASE-CHECKLIST.md). Do not test final uninstall on a phone with valuable registrations. Verify private-data retention, scoped removal, trusted engine updates, and dependency installation on a disposable stock-only device. The root registrar authorisation compromise remains unresolved. No security review or clean dependency transaction is implied by passing local tests.

## 5. GitHub Releases and Harpoon

Use the [Harpoon guide](docs/HARPOON.md). The public source repository can be used for review; the candidate binary remains an opt-in testing artefact and is not approved as a stable release. A published pre-release is publicly downloadable. Attach only the intended application RPM to a suitable release; do not attach unrelated engine RPMs to the same release expecting Harpoon to resolve dependencies. Keep the RPM and source tag immutable. For users, the upstream dependency source must already be enabled or the matched RPMs installed.

See [Code guide](docs/CODE-GUIDE.md) for implementation details and [Contributing](CONTRIBUTING.md) for proposed changes.
