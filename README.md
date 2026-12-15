<h1 align="center">Re:Connect</h1>

<p align="center">
  <img src="grafik/re_connect_intro.gif" alt="Z2 Re:Connect animation" width="400">
</p>

## Z2-Re:Connect

**Use the Native Instruments Traktor Kontrol Z2 without drivers on iPad and iPhone, and as a standard USB device
probably also on Android, Mac and Linux: audio and USB-MIDI.**
For example with djay Pro (4 decks, DVS), with four pad layers per deck, cue colours on the pads and level meters.
**New: the Z2 now also controls the new features of djay 6** (Pre-Trigger, sections / TrackSense, Phrase Sync, Magic
Cue Points, Crossfader FX) with the djay mapping version 10.

| Device | Status |
|---|---|
| iPad, iPhone (djay Pro) | **tested** |
| Mac (djay Pro) | **works** (reported by a tester), no matter whether the firmware was installed with Windows or Mac. With NI's Z2 software installed, see the Mac notes below. |
| Android, Linux | should work: the Z2 then reports itself as a standard USB device (USB Audio Class 2.0 + USB-MIDI). **Not tested yet.** On some Android devices only stereo may reach the apps; the device must support USB host (OTG). Feedback welcome. |

![Now with djay 6: controls in djay](grafik/z2_djay_mapping_en.png)

![Four layers per pad row plus FLUX](grafik/z2_ebenen_en.png)

![Quick start in 3 steps](grafik/z2_schnellstart_en.png)

> **Private hobby project with no commercial background. Not a product of Native Instruments or Algoriddim.
> Use at your own risk, without any warranty.** Current version: **0.9.0 Beta 5**, a public test run.
> New in Beta 5: headphones in DVS mode. While a TRAKTOR button is on, the Z2 only outputs djay's headphone signal and
> no longer adds the master itself (until now the master was in the headphones twice and very loud at 12 o'clock).
> CUE MIX then controls djay's headphone mix (mapping version 10, needs Beta 5).
> A Z2 running Beta 2, 3 or 4 is simply updated with the new installer.

## Why this project?
I'm not a programmer or an IT specialist. I've been a DJ for many years and always loved my DJ gear, and it made me sad
that some devices simply can't be used anymore at some point. It's a real shame to watch good equipment gather dust until
it ends up in the bin.

That's how the idea for the **Re:Connect project** came about: breathing new life into old DJ and music hardware.
The Traktor Kontrol Z2 is the first device.

## Download
Under **[Releases](../../releases)**: `Z2-ReConnect-0.9.0-beta5-Windows.zip` or `…-Mac.zip`, plus the djay mapping
`Z2-ReConnect-djay-Mapping-v10.zip`. The installer finds out by itself which firmware your Z2 has (its check writes
nothing):

| Firmware in the Z2 | Windows | Mac |
|---|---|---|
| **42** (last NI version) or an older Z2-Re:Connect | tested | experimental |
| **51** (factory firmware of the later board "REV 8") | proven on several units | not possible, please use Windows |
| **30** (factory firmware of early units) | proven; needs the file of NI's Device Updater (1.2.0 or 1.7.0) in your Downloads folder | not possible, please use Windows |
| other | refused, nothing is written | refused |

> [!NOTE]
> **This table is only about the installer, i.e. the computer you install with, not about where the Z2 works
> afterwards.** The firmware is stored in the Z2 itself. A Z2 installed with Windows works on a Mac, iPad and iPhone
> exactly the same as one installed with the Mac installer. If your Z2 has firmware 51 or 30 and you only use a Mac,
> borrow a Windows PC once for the installation, then use the Z2 on your Mac.

On factory firmware 51 and 30 the installer first writes a small **bridge firmware** (own code) into the update slot and
then Z2-Re:Connect through it. The factory firmware is never touched. On 51 it builds Z2-Re:Connect from the factory
firmware of your own unit; NI's Device Updater is not needed. Details: [`installer/LIESMICH.md`](installer/LIESMICH.md).

> [!IMPORTANT]
> - **Never use NI's updater program on a firmware-51 unit:** its firmware 42 does not fit the later board.
> - **NI's hidden network mode** does not go together with Z2-Re:Connect. It is off as delivered; the installer checks
>   it before writing.
> - **If a unit hangs on the bridge** (all LEDs on, shows up as "Z2 Re:Connect Bridge"): switch it off and on four
>   times. If that does not help, see the SPI programmer rescue in [`rescue/`](rescue/).

**Audio settings in djay** (needed for DVS to work):

| Setting | Value |
|---|---|
| Mixer mode | Internal |
| Output | Traktor Kontrol Z2 ch 1-2 |
| Headphones | Traktor Kontrol Z2 ch 3-4 |
| DVS input deck 1 | Traktor Kontrol Z2 ch 3-4 |
| DVS input deck 2 | Traktor Kontrol Z2 ch 5-6 |

On the mixer, the two **TRAKTOR** buttons at the top (A and B) must be on, lit orange. Then switch DVS on with
**REL / INTL**.

**djay on a Mac (or PC) with NI's Z2 software installed**, e.g. because you still use Traktor there:
- **The Z2 shows up twice as a MIDI device.** One is the USB-MIDI device of Z2-Re:Connect (built into the firmware,
  MIDI channel 1); the djay mapping belongs to this one. The other comes from NI's driver / Controller Editor on the
  computer. In djay, use the mapping only on "Traktor Kontrol Z2" and leave "Traktor Kontrol Z2 MIDI" without a
  mapping. The right one: all knobs and EQs work and the pads show the cue colours.
- **LEDs flash or light up orange**: that is NI's Controller Editor switching the LEDs. Import the template from
  [`djay/controller-editor/`](djay/controller-editor/), Traktor is not affected.
- Without NI's Z2 software (or on iPad/iPhone) there is only one device and no LED conflict.

**Requirements:** Z2 on its power supply, plugged directly into the computer via USB (no hub), Traktor closed. On
Windows, the NI driver for the Z2 must be installed.

The installer reads the firmware from your Z2 first, **always makes a backup** and only writes if the firmware matches
the expected version exactly. With the backup you can go back to the original firmware at any time. Start it with
`--lang en` or pick English on the first page.

Please report every test, also a successful one, as an **[issue](../../issues)**: operating system, device
(iPad/iPhone/Android …), app, what happened. After an install through the bridge please attach `Z2-ReConnect-Bridge-Protokoll.txt` and
`Z2-ReConnect-Diagnose.txt` from `Documents\Z2-Firmware-Backup` (no serial number, no firmware inside).

## What's inside?
| Folder | Contents |
|---|---|
| `installer/` | Installer (Python, window and text version), patch files, tests, build scripts |
| `firmware/` | Source code of the new firmware parts, MIDI assignment ([`firmware/README.md`](firmware/README.md)) and technical notes ([`firmware/TECHNIK.md`](firmware/TECHNIK.md)), both in German |
| `djay/` | djay mapping, the script that generates it, and the control list; `controller-editor/`: template against LED conflicts when NI's software is installed next to djay |
| `grafik/` | Images: controls, pad guide and quick start (German and English) |
| `rescue/` | SPI programmer rescue for units hanging on the bridge |

## Legal: no NI firmware in this repository
This repository contains **no firmware from Native Instruments**. The patch files (`*.z2patch`, `*.z2p51`, each under
3 KB) only contain copy instructions and the newly written bytes. The original firmware always comes from your own
device, or for factory firmware 30 from NI's Device Updater file that you downloaded yourself, read on your computer
only. The bridge firmware is own code.
Backups (`*.z2backup`) and flash dumps contain the original firmware and must **not** be shared.
"Native Instruments", "Traktor" and "Kontrol" are trademarks of Native Instruments, "djay" of Algoriddim.

## License
Own code and own documents: [MIT](LICENSE).
