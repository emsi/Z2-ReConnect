"""Package release 0.9.0 Beta 5 in release/ (run build_windows.ps1 and make_mac_app.py first).

  Z2-ReConnect-0.9.0-beta5-Windows.zip   Installer EXE (with bridge), quick start and pad layer guides (DE/EN), brief instructions, licences
  Z2-ReConnect-0.9.0-beta5-Mac.zip       Copy from dist_mac/ (app, pad layer guide, brief instructions)
  Z2-ReConnect-djay-Mapping-v10.zip       djay mapping, control diagram (DE/EN), quick start and pad layer guides (DE/EN), brief instructions
"""
import os, shutil, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
G = "../grafik/"
DATE = (2026, 12, 3, 0, 0, 0)
OUT = "release"

WIN_README = """Z² Re:Connect 0.9.0 Beta 5 – Windows
====================================

ENGLISH
New in Beta 5: headphones in DVS mode. While a TRAKTOR button is on, the Z2 only outputs djay's headphone signal
and no longer adds the master itself (until now the master was in the headphones twice and very loud at 12 o'clock).
CUE MIX then controls djay's headphone mix (djay mapping version 10).
A Z2 running Beta 2, 3 or 4 is simply updated (same steps).

1. Connect the Z2 (with power supply) via USB and switch it on. The NI driver for the Z2 must be installed.
   Keep NI's Device Updater and Traktor closed.
2. Start "Z2-ReConnect-Installer.exe" and follow the steps. Before anything is written, a backup of the current
   firmware is saved automatically in Documents\\Z2-Firmware-Backup.
   The installer detects which firmware the Z2 has:
   - Firmware 42: direct path.
   - Factory firmware 51 (later board "REV 8"): intermediate step through a small bridge firmware. The installer
     reads the factory firmware from your unit and builds Z² Re:Connect from it. NI's updater is not needed.
     NEVER use NI's updater program on these units.
   - Factory firmware 30: also through the bridge. For this, download NI's "Device Updater" (1.2.0 or 1.7.0) and
     leave the ZIP file in your Downloads folder; the installer reads firmware 42 from it, on your computer only.
   Keep the Z2 switched on and connected while writing.
3. The matching djay mapping (version 10) comes as a separate package, "Z2-ReConnect-djay-Mapping".
4. "Quick start.png" shows everything in 3 steps, "Guide pad layers.png" the pads and FLUX.
If something goes wrong: https://github.com/AdTurntables/Z2-ReConnect (rescue folder).

Private hobby project, not affiliated with Native Instruments or Algoriddim, no warranty. Use at your own risk.
THIRD_PARTY_NOTICES.txt: licences of the XMOS libraries inside the bridge firmware.
"""

DJAY_README = """Z² Re:Connect – djay Pro Mapping Version 10
============================================

ENGLISH
Needs a Z2 running the Z² Re:Connect firmware 0.9.0 Beta 5 or newer, and djay 6.
With older firmware (Beta 2 to 4) please use mapping version 9 (in the Beta 4 release).
1. Copy "Traktor Kontrol Z2.djayMidiMapping" to the iPad (e.g. with the Files app) and open it in djay or
   import it under Settings -> MIDI. Remove an older Z2 mapping first.
2. Audio settings in djay (needed for DVS to work):
   - Mixer mode: Internal
   - Output: Traktor Kontrol Z2 ch 1-2
   - Headphones: Traktor Kontrol Z2 ch 3-4
   - DVS input deck 1: Traktor Kontrol Z2 ch 3-4, deck 2: Traktor Kontrol Z2 ch 5-6
   On the mixer, switch on the two TRAKTOR buttons at the top (A and B); they then light orange.
   Then switch DVS on with REL / INTL.
3. Quick start: "Quick start.png". Controls: "Controls djay.png". Pads and FLUX: "Guide pad layers.png".
New in version 10: CUE MIX controls djay's headphone mix (cue / master). While a TRAKTOR button is on, the Z2 with
Beta 5 or newer only outputs djay's headphone signal, so nothing is mixed twice. PHONES, MASTER and BOOTH are still
controlled by the Z2 itself only.
Since version 9 (needs djay 6): holding FLUX switches a pre-trigger layer for the pads per deck (pre-trigger cue,
Neural Mix stems via pre-trigger, pre-align), layer 4 with sections (TrackSense) and Phrase Sync, SHIFT+FLUX = slip,
SHIFT+SNAP Automix, SHIFT+QUANT Crossfader FX, SHIFT+SETTINGS Transition Now, SHIFT+REL/INTL Filter FX.
With djay 5 the previous functions keep working, the new ones don't. Version 8: cue colours, level meters A/B.
On a computer with NI's Z2 software installed, the Z2 shows up twice as a MIDI device: use the mapping only on
"Traktor Kontrol Z2", not on "Traktor Kontrol Z2 MIDI" (no mapping there).
Only if NI's Z2 software (Controller Editor) is installed on the computer next to djay and the LEDs flash orange:
import "DJ Pro Clean Off.nckz2" in the Controller Editor (File -> Import...) and select it for the Z2.

Unofficial community project, not affiliated with Native Instruments or Algoriddim, no warranty.
"""


def add(z, path, data):
    info = zipfile.ZipInfo(path, date_time=DATE)
    info.external_attr = 0o100644 << 16
    info.create_system = 3
    info.compress_type = zipfile.ZIP_DEFLATED
    z.writestr(info, data, compresslevel=9)


def pack(name, items):
    out = os.path.join(OUT, name + ".zip")
    with zipfile.ZipFile(out, "w") as z:
        for src, dst in items:
            add(z, name + "/" + dst, src if isinstance(src, bytes) else open(src, "rb").read())
    print(out, os.path.getsize(out) // 1024, "KB,", len(items), "files")


os.makedirs(OUT, exist_ok=True)
GUIDES = [(G + "z2_schnellstart.png", "Schnellstart.png"), (G + "z2_schnellstart_en.png", "Quick start.png"),
          (G + "z2_ebenen.png", "Anleitung Pad-Ebenen.png"), (G + "z2_ebenen_en.png", "Guide pad layers.png")]
pack("Z2-ReConnect-0.9.0-beta5-Windows",
     [("dist_win/Z2-ReConnect-Installer.exe", "Z2-ReConnect-Installer.exe")] + GUIDES +
     [(WIN_README.replace("\n", "\r\n").encode("utf-8-sig"), "LIES MICH - READ ME.txt"),
      ("../rescue/THIRD_PARTY_NOTICES.txt" if os.path.isfile("../rescue/THIRD_PARTY_NOTICES.txt")
       else "../Z2-ReConnect-GitHub/rescue/THIRD_PARTY_NOTICES.txt", "THIRD_PARTY_NOTICES.txt")])
shutil.copyfile("dist_mac/Z2-ReConnect-0.9.0-beta5-Mac.zip", os.path.join(OUT, "Z2-ReConnect-0.9.0-beta5-Mac.zip"))
print(os.path.join(OUT, "Z2-ReConnect-0.9.0-beta5-Mac.zip"), "copied")
pack("Z2-ReConnect-djay-Mapping-v10",
     [("../djay/Traktor Kontrol Z2.djayMidiMapping", "Traktor Kontrol Z2.djayMidiMapping"),
      ("../djay/controller-editor/DJ Pro Clean Off.nckz2", "DJ Pro Clean Off.nckz2"),
      (G + "z2_djay_mapping.png", "Belegung djay.png"), (G + "z2_djay_mapping_en.png", "Controls djay.png")] + GUIDES +
     [(DJAY_README.replace("\n", "\r\n").encode("utf-8-sig"), "LIES MICH - READ ME.txt")])
