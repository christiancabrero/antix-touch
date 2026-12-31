# Contributing to antiX Touch

Thank you for your interest in contributing to **antiX Touch**! Community collaboration is welcome for new tablet profiles, hardware drivers (e.g., rear MIPI cameras), translations, and touch UX improvements.

## Pull Request Workflow (Maintainer Approval Required)

1. **Fork** this repository (`christiancabrero/antix-touch`) to your GitHub account.
2. Create a descriptive branch from `main` (e.g. `feat/rear-camera-ssdt`, `fix/tray-spacing`, `i18n/de-translation`).
3. Make your changes and test them cleanly:
   - Never include personal credentials, Wi-Fi SSIDs/passwords, private IP addresses, or personal photos.
   - Ensure all Python scripts pass `python3 -m py_compile` and shell scripts pass `bash -n`.
   - Keep all license requirements intact: do **not** commit non-redistributable OEM binary blobs without an explicit redistributable license.
4. Open a **Pull Request** against `main` filling out the PR template.
5. Every Pull Request requires review and approval from **`@christiancabrero`** (defined in `.github/CODEOWNERS`) before merging.

## Where Should Changes Go?

- **Post-install scripts, i18n, IceWM theme, Camera App, OSD & ACPI SSDTs:** Submit PRs to the companion repository [`christiancabrero/bq-edison-3-mini-linux`](https://github.com/christiancabrero/bq-edison-3-mini-linux) so existing installations receive updates automatically via `edison-update-suite.sh`.
- **ISO build scripts, Live boot hooks, device profiles, and ISO release documentation:** Submit PRs directly to this repository (`christiancabrero/antix-touch`).
