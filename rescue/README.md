# Rescue: Z2 hangs on the bridge (SPI programmer)

**Is this for you?** Only if all of this is true:
- you used the intermediate step (tester version) and your Z2 now hangs on the bridge;
- after switching on, all LEDs are on, there is no audio, and the Z2 shows up on the PC as "Z2 Re:Connect Bridge"
  with version 1 (NI's Device Updater shows *Installed Firmware 1* and the update fails);
- switching it off and on four times and SHIFT + SETTINGS do not help.

This happens on units with a flash chip the bridge does not support, for example a **Macronix MX25L8006E** (see
issue #2). Your **factory firmware is very likely untouched**. Only the bridge in the update area has to be switched
off: 4 bytes are cleared, and the boot loader then starts your factory firmware again.

> [!WARNING]
> You open the device and work on the board at your own risk. Take your time.
> The dumps you read contain Native Instruments' firmware: **keep them private, do not upload or share them.**

## What you need
- A **CH341A** USB programmer with a **SOIC-8 test clip**. Use a **3.3 V version** or a 3.3 V adapter: the classic
  black CH341A puts 5 V on the data lines, and the flash chip is a 3.3 V part.
- On the PC:
  - [flashrom](https://www.flashrom.org/) (Windows build; version 1.7.0 worked) and, for the CH341A, the **WinUSB**
    driver, installed with [Zadig](https://zadig.akeo.ie/);
  - Python 3;
  - from this folder `z2_spi_rescue.py`;
  - the bridge file you installed: for Beta 2 and newer [`installer/z2rc_bridge.z2bridge`](../installer/z2rc_bridge.z2bridge)
    (bridge v2); for the very first test version (26.11.2026)
    [`z2rc_bridge_tester1.z2bridge`](z2rc_bridge_tester1.z2bridge) in this folder.

## Steps
1. **Switch the Z2 off and unplug ALL cables** (power supply and USB). Open the case.
2. Find the **8-pin flash chip** next to the XMOS chip. On the units known so far it is labelled U24, for example
   "MXIC 25L8006E". Find **pin 1**: it is marked by a small round dimple moulded into the chip, **bottom left when
   the label reads the right way up**. Do not go by paint marks or smudges on the chip; on one unit a white paint
   mark sat on the opposite edge.
3. Put the clip on the chip. The **red wire is pin 1**, on the side of the dimple. Connect the clip to the CH341A and
   the CH341A to the PC. The Z2 stays switched off and unplugged.
4. **Read the chip twice:**
   ```
   flashrom -p ch341a_spi -r dump1.bin
   flashrom -p ch341a_spi -r dump2.bin
   ```
   flashrom usually detects the chip on its own (the Macronix chip shows up as
   "MX25L8005/MX25L8006E/MX25L8008E/MX25V8005", 1024 kB). Only if it lists several chip names, add the matching one:
   `-c "MX25L8005/MX25L8006E/MX25L8008E/MX25V8005"`. If no chip is found: re-seat the clip and check pin 1.
5. **Run the script:**
   ```
   python z2_spi_rescue.py dump1.bin dump2.bin z2rc_bridge_tester1.z2bridge rescued.bin
   ```
   It only continues if both reads are identical and the bridge is found **exactly once**, byte for byte. It writes
   `rescued.bin`, which differs from your dump in exactly 4 bytes. If it says **STOP**, write nothing and post the
   output in issue #2. The output contains no firmware.
6. **Write it back** (flashrom verifies automatically):
   ```
   flashrom -p ch341a_spi -w rescued.bin
   ```
   If you needed `-c "…"` in step 4, add it here too. Wait for "VERIFIED".
7. Remove the clip, close the case, connect power and USB, switch on. The Z2 should start with its **factory firmware**
   again: NI's Device Updater then shows its old version, for example *Installed Firmware 51*.
8. Please report the result in issue #2. Each report helps to support these units properly.

**Keep `dump1.bin` safely and privately.** It is the complete backup of your flash.

## If the programmer cannot read the chip (board "MX2 REAR REV 8", factory firmware 51)
On this board the programmer's 3.3 V pin feeds not only the flash chip but the whole 3.3 V rail of the board. That
draws too much current: the programmer drops out and finds no chip, or reads garbage. Typical sign: without the clip
the CH341A works, but as soon as the clip is on it drops off USB, and flashrom reports
`Couldn't open device 1a86:5512` or `LIBUSB_TRANSFER_TIMED_OUT`. One tester solved it like this
(it worked on one unit, so far it is the only known way short of desoldering the chip):
1. **Disconnect the VCC wire of the clip** (chip pin 8, 3.3 V) so the programmer no longer supplies power: cut it,
   or bend away / remove that pin at the adapter. Check with a multimeter (continuity) which wire goes to pin 8
   before you cut anything. All other wires stay connected.
2. **Power the board from its own power supply** instead. The mixer's ribbon cable and power cable are short: put
   the board on something raised, right next to the open case, so that both still reach.
3. **Connect ground**: a wire from the programmer's GND to the grounding point of the case (where the board is
   normally screwed to the case). Without a common ground the programmer reads nothing useful.
4. **Order:** clip on the chip first, then switch the Z2 on, and only then plug the CH341A into the PC. Continue with
   step 4 above (read twice, script, write, wait for "VERIFIED"); the Z2 stays on for reading and writing. The script only
   continues if both reads are identical, which also catches a read that was disturbed while the board was running.
5. Switch off, remove the clip, put everything back together.
