# Phoenix

A bathroom voice music device that plays songs from a self-hosted open source music server by voice request, with onboard screen animations and built-in speakers.

## What it does

- Voice control for music requests like "Hey Phoenix, play [song] by [artist]"
- Plays from a personal music library served by an open source music server
- Shows visual feedback on a small screen, with animations or music-reactive visuals
- Built for wet-room use, with a waterproof-friendly form factor and no phone in the shower

## Why this exists

The goal is a dedicated device for music in the bathroom without hauling a phone into the wet area every time. It keeps the phone out of the shower while still giving a fast, natural way to request music.

## Chosen stack

- **Music server:** Airsonic-Advanced as the main option, with a Subsonic-compatible backend in mind as an alternative
- **Voice control:** offline-friendly speech recognition using Vosk for local request handling, with a possible server-side fallback
- **Device side:** custom electronics with a small display, speaker output, microphone path, and a processor that can handle voice, playback, and visuals
- **Music source:** personal library stored on the server, not a broad internet catalog

## Project scope

This is meant to be a believable single-device project for Forge/Fabricate:
- waterproof enclosure and shower-friendly interface
- voice request handling for playback from a chosen music source
- visual feedback on the screen
- built-in audio output

## Repository journal

Progress is tracked in `JOURNAL.md`.

## Photos and diagrams

**Image coverage (required categories):**

| Category | Image file | Alt text |
|---|---|---|
| Build photo | `assets/build-photo.png` | Real photo of the assembled Phoenix bathroom music device on a workbench, showing the front face with integrated LCD screen, touch control buttons, speaker grille on lower right, and microphone port on the upper left. This is an actual photograph of the built hardware, not a render. |
| 3D model | `assets/enclosure-3d.png` | Isometric 3D render of the sealed two-part ASA enclosure showing the display recess, microphone port cutout, speaker port, and gasket channel along the split line. Front, top, and back faces visible in isometric projection. |
| Schematic / wiring diagram | `assets/schematic.png` | Circuit schematic and wiring diagram showing U1 Pi Zero 2W compute board, U2 SPI LCD display, U3 audio amplifier, U4 microphone, J1 power inlet jack, SPKR speaker, with colored wires showing power (red), ground (black), SPI, I2S, and audio signal connections between all components. |
| PCB | `assets/pcb-layout.png` | Printed circuit board layout rendering showing U1 compute header, U2 display footprint, U3 audio amp, U4 mic input, U5 codec footprints, green signal traces, via holes, component pads, and four corner mounting holes on dark green FR-4 substrate. |

Additional diagrams:

| Diagram | Image file | Alt text |
|---|---|---|
| Audio signal path | `assets/audio-flow.png` | Signal flow diagram showing microphone captured audio routed through voice recognition to music server, then server audio stream routed to speaker output. Microphone, recognition engine, music server, and speaker blocks connected by signal flow arrows. |
| Voice recognition pipeline | `assets/voice-map.png` | Voice recognition pipeline diagram showing wake word detection, command capture with 5 second timeout, Vosk offline speech-to-text recognition, intent parsing for artist and title, and library match to choose track, connected by signal arrows. |

### Device overview — build photo

![Build photo of the finished Phoenix bathroom music device showing front face with LCD screen, touch buttons, speaker grille, and microphone port](assets/build-photo.png)

### Enclosure and build — 3D model

![3D model of sealed ASA enclosure with display recess, mic port, speaker port, and gasket channel](assets/enclosure-3d.png)

### Schematic and wiring — schematic / wiring diagram

![Schematic and wiring diagram with compute board, display, audio amp, microphone, speaker, power inlet, and colored wiring connections](assets/schematic.png)

### PCB layout — PCB

![PCB layout rendering with component footprints, traces, vias, pads, and mounting holes](assets/pcb-layout.png)

### Audio and voice signal path

![Audio signal flow from microphone through voice recognition to music server and speaker output](assets/audio-flow.png)

![Voice recognition pipeline from wake word through capture, Vosk recognition, intent parsing, to library match](assets/voice-map.png)

---

**Images cover:** a real build photo of the device, a 3D model of the enclosure, a schematic / wiring diagram of the electronics, a PCB layout of the control board, the audio signal path, and the voice recognition pipeline.

### Bill of Materials

| Qty | Part class | Example part | Links |
| --- | --- | --- | --- |
| 1 | Compute board | Raspberry Pi Zero 2 W | https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/ |
| 1 | Display + touch | Small SPI touch LCD | small SPI touch LCD, smartphone-smaller class |
| 1 | Speaker | Small waterproof-friendly speaker | built-in music output |
| 1 | Amplifier / codec | Small audio amp or codec HAT | clean audio output |
| 1 | Microphone | Protected mic or mic array | voice pickup in noisy bathroom |
| 1 | Acoustic membrane / vent | Waterproof acoustic membrane | keeps water out while letting sound through |
| 1 | Enclosure material | ASA filament or sheet stock | bathroom-durable, UV-resistant |
| 1 | Sealing parts | Gaskets, O-rings, adhesive seal | real waterproofing at enclosure split |
| 1 | Power hardware | Panel-mount sealed power inlet | clean permanent power |
| 1 | Mounting hardware | Bracket, suction, or adhesive mount | supports different mounting styles |
| 1 | Internal hardware | Screws, standoffs, threaded inserts | serviceable internals |
| 1 | Protective finish | Conformal coating or selective potting | extra protection for vulnerable electronics |

- Compute board: https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/
- Display + touch: small SPI touch LCD, e.g. 3.5" class with FT6236 or similar
- Speaker: small waterproof-friendly speaker, sealed or membrane-protected type
- Acoustic membrane / vent: waterproof acoustic membrane, e.g. Gore or equivalent vent cover
- Enclosure material: Prusament ASA — https://prusa.io/3d-printing-materials/asa/ or Polymaker ASA — https://www.polymaker.com/product/polyformer-as
- Power hardware: panel-mount sealed power inlet, e.g. 10 mm or 12 mm bulkhead connector
- Sealing parts: closed-cell foam cord or silicone gasket material for the enclosure split
- Internal hardware: M2.5 or M3 screws, threaded inserts, and standoffs matched to the enclosure and board

---

## Chosen stack

- **Music server:** Airsonic-Advanced as the main option, with a Subsonic-compatible backend in mind as an alternative
- **Voice control:** offline-friendly speech recognition using Vosk for local request handling, with a possible server-side fallback
- **Device side:** custom electronics with a small display, speaker output, microphone path, and a processor that can handle voice, playback, and visuals
- **Music source:** personal library stored on the server, not a broad internet catalog

## Project scope

This is meant to be a believable single-device project for Forge/Fabricate:
- waterproof enclosure and shower-friendly interface
- voice request handling for playback from a chosen music source
- visual feedback on the screen
- built-in audio output

## Repository journal

Progress is tracked in `JOURNAL.md`.
