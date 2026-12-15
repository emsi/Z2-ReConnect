# Z2 controls in djay (iPad, 4 decks, internal mixing in djay)

Control assignments for the djay mapping (version 10). All controls use MIDI channel 1 unless indicated otherwise.
Version 10 requires firmware **0.9.0 Beta 5 or later** (for CUE MIX, see below) and **djay 6**.
Pre-Trigger, Pre-Align, sections (TrackSense), Crossfader FX and Filter FX first appeared in this version of djay. The numbers match the table in [`firmware/README.md`](../firmware/README.md).

## Audio settings in djay (required for DVS)
| Setting | Value |
|---|---|
| Mixer mode | Internal |
| Output | Traktor Kontrol Z2 ch 1-2 |
| Headphones | Traktor Kontrol Z2 ch 3-4 |
| DVS input deck 1 | Traktor Kontrol Z2 ch 3-4 |
| DVS input deck 2 | Traktor Kontrol Z2 ch 5-6 |

Both TRAKTOR buttons at the top of the mixer (A and B) must be on and lit orange. Then switch on DVS
with REL / INTL.

## Mixer
| Control | Sends | djay function | With SHIFT |
|---|---|---|---|
| Gain A / B | CC 28 / 105 | Deck 1 / 2: Gain | |
| Hi A / B | CC 29 / 106 | Deck 1 / 2: High EQ | |
| Mid A / B | CC 30 / 107 | Deck 1 / 2: Mid EQ | |
| Low A / B | CC 31 / 108 | Deck 1 / 2: Low EQ | |
| Filter A / B | CC 102 / 109 | Deck 1 / 2: Filter | |
| Linefader A / B | CC 112 / 113 | Deck 1 / 2: Volume | |
| Deck C Vol / Deck D Vol | CC 110 / 111 | Deck 3 / 4: Volume | |
| Crossfader | CC 114 | Crossfader | |
| XF Curve | CC 115 | Crossfader curve | |
| XF-Reverse | Note 83 | Toggle hamster switch | |
| CUE A / B | Note 46 / 47 | Deck 1 / 2: Monitor in headphones | Deck 3 / 4: Monitor in headphones |
| Headphones | CC 22 | Unmapped (controlled by the Z2) | |
| Cue Mix | CC 23 | djay's headphone mix (Cue / Master) | |
| Master | CC 24 | Unmapped (controlled by the Z2) | |
| Booth | CC 25 | Unmapped (controlled by the Z2) | |
| Mic/Aux Vol | CC 20 | Microphone volume | |
| Mic/Aux Tone | CC 21 | Microphone echo duration | |
| MIC | Note 52 | Microphone on/off | |
| TRAKTOR A / B | Note 36 / 37 | Unmapped (hardware input selection) | |

## Library and general controls
| Control | Sends | djay function | With SHIFT |
|---|---|---|---|
| SHIFT | Note 68 | Modifier | |
| Turn BROWSE | CC 16 (rel.) | Scroll through tracks (normal direction) | Scroll through sources |
| Press BROWSE | Note 43 | Switch between sources and tracks | Go back |
| LOAD A / B | Note 44 / 45 | Load track on deck 1 / 2 | Load on deck 3 / 4 |
| SNAP | Note 38 | Show/hide library | Automix on/off |
| SETTINGS | Note 39 | Switch views | Crossfader FX: Transition Now |
| QUANT | Note 40 | Quantize on/off | Crossfader FX on/off |

## Deck controls
| Control | Sends | djay function | With SHIFT |
|---|---|---|---|
| REL/INTL A / B | Note 48 / 49 | Deck 1 / 2: DVS on/off (control mode) | Next Filter FX |
| SYNC A / B | Note 50 / 51 | Deck 1 / 2: Sync | Sync-Master |
| FLUX A / B | Note 66 / 75 | Deck 1 / 2: Hold FLUX for the Pre-Trigger layer (lit while held) | Slip mode |
| Turn LOOP A / B | CC 17 / 18 (rel.) | Deck 1 / 2: Loop length | Move loop |
| Press LOOP A / B | Note 58 / 81 | Deck 1 / 2: Auto-Loop on/off | Reloop |

## Effects
| Control | Sends | djay function | With SHIFT |
|---|---|---|---|
| A-FX1 / A-FX2 | Note 54 / 55 | Deck 1: FX 1 / FX 2 on/off | |
| B-FX1 / B-FX2 | Note 77 / 78 | Deck 2: FX 1 / FX 2 on/off | |
| FX Dry/Wet left / right | CC 26 / 103 | Deck 1 / 2: FX 1 Wet/Dry | |
| FX Parameter left / right | CC 27 / 104 | Deck 1 / 2: FX 1 Parameter | |
| FX1 ON / FX2 ON | Note 53 / 76 | Deck 1 / 2: Echo Out | |

## Pads and layers
| Control | Sends | Function |
|---|---|---|
| DECK A / DECK B | Note 61 / 69 | Layer button 1 (handled by the firmware) |
| DECK C / DECK D | Note 60 / 70 | Layer button 2 (handled by the firmware) |
| Left pads | Note 62–65 | |
| Right pads | Note 71–74 | |

| Layer | DECK A/B | DECK C/D | Pads 1–4 | FLUX held | With SHIFT |
|---|---|---|---|---|---|
| 1 | Off | Off | Cue points 1–4 (channel 1) | Pre-Trigger Cue 1–4 | Delete cue |
| 2 | On | Off | Cue points 5–8 (channel 4) | Pre-Trigger Cue 5–8 | Delete cue |
| 3 | Off | On | Neural Mix on/off: Vocals, Melody, Bass, Drums (channel 5) | Pre-trigger the same stem | Solo stem |
| 4 | On | On | Previous section, next section, Phrase Sync, loop the section (channel 6) | Pre-Align Cue 1–4 | Beat Jump 1 phrase back / forward, Magic Cue Points on/off, pre-trigger Play/Pause |

The firmware switches layers. The pad colours are blue for layer 1, purple for 2, yellow for 3 and white for 4.

**Holding FLUX** activates a second set of pad assignments for that deck (djay modifier 4 for deck 1, 5 for deck 2).
Use it like SHIFT. Hold FLUX, press a pad, then release FLUX. The pads return to their normal cue functions.
Pre-Trigger schedules the action for the end of the current section. Pre-Align aligns it with the phrase
(TrackSense in djay 6). The pads continue to show cue colours. SHIFT works independently of FLUX.

The Z2 controls **Headphones, Master and Booth** directly. Through version 8, these knobs also controlled djay's
levels, so each adjustment took effect twice (at 12 o'clock, djay was already at maximum). Since version 9,
these controls have been unmapped. The controls in djay stay where you set them.

**Cue Mix** controls djay's headphone mix as of version 10. This requires firmware Beta 5 or later. When at least
one TRAKTOR button is on (DVS), the Z2 outputs only djay's headphone signal without adding the master mix.
djay then has full control of the headphone mix, including the “Auto Select” pre-cueing option. When both
TRAKTOR buttons are off (real vinyl), the Z2 mixes cue and master as it did with the factory firmware.
With older firmware (Beta 2 to 4), use mapping version 9 to avoid hearing the master twice in the headphones.

**Are the LEDs flashing orange or all lit orange?** NI's Controller Editor is also controlling the LEDs.
This only happens if NI's Z2 software is installed on the same computer. Select the template from
[`controller-editor/`](controller-editor/) in Controller Editor. Assign the mapping to “Traktor Kontrol Z2”
and leave “Traktor Kontrol Z2 MIDI” unmapped.
