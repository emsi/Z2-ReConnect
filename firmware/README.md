# Z2-Re:Connect – Firmware and MIDI assignments

Z2-Re:Connect is a small patch to NI's own firmware (firmware 42, or firmware 51 on devices with factory firmware 51).
It replaces the unused network interface with **USB-MIDI 1.0** and adds a module that translates button, knob and
encoder movements into MIDI messages and controls LEDs via MIDI. Audio, the built-in mixer and HID for Traktor on
a computer remain unchanged.

As of 0.9.0 Beta 5, USB-MIDI, pad layers, cue colours, level meters A/B and reconnecting have been tested with djay on
iPad (based on firmware 42). Since Beta 3, NI's control panel supplies calibrated knob and fader values. Since Beta 4,
Mic/AUX stays in the master mix and the master meter turns red 12 dB later. Since Beta 5, when a TRAKTOR button is on,
the Z2 sends only USB 3/4 to the headphones (see TECHNIK.md). See [`TECHNIK.md`](TECHNIK.md) for technical details,
addresses and known limitations.

## MIDI assignments (MIDI channel 1)
**From the Z2 to the app**
- **48 buttons** → Note On (Velocity 127) / Note Off, notes 36–83. Button i = bit (i % 8) of byte 3 + i/8 in the panel report.
  - 36 TRAKTOR A · 37 TRAKTOR B · 38 SNAP · 39 SETTINGS · 40 QUANT · 43 BROWSE press
  - 44 LOAD A · 45 LOAD B · 46 CUE A · 47 CUE B · 48 REL/INTL A · 49 REL/INTL B · 50 SYNC A · 51 SYNC B
  - 52 MIC · 53 FX1 ON · 54 A-FX1 · 55 A-FX2 · 58 LOOP A press
  - 60 DECK C · 61 DECK A · 62–65 Pads A1–A4 · 66 FLUX A
  - 68 SHIFT · 69 DECK B · 70 DECK D · 71–74 Pads B1–B4 · 75 FLUX B
  - 76 FX2 ON · 77 B-FX1 · 78 B-FX2 · 81 LOOP B press · 83 Crossfader reverse switch
  - The remaining notes (41, 42, 56, 57, 59, 67, 79, 80, 82) correspond to bits whose meaning is still unknown.
- **26 knobs/faders** → CC (0–127, with hysteresis and, since Beta 3, the device's factory calibration).
  - 20 Mic/Aux Vol · 21 Mic/Aux Tone · 22 Headphones · 23 Cue Mix · 24 Master · 25 Booth or XF Curve
  - 26 FX1 Dry/Wet · 27 FX1 FX
  - 28 Gain A · 29 Hi A · 30 Mid A · 31 Low A · 102 Filter A
  - 103 FX2 Dry/Wet · 104 FX2 FX
  - 105 Gain B · 106 Hi B · 107 Mid B · 108 Low B · 109 Filter B
  - 110 Deck C Vol · 111 Deck D Vol · 112 Fader A · 113 Fader B · 114 Crossfader · 115 XF Curve or Booth
- **3 encoders** → relative CC: 16 Browse · 17 Loop A · 18 Loop B. Values 1…7 = clockwise, 127…121 = anticlockwise.
- All control positions are sent once on connection.
- **Pad layers.** DECK A / DECK C (DECK B / DECK D on the right) switch layers independently on each side. The firmware controls the DECK LEDs.
  Layer 1 = both off, 2 = A/B on, 3 = C/D on, 4 = both on. The pads send their notes (62–65, 71–74) on **channels 1, 4, 5, 6** for layers 1–4 respectively.
  Note Off uses the channel on which the pad was pressed. The DECK buttons continue to send their notes on channel 1.

**From the app to the Z2 (LEDs)**
- A note with the same number as the button (channel 1) controls that button's LED. Velocity 0–127 sets the brightness. Note Off = off.
- **Pads.** A pad note on channel 1, 4, 5 or 6 sets the brightness of that pad on layer 1–4 respectively. The firmware remembers each layer and displays the active one in its colour (1 blue, 2 purple, 3 yellow, 4 white). It ignores LED notes from the app for DECK A–D.
- **Cue colours.** On every layer, velocity 1–16 selects a colour at full brightness and 17–32 selects the same colour dimmed. The palette is 1 red, 2 red-orange, 3 orange, 4 amber, 5 yellow, 6 lime, 7 green, 8 spring green, 9 cyan, 10 sky blue, 11 blue, 12 indigo, 13 violet, 14 magenta, 15 pink, 16 white. Other values still set brightness in the layer colour. The djay mapping (version 8 onwards) sends these values via `userInfo` (`padColorsActive`/`padColorsDimmed`).
- Measurements on the device (20.11.2026) confirmed that each button note controls its own LED. Rel/Intl A/B have two colours (0x12/0x13 and 0x1A/0x1B respectively). The note controls the green LED (0x13/0x1B). Deck C/D have a second LED (0x0B/0x0C).
- Other LEDs without buttons include 0x80/0x01 small triangle at the top, 0x80/0x02 record symbol (orange), 0x81/0x01, 0x09, 0x11, 0x19 = meter labels A, B, C, D, 0x81/0x21 MST, 0x81/0x27 USB symbol.
- **Channel 2, CC n (1–94)** → direct control of LED n in report 0x80. This includes the pad RGB channels 0x1D–0x34 and the 7-segment displays 0x35–0x5E (segment order g, c, b, a, f, e, d).
- **Channel 3, CC 65–68** → level meters A, B, C, D as bars. Value 0–7 = number of lit LEDs (C/D continue to show the master level while the hardware controls the master meter).
- **Channel 3, CC n (1–40)** → direct control of LED n in report 0x81. VU meters A 0x02–0x08, B 0x0A–0x10, C/Master-L 0x12–0x18, D/Master-R 0x1A–0x20, MST 0x21, MIC 0x22, Cue A/B 0x23/0x24, TRAKTOR A/B 0x25/0x26, USB 0x27, XF-Reverse 0x28.
- **LED ownership.** With the first LED command, the app takes control of the Deck A, Deck B, 7-segment, USB symbol and Browse LED groups (mask 0xB3). The hardware retains control of the master and mic meters.
  To change the mask, use **channel 16**. CC 126 sets bits 0–6 (01 Deck A, 02 Deck B, 04 master VU, 08 mic, 10 7-segment, 20 USB, 40 unknown). CC 127 ≥ 64 sets bit 7 (Browse).
  Byte 2 of 0xF1 (audio) is 0x40. The Z2 continues to mix Mic/AUX into the master internally (since Beta 4). With 0, AUX went silent until restart.

## Building
- Core code in `z2midi/` (C99). Build the host tests with `gcc -std=c99 -Wall -Wextra -Werror z2midi.c test_z2midi.c`.
- Build the module and run the XS1 simulator test with `stage2/build_blob.sh` (WSL, `Z2_FW=51` for the firmware 51 build).
  The module must omit C startup code (`-nostartfiles`, entry point `_start` in `hooks.S`) to fit in the network buffer.
  It fills the entire buffer, so adding features requires freeing up space first.
- Firmware module in `stage2/` (`midi_glue.c`, `gen_hooks.py` → `hooks.S` / `hooks_fw51.S`). Simulator test in `stage2/sim_test.c`.
- The developer tools for patching, building the image and flashing are deliberately **excluded** from this repository
  because they write to the Z2 without the installer's safety checks.
- **Installation and restoration of the original firmware** should only be done with the installer (`installer/`), which always makes a backup.
