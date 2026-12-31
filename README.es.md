<p align="center">
  <img src="assets/antix-touch-logo.png" alt="Logo de antiX Linux Touch" width="210" />
</p>

<p align="center">
  <a href="README.md">English</a> |
  <strong>Español</strong>
</p>

# antiX Touch — Distro Live `.iso` Táctil No Oficial *(Edición bq Edison 3 Mini)*

[![No Oficial](https://img.shields.io/badge/ISO%20Live%20No%20Oficial-Derivado%20Comunitario-dc2626?style=flat-square)](#aviso-importante-de-hardware)
[![Base](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#arquitectura-de-actualizaciones)
[![Específico](https://img.shields.io/badge/Versi%C3%B3n%20Espec%C3%ADfica-Solo%20bq%20Edison%203%20Mini-22c55e?style=flat-square)](#matriz-de-hardware-verificado-bq-edison-3-mini)
[![Repo Complementario](https://img.shields.io/badge/Scripts%20Post--Instalaci%C3%B3n-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Release](https://img.shields.io/badge/ISO%20Live-v26.1.1%20Descargar-0ea5e9?style=flat-square)](https://github.com/christiancabrero/antix-touch/releases)
[![Licencia: MIT](https://img.shields.io/badge/Build%20y%20Scripts-MIT-64748b?style=flat-square)](LICENSE)

> **antiX Touch** es una **distribución Linux en formato `.iso` Live comunitaria y NO oficial**, basada en **antiX Linux 26.1 (Debian 13 Trixie, Linux 6.6.x + IceWM)**, preparada específicamente para la tablet **bq Edison 3 Mini** (Intel Atom Z3735F Bay Trail, UEFI 64-bit, 1 GB RAM, 16 GB eMMC). **No** es una versión oficial ni está afiliada con antiX Linux ni con Debian.

> [!WARNING]
> **Aviso Importante de Hardware (Versión específica para bq Edison 3 Mini):**
> Esta distro `.iso` incluye scripts, tablas ACPI SSDT y módulos de kernel específicos para la **bq Edison 3 Mini** (`Goodix GT9271`, `OV2680`, `OV5648`, `RTL8723BS`). **No se ha comprobado en ningún otro dispositivo**, por lo que los paquetes/módulos de kernel y configuraciones ACPI podrían no funcionar o dar errores en otros hardwares. Se trata por tanto de una **versión específica para este modelo**.

¿Ya tienes antiX o Debian instalado en tu bq Edison 3 Mini? Aplica los scripts directamente desde **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Vista Previa del Escritorio (Horizontal y Vertical)

![Escritorio Horizontal de antiX Touch](docs/screenshots/desktop.png)
*Modo apaisado (`1280×800`) en la bq Edison 3 Mini — tema IceWM `EdisonTouch`, fondo orientativo Neon Diamond, telemetría Conky, bloqueo de rotación, Bluetooth (`ᛒ`/`•ᛒ•`), Wi-Fi de 4 arcos y `%` de batería solo texto.*

![Escritorio Vertical de antiX Touch](docs/screenshots/desktop-portrait.png)
*Modo vertical (`800×1280`) tras el giro automático giroscópico — cambia automáticamente al fondo vertical manteniendo intactos los accesos directos, Conky y los gestos táctiles.*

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

## Hoja de Ruta / TO-DO

- [ ] **Democratizar la ISO a más dispositivos:** Evolucionar esta edición específica hacia una arquitectura modular compatible con más tablets y equipos táctiles (añadiendo soporte para otros paneles táctiles como Goodix, Silead/GSLx680, FocalTech, Elan, Atmel, Wacom o I2C-HID, además de otros sensores y controladores).
- [ ] **Lista y tabla de dispositivos compatibles:** Crear y mantener un directorio público de dispositivos compatibles verificados por la comunidad, cada uno con su tabla de compatibilidad de hardware, perfil de drivers y notas.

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
