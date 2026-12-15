# Controller Editor template: no LED conflict with djay (Mac/Windows with NI software)

**Only needed if NI's Z2 software (driver, Controller Editor) is installed on the same computer as djay**, for example
because you still use Traktor there. On iPad/iPhone it is not needed.

**Problem:** NI's Controller Editor keeps talking to the Z2 and switches the LEDs itself: pads flash orange when pressed
and then djay's cue colours come back.

**Fix:** import `DJ Pro Clean Off.nckz2` in the Controller Editor (File → Import…) and select it for the Z2. In this
template the controls are switched off, so the Controller Editor leaves the LEDs alone. Traktor does not use Controller
Editor templates and keeps working as before. To undo it, select your previous template again.

If you only use djay on this computer, you can instead remove NI's Z2 software with Native Access.

**Two Z2 MIDI devices in djay?** With NI's software installed, the Z2 shows up twice: the USB-MIDI device of
Z2-Re:Connect (use the djay mapping on this one) and a device from NI's driver / Controller Editor (switch it off in
djay). With the right one, all knobs and EQs work and the pads show the cue colours.

Made and tested by a tester on macOS, thank you!
