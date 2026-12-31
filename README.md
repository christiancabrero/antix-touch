<p align="center">
  <strong>English</strong> |
  <a href="README.es.md">Español</a>
</p>

# antiX Touch — Touch-First Linux Live ISO for Intel Bay Trail Tablets

[![Base Distro](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#update-architecture)
[![Target](https://img.shields.io/badge/Verified%20Device-bq%20Edison%203%20Mini%20(x86__64)-22c55e?style=flat-square)](#verified-hardware-matrix)
[![Companion Repo](https://img.shields.io/badge/Post--Install%20Scripts-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Release](https://img.shields.io/badge/Live%20ISO-v26.1%20Download-0ea5e9?style=flat-square)](https://github.com/christiancabrero/antix-touch/releases)
[![License: MIT](https://img.shields.io/badge/Build%20%26%20Scripts-MIT-64748b?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/Collaborations-PRs%20Welcome%20(Reviewed)-f59e0b?style=flat-square)](CONTRIBUTING.md)

> **antiX Touch** is an unofficial, community-built, touch-first **Linux Live ISO** variant based on **antiX Linux 26.1 (Debian 13 Trixie, Linux 6.6.x + IceWM)**, engineered to revive lightweight Intel Atom Bay Trail x86_64 tablets (1 GB RAM / 16 GB eMMC) — starting with the **bq Edison 3 Mini** — with working touchscreen, 4-way auto-rotation, Bluetooth, OV2680 front camera, touch keyboard, and official upstream OS updates.
>
> Already running antiX or Debian on your tablet? Install the scripts directly via the companion repository **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Desktop & Touch UX Screenshots

![antiX Touch landscape desktop with touch shortcuts and Conky widget](docs/screenshots/01-desktop-landscape.png)
*Figure 1 — Native 1280×800 landscape desktop powered by IceWM (`EdisonTouch` theme), touch shortcuts, taskbar telemetry, and live Battery/Wi-Fi/System widget.*

![antiX Touch portrait desktop after 4-way gyroscope rotation](docs/screenshots/02-desktop-portrait.png)
*Figure 2 — 800×1280 portrait mode after automatic 4-way gyroscope rotation with orientation-aware wallpaper swapping and intact touch gestures.*

![Animated rotation transition overlay](docs/screenshots/03-rotate-overlay.png)
*Figure 3 — Smooth fullscreen rotation splash overlay masking `xrandr` redraws between landscape and portrait orientations.*

![Custom dark floating touch keyboard](docs/screenshots/05-floating-keyboard.png)
*Figure 4 — Custom dark `EdisonTouch` Onboard keyboard with docked, transparent full-width, centered floating, and 4-corner draggable modes.*

![Charger connected animated OSD pill](docs/screenshots/06-power-osd-pill.png)
*Figure 5 — Animated GTK3/Cairo charger plug/unplug OSD pill with live AXP288 battery percentage and voltage.*

![Physical volume button OSD pill](docs/screenshots/07-volume-osd-pill.png)
*Figure 6 — Hardware Volume Up/Down (`gpio-keys`) OSD pill paired with WirePlumber anti-pop audio fix and soft low-frequency feedback.*

---

## Included Official Orientation-Aware Wallpapers (4 Wallpapers / 2 Pairs)

Both pairs (`2000×1250` landscape & `1250×2000` portrait) are pre-installed in `/usr/local/share/wallpapers/antix-touch/` and automatically switch orientation when you rotate the tablet:

![antiX Touch Neon Diamond Landscape Wallpaper](wallpapers/antix-touch-landscape.jpg)
*Default Pack — Neon Diamond (`antix-touch-landscape.jpg` / `antix-touch-portrait.jpg`).*

![antiX Touch Minimal Geometric Landscape Wallpaper](wallpapers/antix-touch-minimal-landscape.jpg)
*Alternate Pack — Minimal Geometric (`antix-touch-minimal-landscape.jpg` / `antix-touch-minimal-portrait.jpg`).*

---

## Key Features Included Out of the Box

- **`EdisonTouch` IceWM Touch Theme:** 46 px dark slate taskbar, 40 px touch titlebars with circular controls, single-tap submenus, and spaced bottom-right taskbar tray icons.
- **Clean Taskbar Indicators:**
  - Plain **text-only battery percentage** (`XX%`) matching the IceWM clock font size.
  - Custom **white 4-arc segmented Wi-Fi icon** reflecting live signal quality, automatically dimmed when disconnected, zero signal, or without internet/ping.
- **Touch Camera App (`edison-camera-app.py`):** Live viewfinder preview, instant photo capture (`~/Pictures/`), live MP4 video recording (`REC`), multi-camera switcher (Front / Rear / USB OTG), and rounded gallery thumbnail shortcut.
- **Refined Audio Feedback:** WirePlumber anti-suspend configuration eliminates Bay Trail / ALC5640 first-press electrical pops, paired with a soft low-frequency volume tap sound.
- **Bluetooth (`RTL8723BS`) + Wi-Fi Simultaneously:** Uses `rtk_hciattach` (`-O0`, 3 Mbps H5) + official redistributable `linux-firmware` blobs with **0 Wi-Fi drops**.
- **5-Language UI (`i18n`):** Defaults to English (`en`) with complete translations for Spanish (`es`), French (`fr`), Chinese (`zh`), and Japanese (`ja`).
- **Live + Installed Ready:** Configures both `/home/demo` AND `/etc/skel` so installing to eMMC via the antiX Installer keeps the entire antiX Touch environment intact.

---

## Update Architecture

antiX Touch **never forks or replaces official OS repositories**:

1. **Official OS, Kernel & Security Updates:** Received directly from the official **antiX Linux** and **Debian Trixie** `apt` repositories (`sudo apt update && sudo apt upgrade`).
2. **antiX Touch Script Suite Updates:** Pulled directly from **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)** anytime via the **Update Touch Scripts** shortcut or terminal:
   ```bash
   sudo edison-update-suite.sh
   ```

---

## Verified Hardware Matrix (bq Edison 3 Mini)

| Component | Hardware / Chipset | Status | Notes |
| :--- | :--- | :---: | :--- |
| **Touchscreen** | Goodix GT9271 (`GDIX1001`) | ✅ Verified | Rock-solid via mainline `i2c-gpio` (`LOON0005`) ACPI SSDT |
| **Gyroscope / Accel** | InvenSense `INVN6500` / MPU6050 | ✅ Verified | 4-way auto-rotation + animated transition overlay + orientation wallpapers |
| **Wi-Fi** | Realtek RTL8723BS SDIO (`wlan0`) | ✅ Verified | Stable connection + white 4-arc signal tray icon + Conky widget |
| **Bluetooth** | Realtek RTL8723BS UART (`/dev/ttyS1`) | ✅ Verified | `rtk_hciattach` (`-O0`, 3 Mbps H5) + official `linux-firmware` + BlueZ |
| **Front Camera** | OmniVision **OV2680** (2 MP, AtomISP2400) | ✅ Verified | Live preview, photo & MP4 video via `edison-camera-app.py` |
| **Rear Camera** | Rear MIPI CSI-2 sensor | ⚠️ WIP | Currently non-responsive on I2C2; USB OTG webcams (`uvcvideo`) work plug-and-play |
| **Audio & Buttons** | SOF Bay Trail + ALC5640 + `gpio-keys` | ✅ Verified | Internal speakers default, anti-pop DAC rule, soft volume tap + OSD pill |
| **PMIC / Battery** | X-Powers AXP288 | ✅ Verified | Text-only taskbar `%`, plug/unplug OSD, low-voltage alerts (< 15% / 3.60 V) |

---

## Download Live ISO & Reassemble (Releases)

Download `part01`, `part02`, and `SHA256SUMS.txt` from **[Releases](https://github.com/christiancabrero/antix-touch/releases)** (split into 2 parts to stay under GitHub Releases' 2 GiB per-file limit):

```bash
# Linux / macOS
cat antiX-Touch-26.1-Edison3Mini-x64.iso.part01 antiX-Touch-26.1-Edison3Mini-x64.iso.part02 > antiX-Touch-26.1-Edison3Mini-x64.iso
sha256sum -c SHA256SUMS.txt

# Flash to USB (64-bit UEFI)
sudo dd if=antiX-Touch-26.1-Edison3Mini-x64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

---

## Collaborating & Contributing

Community pull requests for new Bay Trail / Cherry Trail tablets, rear camera reverse-engineering, additional translations, and touch UX improvements are **welcome**! All PRs targeting `main` require review and approval from `@christiancabrero`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`.github/CODEOWNERS`](.github/CODEOWNERS).

---

## Legal Disclaimer & License Compliance

- **Unofficial Community Derivative:** **antiX Touch** is an independent community spin and is **not** officially affiliated with or endorsed by antiX Linux or Debian.
- **Original Scripts, Build System & Docs:** Licensed under the **MIT License** ([`LICENSE`](LICENSE)).
- **GPL-2.0 Kernel & Bluetooth Components:** Linux `v6.6.139` `staging/media/atomisp` modules (`GPL-2.0`) and `rtk_hciattach` (`GPL-2.0-or-later`, derived from BlueZ / `lwfinger/rtl8723bs_bt`).
- **Official Redistributable Firmware (`linux-firmware.git`):**
  - `shisp_2400b0_v21.bin` — [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc)
  - `rtl8723bs_fw.bin` & `rtl8723bs_config.bin` — [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt)
- See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for complete attributions.
