<p align="center">
  <img src="assets/antix-touch-logo.png" alt="antiX Linux Touch Logo" width="210" />
</p>

<p align="center">
  <strong>English</strong> |
  <a href="README.es.md">Español</a>
</p>

# antiX Linux Touch
## Unofficial Touch-First Live ISO *(bq Edison 3 Mini Edition)*

[![Unofficial](https://img.shields.io/badge/Unofficial%20Live%20ISO-Community%20Derivative-dc2626?style=flat-square)](#important-hardware-notice)
[![Base Distro](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#update-architecture)
[![Device Specific](https://img.shields.io/badge/Specific%20Build-bq%20Edison%203%20Mini%20Only-22c55e?style=flat-square)](#verified-hardware-matrix-bq-edison-3-mini)
[![Companion Repo](https://img.shields.io/badge/Post--Install%20Scripts-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Release](https://img.shields.io/badge/Live%20ISO-v26.1.1%20Download-0ea5e9?style=flat-square)](https://github.com/christiancabrero/antix-touch/releases)
[![License: MIT](https://img.shields.io/badge/Build%20%26%20Scripts-MIT-64748b?style=flat-square)](LICENSE)

> **antiX Touch** is an **unofficial, community-built Linux Live `.iso` distribution** based on **antiX Linux 26.1 (Debian 13 Trixie, Linux 6.6.x + IceWM)**, specifically tailored for the **bq Edison 3 Mini** tablet (Intel Atom Z3735F Bay Trail, 64-bit UEFI, 1 GB RAM, 16 GB eMMC). It is **not** an official antiX Linux or Debian release.

> [!WARNING]
> **Important Hardware Notice (bq Edison 3 Mini Specific Edition):**
> This Live `.iso` embeds hardware-specific scripts, ACPI SSDT tables, and custom Linux 6.6 kernel modules (`i2c-gpio` Goodix GT9271 override, AtomISP2400, `ov5648_edison.ko`, `rtk_hciattach`) built **specifically for the bq Edison 3 Mini**. **It has NOT been tested on any other device** — kernel modules, ACPI overrides, and hardware scripts may fail or cause errors on other hardware. Treat this release strictly as a **bq Edison 3 Mini-specific build**.

Already running standard antiX or Debian on your bq Edison 3 Mini? Install the scripts directly via **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Desktop & Orientation Preview

![antiX Touch Landscape Desktop](docs/screenshots/desktop.png)
*Landscape mode (`1280×800`) on bq Edison 3 Mini — `EdisonTouch` IceWM theme, Neon Diamond orientation wallpaper, live Conky telemetry, Rotation Lock, Bluetooth (`ᛒ`/`•ᛒ•`), 4-arc Wi-Fi, and text-only battery `%`.*

![antiX Touch Portrait Desktop](docs/screenshots/desktop-portrait.png)
*Portrait mode (`800×1280`) after automatic gyroscope rotation — switches seamlessly to the portrait wallpaper while keeping desktop shortcuts, Conky top-right alignment, and touch gestures intact.*

---

## Included Official Orientation-Aware Wallpapers (4 Wallpapers / 2 Pairs)

Both pairs (`2000×1250` landscape & `1250×2000` portrait) are pre-installed in `/usr/local/share/wallpapers/antix-touch/` and automatically switch orientation when you rotate the tablet:

![antiX Touch Neon Diamond Landscape Wallpaper](wallpapers/antix-touch-landscape.jpg)
*Default Pack — Neon Diamond (`antix-touch-landscape.jpg` / `antix-touch-portrait.jpg`).*

![antiX Touch Minimal Geometric Landscape Wallpaper](wallpapers/antix-touch-minimal-landscape.jpg)
*Alternate Pack — Minimal Geometric (`antix-touch-minimal-landscape.jpg` / `antix-touch-minimal-portrait.jpg`).*

---

## Key Features Included Out of the Box

- **`EdisonTouch` IceWM Touch Theme:** 46 px dark slate taskbar, 40 px touch titlebars, single-tap submenus, native `800×1280` GRUB background (zero distortion), matching `antiX LINUX TOUCH` boot splash, and zero grey default wallpaper flash.
- **Clean Taskbar Indicators:**
  - **Rotation Lock toggle** (1-tap lock/unlock gyroscope with OSD pill).
  - **Crisp white Bluetooth icon** (dimmed + slash when OFF, bright white when ON, glowing cyan dots `•ᛒ•` when connected) launching native `blueman-manager` with **automatic A2DP audio routing** to external speakers/headsets.
  - **White 4-arc segmented Wi-Fi icon** reflecting live signal quality & ping status.
  - **Text-only battery `%`** matching the IceWM clock font size.
- **Dual MIPI Camera App (`edison-camera-app.py`):** Live real-time viewfinder with 1-tap switching between **Front 2 MP `OV2680`** and **Rear 5 MP `OV5648`**, instant JPEG photos (`~/Pictures/`), live MP4 video recording (`REC`), gallery thumbnail shortcut, plus CLI scripts (`edison-cam-front.sh` / `edison-cam-rear.sh`).
- **Refined Audio & Volume Feedback:** Stable Bay Trail SOF buffering, WirePlumber automatic priority routing (`Bluetooth A2DP > Internal Speakers > HDMI`), and soft warm volume feedback tone on both physical buttons and virtual slider.
- **5-Language UI (`i18n`):** Defaults to English (`en`) with complete translations for Spanish (`es`), French (`fr`), Chinese (`zh`), and Japanese (`ja`).
- **Live + Installed Ready:** Configures `/home/demo`, `/etc/skel`, `runit`, and `sysvinit` so installing to eMMC via the antiX Installer keeps the entire antiX Touch environment intact.

---

## Update Architecture

antiX Touch **never forks or replaces official OS repositories**:

1. **Official OS, Kernel & Security Updates:** Received directly from official **antiX Linux** and **Debian Trixie** `apt` repositories (`sudo apt update && sudo apt upgrade`).
2. **antiX Touch Script Suite Updates:** Pulled directly from **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)** anytime via the **Update Touch Scripts** shortcut or terminal:
   ```bash
   sudo edison-update-suite.sh
   ```

---

## Verified Hardware Matrix (bq Edison 3 Mini)

| Component | Hardware / Chipset | Status | Notes |
| :--- | :--- | :---: | :--- |
| **Touchscreen** | Goodix GT9271 (`GDIX1001`) | ✅ Verified | Rock-solid via mainline `i2c-gpio` (`LOON0005`) ACPI SSDT |
| **Gyroscope / Accel** | InvenSense `INVN6500` / MPU6050 | ✅ Verified | 4-way auto-rotation + 1-tap Rotation Lock + orientation wallpapers |
| **Wi-Fi** | Realtek RTL8723BS SDIO (`wlan0`) | ✅ Verified | Stable connection + white 4-arc signal tray icon + Conky widget |
| **Bluetooth & A2DP** | Realtek RTL8723BS UART (`/dev/ttyS1`) | ✅ Verified | `rtk_hciattach` + `linux-firmware` + `blueman-manager` + automatic A2DP audio routing |
| **Front Camera** | OmniVision **OV2680** (2 MP, `I2C2 @ 0x36`) | ✅ Verified | Live preview, JPEG photo & MP4 video via `edison-camera-app.py` |
| **Rear Camera** | OmniVision **OV5648** (5 MP, `I2C3 @ 0x36`) | ✅ Verified | Custom GPL-2.0 `ov5648_edison.ko` (2-lane MIPI, un-mirrored HD live preview, photo & MP4) |
| **Audio & Buttons** | SOF Bay Trail + ALC5640 + `gpio-keys` | ✅ Verified | Stable SOF buffering, BT A2DP auto-switch, soft volume feedback tone + OSD pill |
| **PMIC / Battery** | X-Powers AXP288 | ✅ Verified | Text-only taskbar `%`, plug/unplug OSD, low-voltage alerts (< 15% / 3.60 V) |

---

## Roadmap / TO-DO

- [ ] **Democratize antiX Touch to more x86_64 tablets & 2-in-1s:** Move from a bq Edison 3 Mini-specific build to a modular hardware-profile architecture supporting additional touch controllers (Goodix, Silead/GSLx680, FocalTech, Elan, Atmel, Wacom, I2C-HID), accelerometers, and Wi-Fi/BT chipsets without hardcoding device-specific ACPI tables.
- [ ] **Supported Devices Compatibility Directory:** Create and maintain a structured list of community-verified compatible devices, each with its own hardware compatibility table, ACPI/driver profile, and known quirks.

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

Community pull requests for new Bay Trail / Cherry Trail tablets, touch panel profiles, drivers, translations, and touch UX improvements are **welcome**! All PRs targeting `main` require review and approval from `@christiancabrero`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`.github/CODEOWNERS`](.github/CODEOWNERS).

---

## Legal Disclaimer & License Compliance

- **Unofficial Community Derivative:** **antiX Touch** is an independent community spin and is **not** officially affiliated with or endorsed by antiX Linux or Debian.
- **Original Scripts, Build System & Docs:** Licensed under the **MIT License** ([`LICENSE`](LICENSE)).
- **GPL-2.0 Kernel & Bluetooth Components:** Linux `v6.6.139` `staging/media/atomisp` modules (`GPL-2.0`), `ov5648_edison.ko` (`GPL-2.0`), and `rtk_hciattach` (`GPL-2.0-or-later`).
- **Official Redistributable Firmware (`linux-firmware.git`):**
  - `shisp_2400b0_v21.bin` — [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc)
  - `rtl8723bs_fw.bin` & `rtl8723bs_config.bin` — [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt)
- See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) for complete attributions.
