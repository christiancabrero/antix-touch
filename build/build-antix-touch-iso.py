#!/usr/bin/env python3
"""
Reproducible antiX Touch 26.1 Live ISO builder for bq Edison 3 Mini (x86_64 UEFI + BIOS).
- Official OS & kernel updates remain strictly on official antiX / Debian repositories.
- Injects /antiX/acpi_edison.cpio (Goodix GT9271 + OV2680 front camera) and
  /antiX/xtra.tgz (strict root:root ownership, EdisonTouch theme, orientation wallpapers,
  Camera App, text-only battery %, white 4-arc Wi-Fi tray icon, WirePlumber anti-pop,
  Bluetooth RTL8723BS via rtk_hciattach, and GitHub script updater).
- Uses ONLY officially redistributable linux-firmware.git blobs with full license files.
"""
import glob
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

REPO = os.environ.get("EDISON_REPO", "../bq-edison-3-mini-linux")
SCRATCH = os.environ.get("EDISON_ASSETS", "./assets")
BASE_ISO = sys.argv[1] if len(sys.argv) > 1 else "./antiX-26.1_x64-full.iso"
OUT_ISO = sys.argv[2] if len(sys.argv) > 2 else "./antiX-Touch-26.1-Edison3Mini-x64.iso"

assert os.path.isfile(BASE_ISO), f"Base ISO not found: {BASE_ISO}"

LIVE_SESSION_SH = r"""#!/bin/bash
# antiX Touch X11 session bootstrap
export DISPLAY="${DISPLAY:-:0}"
export XAUTHORITY="${XAUTHORITY:-$HOME/.Xauthority}"

# Ensure EdisonTouch theme is active in IceWM
if [ -d /usr/share/icewm/themes/EdisonTouch ]; then
  mkdir -p "$HOME/.icewm"
  if ! grep -q 'EdisonTouch/default.theme' "$HOME/.icewm/theme" 2>/dev/null; then
    echo 'Theme="EdisonTouch/default.theme"' > "$HOME/.icewm/theme"
    (sleep 1.2 && icewm --restart >/dev/null 2>&1 || killall -HUP icewm >/dev/null 2>&1) &
  fi
fi

# Prevent duplicate tray Wi-Fi icon (tapping our custom white 4-arc Wi-Fi icon opens connman-ui-gtk)
pkill -f "connman-ui-gtk" 2>/dev/null || true

# Apply orientation-aware default wallpaper immediately
WP_LAND="/usr/local/share/wallpapers/antix-touch/antix-touch-landscape.jpg"
if [ -f "$WP_LAND" ]; then
  feh --bg-fill "$WP_LAND" 2>/dev/null || true
fi

# Initial landscape state & touch gesture controller
echo "right" > /tmp/edison_rot 2>/dev/null || true
if ! pgrep -f "/usr/local/bin/touch-gestures.py" >/dev/null 2>&1; then
  sudo nice -n -20 env DISPLAY="$DISPLAY" XAUTHORITY="$XAUTHORITY" /usr/local/bin/touch-gestures.py >/tmp/touch_gestures.log 2>&1 &
fi

# 4-way auto-rotation + orientation wallpaper switcher
if ! pgrep -f "/usr/local/bin/tablet-autorotate.sh" >/dev/null 2>&1; then
  /usr/local/bin/tablet-autorotate.sh >/tmp/autorotate.log 2>&1 &
fi

# Lightweight compositor for transparent OSD pills & rotation overlay
pgrep -x xcompmgr >/dev/null 2>&1 || (xcompmgr -n >/dev/null 2>&1 &)

# Route audio to internal speakers & start Battery %, White 4-Arc Wi-Fi & Volume OSD daemon
(sleep 1 && /usr/local/bin/edison-volume.sh init) &
if ! pgrep -f "/usr/local/bin/edison-power-osd.py" >/dev/null 2>&1; then
  (sleep 2 && /usr/local/bin/edison-power-osd.py >/tmp/power_osd.log 2>&1) &
fi

# Start Conky Battery/Wi-Fi/System widget cleanly
(sleep 3 && pkill -x conky 2>/dev/null; conky >/dev/null 2>&1) &
"""

LIVE_INIT_SH = r"""#!/bin/bash
# antiX Touch boot-time hardware & user profile setup (Live + Installed)
LOG="/var/log/antix-touch-init.log"
exec >>"$LOG" 2>&1
echo "=== antiX Touch init: $(date) ==="

# 1. Refresh module deps & load core touch + AtomISP camera drivers
depmod -a 2>/dev/null || true
for m in i2c-gpio goodix_ts uinput i2c-dev; do
  modprobe "$m" 2>/dev/null || true
done
if [ -f /lib/firmware/shisp_2400b0_v21.bin ]; then
  modprobe atomisp 2>/dev/null || true
  modprobe ov2680 2>/dev/null || true
fi

# 2. Bring up RTL8723BS Bluetooth on /dev/ttyS1 via rtk_hciattach (never toggle GPO1:24/25)
if [ -x /usr/local/bin/rtk_hciattach ] && [ -c /dev/ttyS1 ] && [ -f /lib/firmware/rtl_bt/rtlbt_fw ]; then
  if ! pgrep -x rtk_hciattach >/dev/null 2>&1; then
    nohup /usr/local/bin/rtk_hciattach -n -s 115200 /dev/ttyS1 rtk_h5 >/var/log/rtk_hciattach.log 2>&1 </dev/null &
  fi
  (sleep 4 && (service bluetooth start 2>/dev/null || /etc/init.d/bluetooth start 2>/dev/null || true); sleep 1; hciconfig hci0 up 2>/dev/null || true; bluetoothctl power on 2>/dev/null || true) &
fi

# 3. Configure user profile helper (applies to /home/demo AND /etc/skel)
setup_profile() {
  local UHOME="$1"
  local UOWNER="$2"
  [ -d "$UHOME" ] || return 0

  mkdir -p "$UHOME/.icewm" \
           "$UHOME/.config/edison-touch" \
           "$UHOME/.config/zzzfm" \
           "$UHOME/.desktop-session" \
           "$UHOME/.local/share/onboard/themes" \
           "$UHOME/Desktop" \
           "$UHOME/Pictures"

  # Activate EdisonTouch IceWM theme
  echo 'Theme="EdisonTouch/default.theme"' > "$UHOME/.icewm/theme"

  # Apply prefoverride cleanly (bottom-right spacing, clock font, no net clutter)
  cp -f /usr/local/share/antix-touch/prefoverride "$UHOME/.icewm/prefoverride"

  # Touch-friendly IceWM toolbar
  cat << 'TBEOF' > "$UHOME/.icewm/toolbar"
prog "Files" system-file-manager desktop-defaults-run -fm
prog "Web" web-browser desktop-defaults-run -b
prog "Camera" camera-photo /usr/local/bin/edison-camera-app.py
prog "Keyboard" input-keyboard /usr/local/bin/onboard-control.sh
prog "Rotate" view-refresh /usr/local/bin/tablet-rotate-next.sh
prog "Touch Settings" preferences-system /usr/local/bin/edison-touch-settings.sh
prog "Terminal" utilities-terminal desktop-defaults-run -t
TBEOF

  # Conky & Onboard EdisonTouch theme
  cp -f /usr/local/share/antix-touch/conkyrc "$UHOME/.conkyrc"
  cp -f /usr/local/share/antix-touch/EdisonTouch.theme "$UHOME/.local/share/onboard/themes/"
  cp -f /usr/local/share/antix-touch/EdisonTouch.colors "$UHOME/.local/share/onboard/themes/"

  # Orientation-aware default wallpaper
  local WP="/usr/local/share/wallpapers/antix-touch/antix-touch-landscape.jpg"
  cat << WPEOF > "$UHOME/.desktop-session/wallpaper.conf"
STYLE=fill
COLOR=#0f172a
IMAGE=${WP}
WPEOF
  touch "$UHOME/.config/zzzfm/session"
  for kv in "show_wallpaper=1" "wallpaper_mode=4" "wallpaper=${WP}"; do
    local k="${kv%%=*}"
    if grep -q "^${k}=" "$UHOME/.config/zzzfm/session"; then
      sed -i "s|^${k}=.*|${kv}|" "$UHOME/.config/zzzfm/session"
    else
      echo "${kv}" >> "$UHOME/.config/zzzfm/session"
    fi
  done

  # Disable duplicate connman-ui-gtk tray icon in startup (tapping our white 4-arc Wi-Fi icon opens it)
  if [ -f "$UHOME/.desktop-session/startup" ]; then
    sed -i 's/^\([^#].*connman-ui-gtk\)/# \1/' "$UHOME/.desktop-session/startup" 2>/dev/null || true
  fi
  touch "$UHOME/.desktop-session/startup"
  chmod +x "$UHOME/.desktop-session/startup"
  if ! grep -q "edison-live-session.sh" "$UHOME/.desktop-session/startup"; then
    echo "" >> "$UHOME/.desktop-session/startup"
    echo "# antiX Touch session bootstrap" >> "$UHOME/.desktop-session/startup"
    echo "/usr/local/bin/edison-live-session.sh &" >> "$UHOME/.desktop-session/startup"
  fi

  # Desktop touch shortcuts
  cat << 'D1' > "$UHOME/Desktop/antix-touch-camera.desktop"
[Desktop Entry]
Type=Application
Name=Camera
Name[es]=Cámara
Name[fr]=Caméra
Name[zh_CN]=相机
Name[ja]=カメラ
Exec=/usr/local/bin/edison-camera-app.py
Icon=camera-photo
Terminal=false
Categories=AudioVideo;Photography;
D1

  cat << 'D2' > "$UHOME/Desktop/antix-touch-settings.desktop"
[Desktop Entry]
Type=Application
Name=Touch Settings
Name[es]=Ajustes Táctiles
Name[fr]=Paramètres Tactiles
Name[zh_CN]=触摸设置
Name[ja]=タッチ設定
Exec=/usr/local/bin/edison-touch-settings.sh
Icon=preferences-system
Terminal=false
Categories=Settings;
D2

  cat << 'D3' > "$UHOME/Desktop/antix-touch-updater.desktop"
[Desktop Entry]
Type=Application
Name=Update Touch Scripts
Name[es]=Actualizar Scripts
Name[fr]=Mettre à jour Scripts
Name[zh_CN]=更新脚本
Name[ja]=スクリプト更新
Exec=/usr/local/bin/edison-update-suite.sh --gui
Icon=system-software-update
Terminal=false
Categories=System;
D3
  chmod +x "$UHOME/Desktop/antix-touch-"*.desktop

  if [ -n "$UOWNER" ] && id "$UOWNER" >/dev/null 2>&1; then
    usermod -aG input,video,audio,bluetooth "$UOWNER" 2>/dev/null || true
    chown -R "$UOWNER:$UOWNER" \
      "$UHOME/.icewm" "$UHOME/.config/edison-touch" "$UHOME/.config/zzzfm" \
      "$UHOME/.desktop-session" "$UHOME/.local/share/onboard" \
      "$UHOME/.conkyrc" "$UHOME/Desktop" "$UHOME/Pictures" 2>/dev/null || true
  fi
}

setup_profile "/etc/skel" ""
setup_profile "/home/demo" "demo"

echo "=== antiX Touch init done ==="
exit 0
"""

tmp = tempfile.mkdtemp(prefix="antix_touch_build_")
try:
    print("[1/5] Compiling ACPI SSDTs (Goodix GT9271 + OV2680 Front Camera)...")
    acpi_stage = os.path.join(tmp, "acpi_stage")
    acpi_fw = os.path.join(acpi_stage, "kernel", "firmware", "acpi")
    os.makedirs(acpi_fw, exist_ok=True)
    subprocess.check_call(["iasl", "-p", os.path.join(acpi_fw, "ssdt_goodix"),
                           os.path.join(REPO, "acpi", "ssdt_goodix_i2cgpio.dsl")])
    subprocess.check_call(["iasl", "-p", os.path.join(acpi_fw, "ssdt_edison_cam"),
                           os.path.join(REPO, "acpi", "ssdt_edison_cam.dsl")])
    acpi_cpio = os.path.join(tmp, "acpi_edison.cpio")
    with open(acpi_cpio, "wb") as out_f:
        p1 = subprocess.Popen(["find", "kernel"], cwd=acpi_stage, stdout=subprocess.PIPE)
        p2 = subprocess.Popen(["cpio", "-H", "newc", "-o", "--quiet"], cwd=acpi_stage, stdin=p1.stdout, stdout=out_f)
        p1.stdout.close()
        assert p2.wait() == 0, "cpio failed"

    print("[2/5] Populating xtra.tgz rootfs overlay...")
    root = os.path.join(tmp, "xtra_root")

    def mk(*parts):
        p = os.path.join(root, *parts)
        os.makedirs(p, exist_ok=True)
        return p

    # AtomISP 6.6.139 kernel modules (GPL-2.0 Linux staging)
    mod_dir = mk("lib", "modules", "6.6.139-antix.1-amd64-smp", "extra", "atomisp")
    with tarfile.open(os.path.join(SCRATCH, "atomisp_kos.tar.gz"), "r:gz") as tf:
        for m in tf.getmembers():
            if m.isfile() and m.name.endswith(".ko"):
                dst = os.path.join(mod_dir, os.path.basename(m.name))
                with tf.extractfile(m) as src_f, open(dst, "wb") as dst_f:
                    shutil.copyfileobj(src_f, dst_f)
                os.chmod(dst, 0o644)

    # Official redistributable firmware from linux-firmware.git
    fw_dir = mk("lib", "firmware")
    shutil.copy2(os.path.join(SCRATCH, "rom_cam", "shisp_2400b0_v21_mainline.bin"),
                 os.path.join(fw_dir, "shisp_2400b0_v21.bin"))
    os.chmod(os.path.join(fw_dir, "shisp_2400b0_v21.bin"), 0o644)

    bt_fw_dir = mk("lib", "firmware", "rtl_bt")
    shutil.copy2(os.path.join(SCRATCH, "official_fw", "rtl8723bs_fw.bin"),
                 os.path.join(bt_fw_dir, "rtl8723bs_fw.bin"))
    shutil.copy2(os.path.join(SCRATCH, "official_fw", "rtl8723bs_config.bin"),
                 os.path.join(bt_fw_dir, "rtl8723bs_config.bin"))
    os.chmod(os.path.join(bt_fw_dir, "rtl8723bs_fw.bin"), 0o644)
    os.chmod(os.path.join(bt_fw_dir, "rtl8723bs_config.bin"), 0o644)
    for link_name, target in (
        ("rtlbt_fw", "rtl8723bs_fw.bin"),
        ("rtlbt_config", "rtl8723bs_config.bin"),
        ("rtl8723b_fw", "rtl8723bs_fw.bin"),
        ("rtl8723b_config", "rtl8723bs_config.bin"),
    ):
        os.symlink(target, os.path.join(bt_fw_dir, link_name))

    # Full license bundle inside live image
    lic_dir = mk("usr", "local", "share", "doc", "antix-touch", "LICENSES")
    shutil.copy2(os.path.join(REPO, "LICENSE"), os.path.join(lic_dir, "LICENSE-MIT.txt"))
    shutil.copy2(os.path.join(SCRATCH, "official_fw", "LICENSE.ivsc"), os.path.join(lic_dir, "LICENSE.ivsc"))
    shutil.copy2(os.path.join(SCRATCH, "official_fw", "LICENCE.rtlwifi_firmware.txt"), os.path.join(lic_dir, "LICENCE.rtlwifi_firmware.txt"))

    bin_dir = mk("usr", "local", "bin")
    for f in glob.glob(os.path.join(REPO, "scripts", "*")):
        if os.path.isfile(f):
            dst = os.path.join(bin_dir, os.path.basename(f))
            shutil.copy2(f, dst)
            os.chmod(dst, 0o755)

    rtk_dst = os.path.join(bin_dir, "rtk_hciattach")
    shutil.copy2(os.path.join(SCRATCH, "rtk_hciattach"), rtk_dst)
    os.chmod(rtk_dst, 0o755)

    i18n_dir = mk("usr", "local", "lib", "edison-i18n")
    for f in ("edison_i18n.py", "edison-i18n.sh"):
        dst = os.path.join(i18n_dir, f)
        shutil.copy2(os.path.join(REPO, "i18n", f), dst)
        os.chmod(dst, 0o644)

    wav_path = os.path.join(mk("usr", "local", "share", "sounds"), "edison-vol-pop.wav")
    subprocess.check_call(["python3", os.path.join(REPO, "scripts", "edison-gen-vol-sound.py"), wav_path])
    os.chmod(wav_path, 0o644)

    theme_dir = mk("usr", "share", "icewm", "themes", "EdisonTouch")
    subprocess.check_call(["python3", os.path.join(REPO, "config", "icewm", "build-edison-touch-theme.py"), theme_dir])

    wp_dir = mk("usr", "local", "share", "wallpapers", "antix-touch")
    for wp_src in sorted(glob.glob(os.path.join(REPO, "config", "wallpapers", "*.jpg"))):
        dst = os.path.join(wp_dir, os.path.basename(wp_src))
        shutil.copy2(wp_src, dst)
        os.chmod(dst, 0o644)

    tpl_dir = mk("usr", "local", "share", "antix-touch")
    shutil.copy2(os.path.join(REPO, "config", "conky", "conkyrc"), os.path.join(tpl_dir, "conkyrc"))
    shutil.copy2(os.path.join(REPO, "config", "icewm", "prefoverride"), os.path.join(tpl_dir, "prefoverride"))
    shutil.copy2(os.path.join(REPO, "config", "onboard", "EdisonTouch.theme"), os.path.join(tpl_dir, "EdisonTouch.theme"))
    shutil.copy2(os.path.join(REPO, "config", "onboard", "EdisonTouch.colors"), os.path.join(tpl_dir, "EdisonTouch.colors"))

    shutil.copy2(os.path.join(REPO, "config", "xorg", "10-edison-display.conf"),
                 os.path.join(mk("etc", "X11", "xorg.conf.d"), "10-edison-display.conf"))
    shutil.copy2(os.path.join(REPO, "config", "udev", "99-baytrail-i2c-nopm.rules"),
                 os.path.join(mk("etc", "udev", "rules.d"), "99-baytrail-i2c-nopm.rules"))
    shutil.copy2(os.path.join(REPO, "config", "modprobe", "blacklist-ftsc-i2c-hid.conf"),
                 os.path.join(mk("etc", "modprobe.d"), "blacklist-ftsc-i2c-hid.conf"))
    shutil.copy2(os.path.join(REPO, "config", "wireplumber", "51-edison-no-suspend.conf"),
                 os.path.join(mk("etc", "wireplumber", "wireplumber.conf.d"), "51-edison-no-suspend.conf"))

    with open(os.path.join(mk("etc", "modules-load.d"), "edison-touch.conf"), "w") as f:
        f.write("i2c-gpio\ngoodix_ts\nuinput\ni2c-dev\n")

    ed_cfg = mk("etc", "edison-touch")
    with open(os.path.join(ed_cfg, "lang"), "w") as f:
        f.write("en\n")
    with open(os.path.join(ed_cfg, "touch.conf"), "w") as f:
        f.write("scroll_mode=natural\n")

    sudo_file = os.path.join(mk("etc", "sudoers.d"), "90-edison-touch")
    with open(sudo_file, "w") as f:
        f.write(
            "demo ALL=(root) NOPASSWD: /usr/local/bin/touch-gestures.py, /usr/bin/monitor-sensor, /usr/bin/stdbuf, /usr/bin/nice, /usr/local/bin/edison-update-suite.sh\n"
            "%sudo ALL=(root) NOPASSWD: /usr/local/bin/touch-gestures.py, /usr/bin/monitor-sensor, /usr/bin/stdbuf, /usr/bin/nice, /usr/local/bin/edison-update-suite.sh\n"
        )
    os.chmod(sudo_file, 0o440)

    live_sess = os.path.join(bin_dir, "edison-live-session.sh")
    with open(live_sess, "w") as f:
        f.write(LIVE_SESSION_SH)
    os.chmod(live_sess, 0o755)

    live_init = os.path.join(bin_dir, "edison-live-init.sh")
    with open(live_init, "w") as f:
        f.write(LIVE_INIT_SH)
    os.chmod(live_init, 0o755)

    # Validate shell syntax of generated live scripts!
    subprocess.check_call(["bash", "-n", live_sess])
    subprocess.check_call(["bash", "-n", live_init])

    initd = os.path.join(mk("etc", "init.d"), "edison-live-init")
    with open(initd, "w") as f:
        f.write("""#!/bin/sh
### BEGIN INIT INFO
# Provides:          edison-live-init
# Required-Start:    $local_fs
# Required-Stop:
# Default-Start:     2 3 4 5
# Default-Stop:
# Short-Description: antiX Touch hardware and desktop setup
### END INIT INFO
case "$1" in
  start|"")
    /usr/local/bin/edison-live-init.sh
    ;;
esac
exit 0
""")
    os.chmod(initd, 0o755)
    for rl in ("rc2.d", "rc3.d", "rc4.d", "rc5.d"):
        os.symlink("../init.d/edison-live-init", os.path.join(mk("etc", rl), "S99edison-live-init"))

    rclocal = os.path.join(mk("etc"), "rc.local")
    with open(rclocal, "w") as f:
        f.write("#!/bin/sh\n/usr/local/bin/edison-live-init.sh\nexit 0\n")
    os.chmod(rclocal, 0o755)

    print("[3/5] Packing /antiX/xtra.tgz (strict root:root ownership)...")
    xtra_tgz = os.path.join(tmp, "xtra.tgz")

    def reset_owner(tarinfo):
        tarinfo.uid = 0
        tarinfo.gid = 0
        tarinfo.uname = "root"
        tarinfo.gname = "root"
        return tarinfo

    with tarfile.open(xtra_tgz, "w:gz", compresslevel=6) as tf:
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(d for d in dirnames if not d.startswith("._") and d != ".DS_Store")
            for name in sorted(filenames):
                if name.startswith("._") or name == ".DS_Store":
                    continue
                full = os.path.join(dirpath, name)
                rel = os.path.relpath(full, root)
                tf.add(full, arcname=rel, recursive=False, filter=reset_owner)
            for name in dirnames:
                full = os.path.join(dirpath, name)
                if os.path.islink(full):
                    rel = os.path.relpath(full, root)
                    tf.add(full, arcname=rel, recursive=False, filter=reset_owner)

    with tarfile.open(xtra_tgz, "r:gz") as tf:
        bad = [m.name for m in tf.getmembers() if m.uid != 0 or m.gid != 0]
        assert not bad, f"Non-root entries found: {bad[:5]}"
        sudo_m = tf.getmember("etc/sudoers.d/90-edison-touch")
        assert (sudo_m.mode & 0o777) == 0o440, f"Wrong sudoers mode: {oct(sudo_m.mode)}"

    print("[4/5] Patching GRUB & ISOLINUX boot configs...")
    orig_grub = os.path.join(tmp, "grub.cfg")
    orig_iso_cfg = os.path.join(tmp, "isolinux.cfg")
    subprocess.check_call(["xorriso", "-osirrox", "on", "-indev", BASE_ISO,
                           "-extract", "/boot/grub/grub.cfg", orig_grub],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    grub_txt = open(orig_grub, "r", encoding="utf-8", errors="replace").read()
    old_block = '''menuentry " antiX-26.1 x64-full (28 September 2026)" "$kernel" "$initrd" "$kopts" --id=linux {

kernel="$2"
initrd="$3"

shift 3

linux /antiX/${kernel} quiet $@
initrd /antiX/${initrd}.gz
}'''
    new_block = '''menuentry " antiX Touch 26.1 Live (bq Edison 3 Mini — Touch + BT + Camera)" "$kernel" "$initrd" "$kopts" --id=linux {

kernel="$2"
initrd="$3"

shift 3

linux /antiX/${kernel} quiet intel_idle.max_cstate=1 processor.max_cstate=1 doxtra $@
initrd /antiX/acpi_edison.cpio /antiX/${initrd}.gz
}

menuentry " antiX Touch 26.1 Live (Safe Mode — No ACPI Override)" "$kernel" "$initrd" "$kopts" --id=safe {

kernel="$2"
initrd="$3"

shift 3

linux /antiX/${kernel} quiet intel_idle.max_cstate=1 processor.max_cstate=1 doxtra $@
initrd /antiX/${initrd}.gz
}'''
    assert old_block in grub_txt, "Could not match default menuentry in grub.cfg!"
    grub_txt = grub_txt.replace(old_block, new_block, 1)
    open(orig_grub, "w", encoding="utf-8").write(grub_txt)

    has_iso_cfg = False
    try:
        subprocess.check_call(["xorriso", "-osirrox", "on", "-indev", BASE_ISO,
                               "-extract", "/boot/isolinux/isolinux.cfg", orig_iso_cfg],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        icfg = open(orig_iso_cfg, "r", encoding="utf-8", errors="replace").read()
        icfg = icfg.replace("initrd=/antiX/initrd.gz",
                            "initrd=/antiX/acpi_edison.cpio,/antiX/initrd.gz intel_idle.max_cstate=1 processor.max_cstate=1 doxtra")
        open(orig_iso_cfg, "w", encoding="utf-8").write(icfg)
        has_iso_cfg = True
    except Exception:
        pass

    print("[5/5] Repacking hybrid UEFI+BIOS ISO with xorriso...")
    if os.path.exists(OUT_ISO):
        os.remove(OUT_ISO)
    cmd = [
        "xorriso",
        "-indev", BASE_ISO,
        "-outdev", OUT_ISO,
        "-boot_image", "any", "replay",
        "-volid", "ANTIX_TOUCH_26_1",
        "-map", acpi_cpio, "/antiX/acpi_edison.cpio",
        "-map", xtra_tgz, "/antiX/xtra.tgz",
        "-map", orig_grub, "/boot/grub/grub.cfg",
    ]
    if has_iso_cfg:
        cmd += ["-map", orig_iso_cfg, "/boot/isolinux/isolinux.cfg"]
    subprocess.check_call(cmd)
    sz_mb = os.path.getsize(OUT_ISO) / (1024 * 1024)
    print(f"SUCCESS! Built {OUT_ISO} ({sz_mb:.1f} MiB)")
finally:
    shutil.rmtree(tmp, ignore_errors=True)
