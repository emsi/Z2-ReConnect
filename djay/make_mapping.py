"""Generate the djay mapping for a Z2 running Z2-Re:Connect.
See djay/Belegung.md for the assignments (djay handles mixing, 4 decks). Since version 9 (djay 6), holding FLUX
activates a Pre-Trigger layer for each deck via djay modifiers (modifier4 / modifier5, conditions in the mapping).
Other additions include TrackSense sections, Phrase Sync, Magic Cue Points, Crossfader FX, Filter FX and Automix.

  python make_mapping.py              -> Traktor Kontrol Z2.djayMidiMapping
  python make_mapping.py --cuepoint   -> farbtest/Traktor Kontrol Z2 (CuePoint).djayMidiMapping: same assignments,
                                         but cue pads use the keyPaths cueOrJumpIfAlreadySetCuePointN as in the
                                         Launchpad mapping with cue colours. For colour testing only."""
import plistlib, os, sys
CUEPOINT = "--cuepoint" in sys.argv
C = []
def note(kp, n, shift=False, led=True, out=None, midiChannel=0, cond=None, **kw):
    d = dict(keyPath=kp, midiChannel=midiChannel, midiData=n, midiMessageType=1, **kw)
    if out is not None: d["output"] = out
    elif led: d["output"] = {}
    if shift: d["modifier"] = True
    if cond: d["condition"] = cond
    C.append(d)
def cc(kp, n, shift=False, **kw):
    d = dict(keyPath=kp, midiChannel=0, midiData=n, midiMessageType=3, **kw)
    if shift: d["modifier"] = True
    C.append(d)
def led(idx, lo=0, hi=127):
    """Control LED idx in report 0x80 directly via MIDI channel 2, CC idx (see firmware/README.md)."""
    return dict(midiChannel=1, midiMessageType=3, midiData=idx, midiMinValue=lo, midiMaxValue=hi)

# General controls and library
note("application.modifier", 68)                                        # SHIFT
cc("musicLibrary.libraryRotary", 16, controlType="rotary")              # Turn BROWSE
cc("musicLibrary.sourceRotary", 16, True, controlType="rotary")
note("musicLibrary.toggleLibrarySource", 43, led=False)                 # Press BROWSE
note("musicLibrary.libraryBack", 43, True, led=False)
note("musicLibrary.toggleLibraryVisible", 38)                           # SNAP
note("application.automix", 38, True)                                   # SHIFT+SNAP: Automix on/off
note("application.viewModeNext", 39, led=False)                         # SETTINGS
note("mixer.crossfadeFXTransition", 39, True, led=False)                # SHIFT+SETTINGS: Transition Now
note("application.quantizeToggle", 40)                                  # QUANT
note("mixer.crossfadeFXToggle", 40, True)                               # SHIFT+QUANT: Crossfader FX on/off

# Mixer (djay handles mixing)
cc("mixer.crossfade", 114)
cc("mixer.crossfadeStyle", 115)                                         # XF Curve
note("mixer.midiHamsterSwitchToggle", 83, led=False)                    # XF-Reverse (firmware controls the LED)
# The Z2 controls PHONES (CC 22), MASTER (CC 24) and BOOTH (CC 25) directly. Mapping them to the djay controls
# as well applied each adjustment twice (verified on the device on 08.12.2026), so they are unmapped.
# As of version 10, CUE MIX (CC 23) controls djay's headphone mix. This requires firmware 0.9.0 Beta 5 or later.
# With a TRAKTOR button on, the Z2 outputs only djay's headphone signal (USB 3/4) without adding anything.
# Earlier firmware also mixes in the master (use mapping version 9 in that case).
cc("mixer.monitorMix", 23)                                              # Cue Mix -> djay's headphone mix
cc("microphone.level", 20)                                              # Mic/Aux Vol
cc("microphone.echoDuration", 21)                                       # Mic/Aux Tone
note("microphone.active", 52)                                           # MIC
cc("mixer.lineVolume3", 110)                                            # Deck C Vol
cc("mixer.lineVolume4", 111)                                            # Deck D Vol

for t, gain, hi, mid, low, flt, fader, cue, load, rel, sync, flux, loopb, loope, echo, fxa, fxb, dw, par, pad0 in (
        (1, 28, 29, 30, 31, 102, 112, 46, 44, 48, 50, 66, 58, 17, 53, 54, 55, 26, 27, 62),
        (2, 105, 106, 107, 108, 109, 113, 47, 45, 49, 51, 75, 81, 18, 76, 77, 78, 103, 104, 71)):
    T = "turntable%d." % t
    cc(T + "gain", gain); cc(T + "highEQ", hi); cc(T + "midEQ", mid); cc(T + "lowEQ", low)
    cc(T + "filter", flt)
    cc("mixer.lineVolume%d" % t, fader)
    note("mixer.monitorActive%d" % t, cue); note("mixer.monitorActive%d" % (t + 2), cue, True)
    note("musicLibrary.load%d" % t, load, led=False); note("musicLibrary.load%d" % (t + 2), load, True, led=False)
    note(T + "toggleControlMode", rel)                                  # REL/INTL = DVS on/off
    note(T + "filterFXSelectNext", rel, True, led=False)                # SHIFT+REL/INTL: next Filter FX
    note(T + "bpmSync", sync); note(T + "turntableIsSyncMaster", sync, True)
    # Holding FLUX activates the deck's Pre-Trigger layer (like SHIFT). Release it to restore normal cues.
    # A tester found latching (buttonMode "toggle") confusing on 08.12.2026.
    # Pad conditions check the modifier in djay (deck 1: modifier4, deck 2: modifier5). SHIFT+FLUX controls Slip.
    FX = "modifier%d" % (t + 3)
    # Without buttonMode, djay sets the value to 1 on press and 0 on release. The FLUX LED shows the modifier state.
    note("application.modifierValueToggle", flux, out=dict(keyPath="modifierState." + FX),
         actionParameter=FX, actionParameter2=1, actionParameter3=0)
    note(T + "deckSlipToggle", flux, True, led=False)                    # The LED belongs to the Pre-Trigger layer
    ON, OFF = FX + " == 1", FX + " == 0"
    note(T + "autoLoopOnOff", loopb); note(T + "reloop", loopb, True, led=False)
    cc(T + "autoLoopDurationRotary", loope, controlType="rotary")
    cc(T + "autoLoopMoveRotary", loope, True, controlType="rotary")
    note(T + "echoTransitionEffect", echo)                              # FX1 ON / FX2 ON = Echo Out
    note(T + "fx1Enabled", fxa); note(T + "fx2Enabled", fxb)            # A-FX1/2, B-FX1/2
    cc(T + "fx1WetDryValue", dw); cc(T + "fx1ParameterValue", par)
    # The firmware (revision 4) switches layers with DECK A/C or B/D and sends pad notes on a separate MIDI
    # channel for each layer (layer 1 channel 1, layer 2 channel 4, layer 3 channel 5, layer 4 channel 6).
    # LED feedback returns as the same note on the same channel (output {}). The firmware stores it per layer
    # and displays it in the layer colour (1 blue, 2 purple, 3 yellow, 4 white).
    # Cue 1-8 = cueOrJumpIfAlreadySet1..8 ("Start CUE" is a separate point and is unused).
    # With FLUX (variable on), the same pads activate the djay 6 Pre-Trigger functions at the end of the
    # current section (TrackSense). SHIFT works independently of FLUX.
    # The LEDs still show the cue or stem (output keyPath). Otherwise all pads light up at full brightness.
    SEC = ("jumpToPreviousSongSegment", "jumpToNextSongSegment", "phraseSync", "autoLoopSegmentBeatInterval")
    SEC_SHIFT = ("skipBackwardSegment", "skipForwardSegment", "toggleMagicCuePoints", "playPauseScheduled")
    for i in range(4):
        CUE = T + ("cueOrJumpIfAlreadySetCuePoint%d" if CUEPOINT else "cueOrJumpIfAlreadySet%d")
        note(CUE % (1 + i), pad0 + i, cond=OFF)                                   # Layer 1: Cue 1-4
        note(T + "scheduleCuePointCuePoint%d" % (1 + i), pad0 + i, cond=ON, out=dict(keyPath=CUE % (1 + i)))      #   with FLUX: Pre-Trigger Cue 1-4
        note(T + "clearCuePoint%d" % (1 + i), pad0 + i, True, led=False)
        note(CUE % (5 + i), pad0 + i, midiChannel=3, cond=OFF)                    # Layer 2: Cue 5-8
        note(T + "scheduleCuePointCuePoint%d" % (5 + i), pad0 + i, midiChannel=3, cond=ON, out=dict(keyPath=CUE % (5 + i)))
        note(T + "clearCuePoint%d" % (5 + i), pad0 + i, True, led=False, midiChannel=3)
        # Layer 3: Neural Mix, Pad 1 Vocals, 2 Melody (Harmonic), 3 Bass, 4 Drums
        st = 4 - i
        note(T + "unmixerFourTrackChannel%dActive" % st, pad0 + i, midiChannel=4, cond=OFF)
        note(T + "unmixerFourTrackChannel%dScheduleActive" % st, pad0 + i, midiChannel=4, cond=ON,
             out=dict(keyPath=T + "unmixerFourTrackChannel%dActive" % st))
        note(T + "unmixerFourTrackChannel%dSoloExclusive" % st, pad0 + i, True, midiChannel=4)
        # Layer 4 (channel 6): TrackSense sections, with FLUX: Pre-Align Cue 1-4
        note(T + SEC[i], pad0 + i, midiChannel=5, cond=OFF)
        note(T + "phraseAlignCuePointCuePoint%d" % (1 + i), pad0 + i, midiChannel=5, cond=ON, out=dict(keyPath=CUE % (1 + i)))
        note(T + SEC_SHIFT[i], pad0 + i, True, midiChannel=5)

# Cue colours (firmware revision 5). For a set cue, djay sends padColorsActive[colour], otherwise padColorOff.
# The firmware interprets velocities 1-16 as full palette colours and 17-32 as the same colours dimmed.
#   1 red, 2 red-orange, 3 orange, 4 amber, 5 yellow, 6 lime, 7 green, 8 spring green,
#   9 cyan, 10 sky blue, 11 blue, 12 indigo, 13 violet, 14 magenta, 15 pink, 16 white.
# The position of each djay colour is undocumented. The order follows the Launchpad mapping
# (red, orange, blue, yellow, green, pink, turquoise, purple, ...). Positions 9-16 are estimates to check on iPad.
# Each position has a unique value so tests can pinpoint incorrect assignments.
PAL = [1, 3, 11, 5, 7, 15, 9, 13, 10, 12, 6, 8, 4, 2, 14, 16]
USER_INFO = dict(padColorOff=0, padColorWhiteActive=16, padColorWhiteDimmed=32,
                 padColorsActive=PAL, padColorsDimmed=[v + 16 for v in PAL])

# Level meters A/B (firmware revision 5). djay sends the level of deck 1/2 as CC 65/66 on channel 3,
# scaled to 0..7 lit LEDs. The hardware continues to control the middle meters (C/D or master).
OUTPUTS = [dict(controlType="control", keyPath="turntable%d.monoMeter" % (1 + i), midiChannel=2,
                midiData=65 + i, midiMessageType=3, midiMinValue=0.0, midiMaxValue=7.0) for i in range(2)]

m = dict(USBID=(0x17CC << 16) | 0x1130, endpointName="Traktor Kontrol Z2",
         uuid="7A2C0D5E-5B1F-4E0A-9C1D-2F6B8E3A41A3" if CUEPOINT else "7A2C0D5E-5B1F-4E0A-9C1D-2F6B8E3A41A2",
         schemeVersion=1, version=10,
         audioConfiguration=dict(mixerMode=1, externalModeTurntableOutputChannels=[0, 2],
                                 inputTurntableChannelOffsets=[0, 2]),
         controls=C, outputs=OUTPUTS, userInfo=USER_INFO)
HERE = os.path.dirname(os.path.abspath(__file__))
if CUEPOINT:
    os.makedirs(os.path.join(HERE, "farbtest"), exist_ok=True)
    name = os.path.join(HERE, "farbtest", "Traktor Kontrol Z2 (CuePoint).djayMidiMapping")
else:
    name = os.path.join(HERE, "Traktor Kontrol Z2.djayMidiMapping")
plistlib.dump(m, open(name, "wb"), sort_keys=False)
print(os.path.basename(name), len(C), "assignments")
