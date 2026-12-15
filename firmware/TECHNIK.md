# How Z2-Re:Connect is built

Addresses refer to core 1 RAM (base 0x10000). All information comes from analysing our own devices.
This repository contains no NI firmware.

## Firmware image layout
| Offset | Contents |
|---|---|
| 0x00 | XMOS image header with tag 0x1a551e5, check words, size and version |
| 0x20 | Segment table with the length of core 0 and the location and length of core 1 |
| 0x34 | Core 0, including the mixer DSP (EQ, filter, crossfader, limiter, meters), control panel and settings |
| Next | Core 1, including USB (XUD), endpoint 0, audio buffers, HID and networking (CDC-ECM “ni-mx2”) |

The image stores each byte with its bits in reverse order. It uses no encryption. The build uses xTIMEcomposer
14.4.1 (`build/build_image.sh`, `xflash --upgrade`). With NI's unmodified cores, the result matches the original
byte for byte.

## Flash memory and the update slot
The flash contains the bootloader, the factory image (never written to) and an update slot. NI's DFU mechanism
and the installer write only to the update slot. If an image has an invalid checksum, the bootloader starts the
factory image.

| Board | Factory firmware | Flash chip | Update slot |
|---|---|---|---|
| Older | 30 | Atmel | 0x20000 |
| “MX2 REAR REV 8” | 51 | Macronix MX25L8006E | 0x19000 |

The settings (records with tag 0x11300001) sit beyond the bootloader's search window.

## The patch
1. **Descriptor.** The patch replaces the 55 bytes of the network interface (CDC-ECM, interfaces 5/6) with USB-MIDI 1.0.
   Bulk endpoints 0x03 / 0x84 use 512-byte packets. The patch relocates the descriptor template and adjusts its
   length and bNumInterfaces. A branch in the endpoint 0 handler ensures the device always advertises MIDI.
2. **Module.** The code in `stage2/` (`midi_glue.c` + `z2midi/`, hooks from `gen_hooks.py`) completely fills the
   unused network packet buffer. At startup, memory clearing begins just beyond it.
3. **Hooks** in NI's HID thread handle startup (setting up the MIDI IN endpoint), each HID report (→ MIDI on
   EP 0x84), transfer completions on EP 0x84 and incoming data on EP 0x03 (→ LED reports 0x80/0x81, feature 0xF1).
4. **Interrupt handlers** read the token channel via `sp[6]` in place of `dp`. This lets the hooks leave interrupts
   enabled. Disabling them occasionally caused the Z2 to drop off the USB bus.
5. **Calibrated analogue values (since Beta 3).** Core 1 gets the control values for panel report 0x02 from core 0.
   NI requests raw values. The patch changes the parameter from 1 to 0 at two call sites (`mkmsk r2,1` →
   `ldc r2,0`, 2 bytes each). Core 0 then supplies values with the device's factory calibration applied (minimum
   and maximum mapped to the full range, with a small dead zone at the centre). Previously, faders that fell
   short of 0 or the maximum could never send CC 0 or 127, leaving dead spots on the crossfader. The module
   itself is unchanged.
6. **Mic/AUX stays in the master mix (since Beta 4).** When taking control of the LEDs, the module sends feature
   report 0xF1 to the Z2. Byte 2 controls audio routing. Bit 0x40 means “mix Mic/AUX into the master internally”.
   Through Beta 3 this byte was 0, so Mic/AUX went only to the computer (USB IN 1/2) and stayed silent in the
   master until the Z2 was powered off. The new report is `F1 B3 40`. Tests on the device confirmed that sending
   `F1 B3 40` immediately restores AUX. Reading back 0xF1 does not show byte 2. To keep the end of the module
   aligned with the known free word, 20 bytes of padding precede the receive buffer (`gen_hooks.py`, `PAD`).
7. **Master level meter (since Beta 4, core 0).** NI boosts the master level by +9 dB for the LED thresholds
   (a multiplier of 2.818 in 8.24 fixed-point format, loaded once from the constant area of core 0). With djay
   and MASTER at 12 o'clock, the meter started showing red around −18 dBFS and was fully red by −12 dBFS.
   The multiplier is now 0.708 (−3 dB), so the meter turns red 12 dB later. Tests on the device with test
   tones confirmed this.
8. **Headphones in DVS mode (since Beta 5, core 0).** NI's cue mix (`cuexf`) does not perform a true crossfade.
   Between about 12% and 88% of the knob's travel, both the cue bus (USB 3/4 + cue sends) and the main bus
   (including USB 1/2, +5 dB) reach the headphones at full level. Since djay already mixes the master into
   USB 3/4, the headphones received the master twice. The call to NI's crossfade in the mixer process
   (42: 0x1743a, 51: 0x17466) now points to a custom 32-byte routine in a gap filled with padding
   (42: 0x1a308, 51: 0x1a334, source `firmware/tile0_cue/cue_cave.S`). It checks whether a TRAKTOR button
   mutes its channel (`out_gain` gain2 = 0 at Mixer+0x78 / +0x300, maintained by NI's code).
   If so, it copies the cue bus unchanged to the headphone path. Otherwise it branches to NI's crossfade as
   before. The routine was checked against NI's function in the simulator (bit-for-bit identical with both
   buttons off) and tested on the device (Macronix variant). Nothing else changes in core 0. The image
   stays the same size.

## Addresses (core 1)
| Item | Firmware 42 | Firmware 51 |
|---|---|---|
| dp / cp | 0x189e0 / 0x187a0 | 0x189b0 / 0x18790 |
| Descriptor template (389 bytes) | 0x18dd4 | 0x18e80 |
| Length variable | 0x1934c | 0x193f8 |
| Branch / target in endpoint 0 | 0x11f70 / 0x11f8e | 0x11f8c / 0x11faa |
| Memory clearing at startup | 0x18514 | 0x18594 |
| Network buffer (8 × 0x1fc) | 0x19f8c..0x1af6c | 0x19ffc..0x1afdc |
| Module | 0x19f90..0x1af6c | 0x19ffc..0x1afd8 |
| Hook sites | 0x12d5e, 0x12c6c, 0x12e62 | 0x12d6a, 0x12c78, 0x12e6e |
| Interrupt sites | 0x14dc2, 0x14e00 | 0x14e2e, 0x14e6c |
| Calibrated values (call sites) | 0x12aee, 0x12cd2 | 0x12afa, 0x12cde |
| Master level multiplier (core 0, word / load site) | 0x1c784 / 0x16e66 | 0x1c784 / 0x16e92 |

The offsets between 42 and 51 vary. Do not shift every address by the same amount. In 51, the module starts at
the beginning of the buffer. For a full 512-byte packet, NI's OUT interrupt handler writes one word past the
receive buffer. Placing the module at buffer+4 would overwrite a live variable.

Why a separate build for 51? Firmware 51 selects the settings location according to the flash manufacturer.
Firmware 42 only knows the Atmel layout. Core 0 and core 1 of firmware 51 must also stay together because they
use new commands to communicate.

## Known limitations
- **Network mode.** A stored setting (record 0x11300001, word 8, bit 0, settable with a hidden button combination)
  enables NI's network function. NI then uses the buffer occupied by the module. The factory default is 0.
  The installer checks the bit before writing.
- An oversized OUT packet (514 bytes or more) overwrites a variable beyond the buffer. A compliant host never
  sends such a packet.
- `mg_midi` takes up to ~0.1 ms for very large MIDI packets. This is harmless because the USB core responds with
  NAK during that time.
- NI's PC driver can change LED ownership through a separate request. This request does not occur on iPad.
- The device uses its stored calibration (factory settings or the last calibration made with NI's driver).
  Recalibration requires NI's firmware and driver on a computer. Z2-Re:Connect cannot recalibrate the device.

## Safety
- Only the update slot is written to. The factory image stays untouched.
- The installer only writes images whose checksums exactly match a tested build and reads them back afterwards.
- If an image starts but USB/DFU fails, recovery requires an SPI programmer (`rescue/`).
