# Z2-Re:Connect 0.9.0 Beta 5 – Installer

Z2-Re:Connect lets you use the Native Instruments Traktor Kontrol Z2 without drivers on iPad and iPhone. As a standard
USB device, it should also work on Android, Mac and Linux (untested there). It provides audio **and** USB-MIDI,
for example with djay Pro (4 decks, DVS), plus four pad layers per deck via DECK A/C or B/D.
**0.9.0 Beta 5 is the fifth public test release.** New in this version is headphone support in DVS mode. When a TRAKTOR button is on, the Z2 outputs only djay's headphone signal. Since Beta 4, Mic/AUX stays audible in the master mix and the master meter only turns red near clipping. Beta 3 introduced factory calibration for faders and knobs. Beta 2 added cue colours, level meters A/B and LED updates after reconnecting via USB. A Z2 running Beta 2 or Beta 3 can be updated directly, including the build for factory firmware 51. Feedback from testers is especially welcome.
English: start the program with `--lang en`; all prompts are available in English.

**This private, non-commercial hobby project aims to keep good older equipment in use. Use at your own risk, without any warranty. This is not a Native Instruments product. If you do not know what you need this firmware for, do not install it.**
Before flashing, the installer displays this notice in English. Type `I UNDERSTAND` to continue.

## Contents
| File | Purpose |
|---|---|
| `Z2-ReConnect-Installer.exe` (Windows) / `Z2 ReConnect Installer.app` (macOS) | The installer |
| `THIRD_PARTY_NOTICES.txt` (Windows) | Licences for the XMOS libraries in the bridge firmware |

The djay mapping is a separate download (`Z2-ReConnect-djay-Mapping-v10.zip`).

## Status
| Component | Status |
|---|---|
| Firmware 0.9.0 Beta 5 (based on firmware 42) | Same features as Beta 4. The Beta 5 image (Macronix variant) was written to a device and the headphones were tested in DVS mode with djay on Windows. The build for factory firmware 51 is still untested on hardware (same change, verified in the image). |
| Update Beta 2/3/4 → Beta 5 | All paths (42, variant, 51) tested against a simulated device (`test_beta5_updates.py`). Still untested on hardware with the installer. |
| Windows installer (window and text menu) | Used on the development unit. The procedure was also tested against a simulated device (`test_installer.py`). |
| macOS installer | Standalone app (Apple Silicon + Intel), checked automatically, **untested** on a real Mac. |
| Intermediate step, factory firmware 51 (Windows only) | Tested on several devices since 2.12.2026. |
| Intermediate step, factory firmware 30 (Windows only) | Tested. |

## Requirements
- Z2 with **firmware 42** (last version from Native Instruments) or an older Z2-Re:Connect version, or (Windows
  only) **factory firmware 51 or 30**. See “Intermediate step” below.
- Connect the Z2 to its power supply and directly to the computer via USB (no hub).
- Windows requires the Native Instruments Z2 driver. Close Traktor.
- macOS requires no driver.

## Starting the installer
- **Windows** — Double-click `Z2-ReConnect-Installer.exe`. The intro plays first (click or press a key to skip it), then the wizard opens.
- **macOS** — Unzip the download and double-click `Z2 ReConnect Installer`. No additional installation is needed.
  Apple has not notarised the app. On first launch, right-click → Open or (macOS 15+)
  System Settings → Privacy & Security → “Open Anyway”. The log is at `~/Library/Logs/Z2-ReConnect-Installer.log`.
- **From source** — Run `python z2_installer.py` (on macOS/Linux, run `pip install pyusb libusb-package` first). `--no-intro` skips the intro.
  `--cli` opens the text menu in place of the window. You can also run `check`, `backup`, `install` and `restore` directly.

## The wizard
0. **Language** – Choose English (the default) or German for the entire wizard.
1. **Welcome** – What the program does and what you need to prepare.
2. **Notice** – In English. Tick “I have read and understood this notice …” to continue.
3. **Check device** – Reads the firmware, **always saves a backup automatically** and checks it. Nothing is written to the Z2.
4. **Install** – Backup, confirmation, writing with a progress bar, restart and verification.
5. **Done** – Information about the djay mapping and the location of the backup.

The backup is mandatory and cannot be disabled. Nothing is written without a valid backup.
Under **Advanced …** you can restore a backup (only after accepting the notice) or open the backup folder.
Backups are stored in `Documents/Z2-Firmware-Backup`.

## Text menu (`--cli`)
The menu starts in English by default. Use `--lang de` for German.

1. **Check** – Safe mode. Reads the firmware from the Z2 and reports whether the device is suitable. Nothing is written.
2. **Backup** – Saves the current firmware to `Documents/Z2-Firmware-Backup`.
3. **Install** – Check, notice (confirm with “I UNDERSTAND”), backup, confirmation, writing, restart and verification. Updates older Z2-Re:Connect versions.
4. **Restore a backup** – Restores saved firmware, for example the original firmware 42.

## What the safety check does
1. The device identifies itself as a Traktor Kontrol Z2 (USB 17CC:1130).
2. The firmware is read twice. Both reads must be identical.
3. The structure of the image is checked.
4. The checksum (SHA-256) must **exactly** match a firmware version for which a patch was built
   (NI firmware 42 or an older Z2-Re:Connect version).
5. The new firmware is built locally. Its checksum must exactly match the tested version.

The installer writes only if all checks pass. This ensures that every device gets exactly the same firmware,
byte for byte, as the development unit. If the device's firmware differs (another version, a different hardware
revision or third-party firmware), the program refuses to proceed.

The check only compares firmware. It cannot detect differences in the electronics of Z2 units running identical
firmware 42.

## Intermediate step for Z2 units with factory firmware 51 or 30 (Windows only)
These devices have no firmware 42 in the update slot. The Windows installer includes the bridge firmware
(`z2rc_bridge.z2bridge`, version 2, written for this project). The Mac app rejects these devices and directs you to Windows.

1. **Check** detects factory firmware with an empty (or incomplete) update slot and shows which procedure applies.
   - Version 51 (later “REV 8” board, Macronix MX25L8006E flash chip) has been tested on several devices. No
     updater file is needed. The program includes the `*.z2p51` patch file.
   - Version 30 (Atmel flash chip) has been tested. It requires the NI Device Updater file (tested with 1.2.0 and
     1.7.0) in Downloads. The installer reads firmware 42 from it locally on this computer (`z2_updater_fw.py`).
     If it cannot find the file, the wizard asks you to select it. In the text version, use `--updater PATH`.
   - Other versions are rejected.
2. **Install** displays the notice and warning and asks for confirmation. The installer writes the bridge, restarts
   the device and checks that the bridge responds, its trial boot counter is running and the image reads back correctly.
3. **Version 51** – The installer reads the factory image from flash twice through the bridge and compares its
   checksum with the known version 51. It checks for old images beyond the update slot, builds the new firmware
   with the patch, writes it through the bridge and reads it back before and after the restart. If anything fails
   to match, it stops writing and disables the bridge. The build based on firmware 42 is never written to these
   devices.
4. **Version 30** – The installer writes Z2-Re:Connect through the bridge with the extra Macronix chip entry
   (`z2_macronix.py`) and reads it back before and after the restart. Without the updater file, it hands over to
   NI's updater program (Atmel chip only).

**Recovery while the bridge is running.** If something goes wrong after the bridge has been written, the installer
disables it over USB (it reads the flash, asks the bridge to clear 4 bytes of its own image and reads it again).
Switch the unit off and on to start the factory firmware. You can also switch it off and on four times (the bridge
deletes itself) or hold SHIFT + SETTINGS for 5 seconds while switching it on.

- **If the bridge is already running,** the installer asks for confirmation again before writing the firmware.
- **NI's hidden network mode** is incompatible with Z2-Re:Connect because its code uses the same memory. The
  installer reads the stored setting through the bridge. If the mode is enabled, it stops writing and disables
  the bridge.
- **Bridge version 1** (first test version from 26.11.2026) is only detected, never written. If a device is
  stuck on it, see `rescue/`.
- **Each step is logged** in `Z2-ReConnect-Bridge-Protokoll.txt` in the backup folder. The log contains no serial
  number or firmware.

## If something goes wrong
- The program reads the image back after writing. If the result differs, it automatically restores the backup.
- If writing is interrupted (power or cable), the Z2 starts with its factory firmware and remains accessible via USB.
  The program never writes to the factory area. Switch the Z2 off and on, start the program and select menu item 4.
- Backups are never overwritten. The filename includes the start of the checksum. Damaged files are rejected.

## Legal information
The program contains **no** firmware from Native Instruments. The patch files (`z2reconnect_0.9.0-beta5.z2patch` for NI firmware 42, `…_fw51.z2p51` for
factory firmware 51, `…_from_beta4`, `…_from_beta4_variant`, `…_fw51_from_beta4`, `…_from_beta3`, `…_from_beta3_variant`, `…_fw51_from_beta3`, `…_from_beta2`, `…_from_beta2_variant`, `…_fw51_from_beta2`,
`…_from_beta1` as well as `…_from_3b` and `…_from_dev5` (early test builds) for updates, each under 3 KB) contain only copy instructions and newly added
bytes. The original firmware always comes from your own device.
Backups (`*.z2backup`) contain the original firmware and must **not** be shared.

## For developers
- `make_patch.py` creates a patch file from a source image and a new image. All patch files in the folder must build
  the same target image.
- `python test_installer.py <nifw42_dump> <new_image> [<z2reconnect_3b>]` tests the procedure without a device.
- `python test_bridge_path.py <bridge.bin> <nifw42_dump> <new_image>` tests the intermediate step against a simulated
  device (factory firmware 30 and 51, bridge v2, updater file, emergency recovery, NI updater, FW 42). Factory
  firmware 51 is simulated using a stand-in (`test_fw51_fake.py`) that contains no NI firmware.
- `z2reconnect_0.9.0-beta5_fw51.z2p51` is the patch file for devices with factory firmware 51 (source image read
  from the device). `…_fw51_from_beta2.z2p51`, `…_fw51_from_beta3.z2p51` and `…_fw51_from_beta4.z2p51` update the firmware 51 builds of Beta 2, 3 and 4 (standard DFU path, including on Mac).
- `python test_beta5_updates.py <b2_42> <b2_variant> <b2_51> <b3_42> <b3_variant> <b3_51> <b4_42> <b4_variant> <b4_51> <b5_42> <b5_variant> <b5_51>` checks the update paths
  from Beta 2, 3 and 4. Each build stays in its own family (42, Macronix variant, 51). Build the corresponding module with `Z2_FW=51 firmware/stage2/build_blob.sh`.
- `z2rc_bridge.z2bridge` is the bridge firmware (project code, source outside this repository). `build_windows.ps1`
  verifies its checksum and bundles it with the program.
- `python make_release.py` packages the release (Windows ZIP, Mac ZIP, djay mapping).
- `z2_gui.py` provides the user interface (tkinter). The `Installer` class in `z2_installer.py` still does the work.
- `intro.frames` is the startup animation, with 160 PNG frames (432 × 540, 20 frames/s) in one file.
- `build_windows.ps1`, `build_mac.sh` and `.github/workflows/build.yml` build the programs without the djay mapping.
- `make_mac_app.py` builds the Mac ZIP with a standalone app on Windows (Python components from `mac_vendor/`, verified using SHA-256).

## Release (Beta 5)
`build_windows.ps1` → `dist_win/`, `python make_mac_app.py` → `dist_mac/`, then `python make_release.py` → `release/`.
The Windows and Mac ZIPs each contain the installer and pad layer guide **without** the djay mapping. `Z2-ReConnect-djay-Mapping-v10.zip` contains the mapping, control diagram, layer guide and DVS instructions.
