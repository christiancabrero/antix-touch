<p align="center">
  <img src="assets/antix-touch-logo.png" alt="Logo de antiX Linux Touch" width="210" />
</p>

<p align="center">
  <a href="README.md">English</a> |
  <strong>Español</strong>
</p>

# antiX Touch — ISO Live Linux Táctil para Tablets Intel Bay Trail

[![Base](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#arquitectura-de-actualizaciones)
[![Dispositivo](https://img.shields.io/badge/Verificado-bq%20Edison%203%20Mini%20(x86__64)-22c55e?style=flat-square)](#matriz-de-hardware-verificado-bq-edison-3-mini)
[![Repo Complementario](https://img.shields.io/badge/Scripts%20Post--Instalaci%C3%B3n-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Release](https://img.shields.io/badge/ISO%20Live-v26.1.1%20Descargar-0ea5e9?style=flat-square)](https://github.com/christiancabrero/antix-touch/releases)
[![Licencia: MIT](https://img.shields.io/badge/Build%20y%20Scripts-MIT-64748b?style=flat-square)](LICENSE)

> **antiX Touch** es una variante comunitaria no oficial en formato **ISO Live** basada en **antiX Linux 26.1 (Debian 13 Trixie, Linux 6.6.x + IceWM)**, diseñada para revivir tablets Intel Atom Bay Trail x86_64 ligeras (1 GB RAM / 16 GB eMMC) — comenzando por la **bq Edison 3 Mini** — con **el 100% del hardware operativo desde el primer arranque**: panel táctil Goodix, giroscopio 4 vías con bloqueo de giro, Bluetooth con audio A2DP automático, **AMBAS cámaras MIPI (frontal 2 MP `OV2680` + trasera 5 MP `OV5648`)**, app de cámara táctil, teclado flotante, GRUB nativo `800×1280` sin deformación, logo de arranque `antiX LINUX TOUCH` y actualizaciones oficiales de antiX/Debian.
>
> ¿Ya tienes antiX o Debian instalado? Aplica los scripts directamente desde **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Vista Previa del Escritorio

![Escritorio de antiX Touch](docs/screenshots/desktop.png)
*Escritorio nativo 1280×800 de antiX Touch 26.1 en la bq Edison 3 Mini — tema IceWM `EdisonTouch`, fondo orientativo Neon Diamond, telemetría Conky, bloqueo de rotación, Bluetooth (`ᛒ`/`•ᛒ•`), Wi-Fi de 4 arcos y `%` de batería solo texto.*

---

## Wallpapers Orientativos Oficiales Incluidos (4 Fondos / 2 Pares)

Ambos pares (`2000×1250` apaisado y `1250×2000` vertical) están preinstalados en `/usr/local/share/wallpapers/antix-touch/` y cambian automáticamente al girar la tablet:

![Wallpaper Neon Diamond](wallpapers/antix-touch-landscape.jpg)
*Pack por defecto — Neon Diamond (`antix-touch-landscape.jpg` / `antix-touch-portrait.jpg`).*

![Wallpaper Minimal Geometric](wallpapers/antix-touch-minimal-landscape.jpg)
*Pack alternativo — Minimal Geometric (`antix-touch-minimal-landscape.jpg` / `antix-touch-minimal-portrait.jpg`).*

---

## Matriz de Hardware Verificado (bq Edison 3 Mini)

| Componente | Hardware / Chipset | Estado | Notas |
| :--- | :--- | :---: | :--- |
| **Panel táctil** | Goodix GT9271 (`GDIX1001`) | ✅ Verificado | Estable vía `i2c-gpio` (`LOON0005`) en SSDT ACPI |
| **Giroscopio / Acel.** | InvenSense `INVN6500` / MPU6050 | ✅ Verificado | Rotación 4 vías + bloqueo de giro 1 toque + wallpapers orientativos |
| **Wi-Fi** | Realtek RTL8723BS SDIO (`wlan0`) | ✅ Verificado | Conexión estable + icono blanco 4 arcos + widget Conky |
| **Bluetooth y A2DP** | Realtek RTL8723BS UART (`/dev/ttyS1`) | ✅ Verificado | `rtk_hciattach` + `linux-firmware` + `blueman-manager` + cambio automático a altavoz Bluetooth A2DP |
| **Cámara frontal** | OmniVision **OV2680** (2 MP, `I2C2 @ 0x36`) | ✅ Verificado | Previsualización en vivo, foto JPEG y vídeo MP4 en `edison-camera-app.py` |
| **Cámara trasera** | OmniVision **OV5648** (5 MP, `I2C3 @ 0x36`) | ✅ Verificado | Driver GPL-2.0 `ov5648_edison.ko` (MIPI 2 carriles, sin espejo, HD en vivo, foto y MP4) |
| **Audio y botones** | SOF Bay Trail + ALC5640 + `gpio-keys` | ✅ Verificado | Buffering SOF estable, prioridad BT A2DP, tono suave de volumen y píldora OSD |
| **PMIC / Batería** | X-Powers AXP288 | ✅ Verificado | `%` solo texto en barra, OSD cargador y avisos de bajo voltaje (< 15% / 3.60 V) |

---

## Arquitectura de Actualizaciones

1. **Sistema base, kernel y seguridad:** directamente desde los repositorios oficiales de **antiX Linux** y **Debian Trixie** (`sudo apt update && sudo apt upgrade`).
2. **Scripts antiX Touch:** directamente desde **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)** mediante el acceso directo **Actualizar Scripts** o:
   ```bash
   sudo edison-update-suite.sh
   ```

---

## Descargar ISO Live y Unir Partes (Releases)

Descarga `part01`, `part02` y `SHA256SUMS.txt` desde **[Releases](https://github.com/christiancabrero/antix-touch/releases)**:

```bash
# Linux / macOS
cat antiX-Touch-26.1-Edison3Mini-x64.iso.part01 antiX-Touch-26.1-Edison3Mini-x64.iso.part02 > antiX-Touch-26.1-Edison3Mini-x64.iso
sha256sum -c SHA256SUMS.txt

# Grabar en USB (UEFI 64-bit)
sudo dd if=antiX-Touch-26.1-Edison3Mini-x64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

---

## Licencias y Aviso Legal

- **Derivado comunitario no oficial** (no afiliado oficialmente con antiX Linux ni Debian).
- Scripts propios y generador ISO: **MIT** ([`LICENSE`](LICENSE)).
- Módulos kernel (`atomisp`, `ov5648_edison.ko`) y `rtk_hciattach`: **GPL-2.0**.
- Firmware oficial redistribuible (`linux-firmware.git`): [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc) y [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt). Ver [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
