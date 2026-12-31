<p align="center">
  <a href="README.md">English</a> |
  <strong>Español</strong>
</p>

# antiX Touch

[![Base](https://img.shields.io/badge/Base-antiX%2026.1%20(Debian%2013%20Trixie)-0284c7?style=flat-square)](#arquitectura-de-actualizaciones)
[![Dispositivo](https://img.shields.io/badge/Verificado-bq%20Edison%203%20Mini%20(x86__64)-22c55e?style=flat-square)](#matriz-de-hardware-verificado)
[![Repo Hermano](https://img.shields.io/badge/Scripts%20Post--Instalaci%C3%B3n-bq--edison--3--mini--linux-8b5cf6?style=flat-square)](https://github.com/christiancabrero/bq-edison-3-mini-linux)
[![Licencia: MIT](https://img.shields.io/badge/Scripts%20y%20Build-MIT-64748b?style=flat-square)](LICENSE)
[![PRs Bienvenidos](https://img.shields.io/badge/Colaboraciones-PRs%20con%20revisi%C3%B3n-f59e0b?style=flat-square)](CONTRIBUTING.md)

> **antiX Touch** es una variante Live comunitaria orientada a tablets táctiles basada en **antiX Linux 26.1 (Debian 13 Trixie, kernel Linux 6.6.x)**, verificada en la **bq Edison 3 Mini** (Intel Atom Z3735F Bay Trail, UEFI 64 bits).
>
> ¿Prefieres aplicar los scripts y drivers sobre un antiX o Debian ya instalado? Visita el repositorio hermano de post-instalación: **[christiancabrero/bq-edison-3-mini-linux](https://github.com/christiancabrero/bq-edison-3-mini-linux)**.

---

## Qué incluye listo para usar en Live e instalación

- **Tema táctil `EdisonTouch` para IceWM:** barra inferior oscura de 46 px, barras de título táctiles de 40 px con botones circulares, submenús de 1 toque e iconos del área inferior derecha bien espaciados.
- **Indicadores limpios en barra de tareas:**
  - **Porcentaje de batería solo texto** (`XX%`, sin icono de batería) al mismo tamaño de fuente que el reloj.
  - **Icono Wi-Fi blanco con 4 segmentos en arco triangular** indicando intensidad real de señal, atenuado automáticamente si está desconectado, sin señal o sin ping.
- **Wallpapers adaptativos por orientación:** versiones nativas `1280×800` (apaisado) y `800×1280` (vertical) de `antiX LINUX TOUCH` que alternan automáticamente al girar la tablet detrás de una animación de giro fluida.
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

## Colaboraciones y Pull Requests

¡Las colaboraciones de la comunidad son bienvenidas (nuevas tablets Bay Trail/Cherry Trail, cámara trasera, traducciones, mejoras táctiles)!
Todas las contribuciones se integran mediante **Pull Requests con aprobación previa de `@christiancabrero`** en la rama `main`. Consulta [`CONTRIBUTING.md`](CONTRIBUTING.md) y [`.github/CODEOWNERS`](.github/CODEOWNERS).

---

## Cumplimiento de licencias y aviso legal

- **Variante comunitaria no oficial:** **antiX Touch** es un proyecto independiente y no está afiliado ni avalado oficialmente por antiX Linux ni por Debian.
- **Scripts propios, build y documentación:** Licencia **MIT** ([`LICENSE`](LICENSE)).
- **Módulos GPL-2.0:** `drivers/staging/media/atomisp` del kernel Linux `6.6.139` (`GPL-2.0`) y `rtk_hciattach` (`GPL-2.0-or-later`, basado en BlueZ / `lwfinger/rtl8723bs_bt`).
- **Firmware oficial redistribuible (`linux-firmware.git`):**
  - `shisp_2400b0_v21.bin` — [`LICENSES/LICENSE.ivsc`](LICENSES/LICENSE.ivsc)
  - `rtl8723bs_fw.bin` y `rtl8723bs_config.bin` — [`LICENSES/LICENCE.rtlwifi_firmware.txt`](LICENSES/LICENCE.rtlwifi_firmware.txt)
- Consulta [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) para el detalle completo de atribuciones y fuentes.
