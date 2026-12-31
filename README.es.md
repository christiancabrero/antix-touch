<p align="center">
  <a href="README.md">English</a> |
  <strong>Español</strong>
</p>

# antiX Touch — ISO Live Linux Táctil para Tablets Intel Bay Trail

[![Base](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#arquitectura-de-actualizaciones)
[![Dispositivo](https://img.shields.io/badge/Verificado-bq%20Edison%203%20Mini%20(x86__64)-22c55e?style=flat-square)](#matriz-de-hardware-verificado)
[![Repo Hermano](https://img.shields.io/badge/Scripts%20Post--Instalaci%C3%B3n-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Release](https://img.shields.io/badge/ISO%20Live-Descargar%20v26.1-0ea5e9?style=flat-square)](https://github.com/christiancabrero/antix-touch/releases)
[![Licencia: MIT](https://img.shields.io/badge/Scripts%20y%20Build-MIT-64748b?style=flat-square)](LICENSE)
[![PRs Bienvenidos](https://img.shields.io/badge/Colaboraciones-PRs%20con%20revisi%C3%B3n-f59e0b?style=flat-square)](CONTRIBUTING.md)

> **antiX Touch** es una variante Live comunitaria orientada a tablets táctiles basada en **antiX Linux 26.1 (Debian 13 Trixie, kernel Linux 6.6.x + IceWM)**, diseñada para revivir tablets Intel Atom Bay Trail x86_64 ligeras (1 GB RAM / 16 GB eMMC) — comenzando por la **bq Edison 3 Mini** — con panel táctil estable, giroscopio 4 ejes, Bluetooth, cámara frontal OV2680, teclado táctil y actualizaciones oficiales del sistema.
>
> ¿Prefieres aplicar los scripts y drivers sobre un antiX o Debian ya instalado? Visita el repositorio hermano: **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Capturas del escritorio y experiencia táctil

![Escritorio principal apaisado de antiX Touch con accesos táctiles y widget Conky](docs/screenshots/01-desktop-landscape.png)
*Figura 1 — Escritorio principal 1280×800 en antiX + IceWM con tema táctil `EdisonTouch`, accesos rápidos y widget Conky de Batería/Wi-Fi/Sistema.*

![Escritorio vertical tras giro automático de 4 ejes](docs/screenshots/02-desktop-portrait.png)
*Figura 2 — Modo vertical 800×1280 tras autorrotación por giroscopio con cambio automático de wallpaper y gestos táctiles intactos.*

![Pantalla animada de transición durante el giro](docs/screenshots/03-rotate-overlay.png)
*Figura 3 — Animación de giro a pantalla completa ocultando limpiamente la actualización de `xrandr`.*

![Teclado táctil flotante oscuro EdisonTouch](docs/screenshots/05-floating-keyboard.png)
*Figura 4 — Teclado táctil `EdisonTouch` (fijado abajo, transparente a ancho completo, flotante centrado y en las 4 esquinas).*

![Pill animada de cargador conectado](docs/screenshots/06-power-osd-pill.png)
*Figura 5 — Notificación OSD animada GTK3/Cairo al conectar/desconectar el cargador con porcentaje y voltaje del PMIC AXP288.*

![Pill animada de botones físicos de volumen](docs/screenshots/07-volume-osd-pill.png)
*Figura 6 — Control de volumen mediante botones físicos (`gpio-keys`) con regla anti-petardazo WirePlumber y sonido suave de baja frecuencia.*

---

## Pack oficial de 4 wallpapers orientativos incluidos

Incluye 2 pares completos (`2000×1250` apaisado y `1250×2000` vertical) en `/usr/local/share/wallpapers/antix-touch/` que alternan automáticamente al rotar la tablet:

![Wallpaper antiX Touch Neon Diamond Apaisado](wallpapers/antix-touch-landscape.jpg)
*Pack por defecto — Neon Diamond (`antix-touch-landscape.jpg` / `antix-touch-portrait.jpg`).*

![Wallpaper antiX Touch Minimal Geometric Apaisado](wallpapers/antix-touch-minimal-landscape.jpg)
*Pack alternativo — Minimal Geometric (`antix-touch-minimal-landscape.jpg` / `antix-touch-minimal-portrait.jpg`).*

---

## Qué incluye listo para usar en Live e instalación

- **Tema táctil `EdisonTouch` para IceWM:** barra inferior oscura de 46 px, barras de título táctiles de 40 px con botones circulares, submenús de 1 toque e iconos del área inferior derecha bien espaciados.
- **Indicadores limpios en barra de tareas:**
  - **Porcentaje de batería solo texto** (`XX%`, sin icono de batería) al mismo tamaño de fuente que el reloj.
  - **Icono Wi-Fi blanco con 4 segmentos en arco triangular** indicando intensidad real de señal, atenuado automáticamente si está desconectado, sin señal o sin ping.
- **App de Cámara táctil (`edison-camera-app.py`):** vista previa en vivo, captura instantánea de fotos (`~/Pictures/`), grabación de vídeo MP4 con contador `REC`, botón para alternar cámaras y acceso directo a la galería con miniatura de la última foto.
- **Audio sin petardazos:** regla anti-suspensión de WirePlumber que elimina el petardazo eléctrico inicial del DAC ALC5640 + sonido de pulsación de volumen suave y de baja frecuencia.
- **Bluetooth (`RTL8723BS`) + Wi-Fi simultáneos:** mediante `rtk_hciattach` (`-O0`, 3 Mbps H5) y firmware oficial redistribuible de `linux-firmware` sin cortes de Wi-Fi.
- **5 idiomas (`i18n`):** Inglés por defecto (`en`), Español (`es`), Francés (`fr`), Chino (`zh`) y Japonés (`ja`).

---

## Arquitectura de actualizaciones

antiX Touch **mantiene intactos los repositorios oficiales de la distribución**:

1. **Sistema operativo, kernel y seguridad:** se actualizan directamente desde los repositorios oficiales de **antiX Linux** y **Debian Trixie** (`sudo apt update && sudo apt upgrade`).
2. **Scripts táctiles, tema y traducciones:** se actualizan directamente desde **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)** desde el acceso directo **Actualizar Scripts** o por terminal:
   ```bash
   sudo edison-update-suite.sh
   ```

---

## Descarga y reconstrucción de la ISO Live (Releases)

Descarga `part01`, `part02` y `SHA256SUMS.txt` en **[Releases](https://github.com/christiancabrero/antix-touch/releases)** (dividida en 2 partes para respetar el límite de 2 GiB por archivo de GitHub Releases):

```bash
# Linux / macOS
cat antiX-Touch-26.1-Edison3Mini-x64.iso.part01 antiX-Touch-26.1-Edison3Mini-x64.iso.part02 > antiX-Touch-26.1-Edison3Mini-x64.iso
sha256sum -c SHA256SUMS.txt

# Grabar en USB (UEFI 64 bits)
sudo dd if=antiX-Touch-26.1-Edison3Mini-x64.iso of=/dev/sdX bs=4M status=progress conv=fsync
```

---

## Matriz de hardware verificado (bq Edison 3 Mini)

| Componente | Hardware / Chipset | Estado | Notas |
| :--- | :--- | :---: | :--- |
| **Panel táctil** | Goodix GT9271 (`GDIX1001`) | ✅ Verificado | Estable vía `i2c-gpio` (`LOON0005`) ACPI SSDT |
| **Giroscopio / Acel.** | InvenSense `INVN6500` / MPU6050 | ✅ Verificado | Giro 4 ejes + animación de transición + wallpapers orientativos |
| **Wi-Fi** | Realtek RTL8723BS SDIO (`wlan0`) | ✅ Verificado | Conexión estable + icono blanco 4 arcos + Conky |
| **Bluetooth** | Realtek RTL8723BS UART (`/dev/ttyS1`) | ✅ Verificado | `rtk_hciattach` (`-O0`, 3 Mbps H5) + firmware oficial `linux-firmware` |
| **Cámara frontal** | OmniVision **OV2680** (2 MP, AtomISP2400) | ✅ Verificado | Vista previa, fotos y vídeo MP4 en `edison-camera-app.py` |
| **Cámara trasera** | Sensor trasero MIPI CSI-2 | ⚠️ En progreso | Sin respuesta en I2C2 por ahora; webcams USB OTG (`uvcvideo`) plug-and-play |
| **Audio y botones** | SOF Bay Trail + ALC5640 + `gpio-keys` | ✅ Verificado | Altavoces internos por defecto, sin petardazo DAC, sonido suave y pill OSD |
| **PMIC / Batería** | X-Powers AXP288 | ✅ Verificado | `%` solo texto en barra, pills de carga y alertas por bajo voltaje (< 15% / 3,60 V) |

---

## Colaboraciones y cumplimiento de licencias

- **PRs bienvenidos:** todas las contribuciones pasan por Pull Request con revisión y aprobación obligatoria de `@christiancabrero` en `main` ([`CONTRIBUTING.md`](CONTRIBUTING.md), [`.github/CODEOWNERS`](.github/CODEOWNERS)).
- **Licencias:** Scripts y build bajo **MIT** ([`LICENSE`](LICENSE)); módulos Linux `atomisp` y `rtk_hciattach` bajo **`GPL-2.0`**; firmware oficial redistribuible de `linux-firmware.git` bajo [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc) y [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt). Ver [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
