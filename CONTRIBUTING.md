# Contributing

This is a personal-use project with no promised maintenance schedule. Improvements, forks and replacement implementations are welcome under the MIT licence. Start with the [code guide](docs/CODE-GUIDE.md) for entry points, trust boundaries, storage and lifecycle.

Please keep changes narrow, reproducible and compatible with the supported
Sailfish/Gecko versions. Use a disposable web app and synthetic test data.
Never commit personal browsing data, cookies, registrar capabilities, private
addresses, credentials or complete device logs.

1. Run `python3 -m unittest discover -s tests -v` and `node tests/test_external_links.js`, then `sh -n build.sh`. Validate all QML syntax with a Qt 5 parser.
2. Keep the privileged registrar small. All new system paths, permission flags
   and D-Bus methods require explicit review. Do not weaken the sandbox to
   make a test pass.
3. Build with the pinned ARM64 Docker image and test on Sailfish. Record actual
   OS/engine, results and remaining limitations in the pull request.
4. Update tests, changelog and documentation. Security reports should be private
   (see SECURITY.md), not public issue attachments.

5. Follow docs/DEPENDENCIES.md before packaging or redistributing Gecko.
