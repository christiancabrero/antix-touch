<p align="center">
  <strong>English</strong> |
  <a href="README.es.md">Español</a>
</p>

# antiX Touch

[![Base Distro](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#update-architecture)
[![Target](https://img.shields.io/badge/Verified%20Device-bq%20Edison%203%20Mini%20(x86__64)-22c55e?style=flat-square)](#verified-hardware-matrix)
[![Companion Repo](https://img.shields.io/badge/Post--Install%20Scripts-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![License: MIT](https://img.shields.io/badge/Build%20%26%20Scripts-MIT-64748b?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/Collaborations-PRs%20Welcome%20(Reviewed)-f59e0b?style=flat-square)](CONTRIBUTING.md)

> **antiX Touch** is an unofficial, community-built, touch-first Live ISO variant based on **antiX Linux 26.1 (Debian 13 Trixie, Linux 6.6.x)**, tailored for Intel Bay Trail x86_64 tablets starting with the **bq Edison 3 Mini**.
>
> Looking to apply the touch UX & drivers on top of an existing antiX or Debian installation instead of using the Live ISO? See the companion post-installation repository **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Key Features Included Out of the Box

- **`EdisonTouch` IceWM Touch Theme:** 46 px dark slate taskbar, 40 px touch titlebars with circular controls, single-tap submenus, and spaced bottom-right taskbar tray icons.
- **Clean Taskbar Indicators:**
  - Plain **text-only battery percentage** (`XX%`) matching the IceWM clock font size.
  - Custom **white 4-arc segmented Wi-Fi icon** reflecting live signal quality, automatically dimmed when disconnected, zero signal, or without internet/ping.
- **Orientation-Aware Default Wallpapers:** Native `1280×800` landscape & `800×1280` portrait `antiX LINUX TOUCH` wallpapers that swap automatically during 4-way gyroscope rotation behind a smooth animated overlay.
- **Touch Camera App (`edison-camera-app.py`):** Live viewfinder preview, instant photo capture (`~/Pictures/`), live MP4 video recording (`REC`), multi-camera switcher (Front / Rear / USB OTG), and rounded gallery thumbnail shortcut.
- **Refined Audio Feedback:** WirePlumber anti-suspend configuration eliminates Bay Trail / ALC5640 first-press electrical pops, paired with a soft low-frequency volume tap sound.
- **Bluetooth (`RTL8723BS`) + Wi-Fi Simultaneously:** Uses `rtk_hciattach` (`-O0`, 3 Mbps H5) + official redistributable `linux-firmware` blobs with **0 Wi-Fi drops**.
- **5-Language UI (`i18n`):** Defaults to English (`en`) with complete translations for Spanish (`es`), French (`fr`), Chinese (`zh`), and Japanese (`ja`).
- **Live + Persistent/Installed Ready:** Injects cleanly into `/home/demo` AND `/etc/skel` so installing to eMMC via the standard antiX Installer preserves the full antiX Touch setup.

---

## Update Architecture

antiX Touch **never forks or replaces official OS repositories**:

1. **Official OS, Kernel & Security Updates:** Received directly from the official **antiX Linux** and **Debian Trixie** `apt` repositories (`sudo apt update && sudo apt upgrade`).
2. **antiX Touch Script Suite Updates:** Pulled directly from **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)** anytime via the desktop shortcut **Update Touch Scripts** or terminal:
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

## ISO Release & Reproducible Build

> **Note on GitHub Releases size limit:** The full hybrid UEFI+BIOS Live ISO (`antiX-Touch-26.1-Edison3Mini-x64.iso`) is **2,338.9 MiB (~2.28 GiB)**, slightly above GitHub Releases' 2 GiB single-file limit. Releases are either provided as split parts (`cat antiX-Touch-26.1.iso.part_* > antiX-Touch-26.1-Edison3Mini-x64.iso`) or can be rebuilt locally in ~12 seconds from any official `antiX-26.1_x64-full.iso`.

### Rebuild Locally from Official antiX ISO

Requirements: `python3`, `xorriso`, `iasl` (`acpica-tools`), `cpio`, and official `antiX-26.1_x64-full.iso`.

```bash
git clone https://github.com/christiancabrero/bq-edison-3-mini-linux.git
git clone https://github.com/christiancabrero/antix-touch.git
cd antix-touch
EDISON_REPO=../bq-edison-3-mini-linux \
EDISON_ASSETS=/path/to/prebuilt-assets \
  python3 build/build-antix-touch-iso.py /path/to/antiX-26.1_x64-full.iso ./antiX-Touch-26.1-Edison3Mini-x64.iso
```

### Flash to USB (64-bit UEFI)

```bash
sudo dd if=antiX-Touch-26.1-Edison3Mini-x64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```
Boot the bq Edison 3 Mini via USB OTG hub (`Esc` / `F7` → select USB UEFI drive; Secure Boot disabled).

---

## Collaborating & Contributing

Community pull requests for new Bay Trail / Cherry Trail tablets, rear camera reverse-engineering, additional translations, and touch UX improvements are **welcome**!
All contributions go through **Pull Requests reviewed and approved by `@christiancabrero`** before merging to `main`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`.github/CODEOWNERS`](.github/CODEOWNERS).

---

## Legal Disclaimer & License Compliance

- **Unofficial Community Derivative:** **antiX Touch** is an independent community spin and is **not** officially affiliated with or endorsed by antiX Linux or Debian. All trademarks belong to their respective owners.
- **Original Scripts, Build System & Docs:** Licensed under the **MIT License** ([`LICENSE`](LICENSE)).
- **GPL-2.0 Kernel & Bluetooth Components:** Linux `v6.6.139` `staging/media/atomisp` modules (`GPL-2.0`) and `rtk_hciattach` (`GPL-2.0-or-later`, derived from BlueZ / `lwfinger/rtl8723bs_bt`).
- **Official Redistributable Firmware:** Strictly sourced from upstream `linux-firmware.git`:
  - `shisp_2400b0_v21.bin` — [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc)
  - `rtl8723bs_fw.bin` & `rtl8723bs_config.bin` — [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt)
- See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for complete attributions and source links.
