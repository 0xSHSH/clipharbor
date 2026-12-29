<p align="center"><img src="docs/harbor.png" width="100%" alt="ClipHarbor · Linux screen recorder · Record your screen. Keep the best part."></p>

<p align="center"><b>ClipHarbor by <a href="https://github.com/0xSHSH">Shanmukh Sharma</a></b><br>
Capture a Linux desktop, narrate a walkthrough and turn the useful seconds into a clip or GIF.</p>

<p align="center">
<a href="https://github.com/0xSHSH/clipharbor/releases/download/v1.0.0-preview.3/clipharbor-amd64.deb"><b>Download for Ubuntu 24.04 · x86-64</b></a> &nbsp; · &nbsp;
<a href="https://github.com/0xSHSH/clipharbor/releases/tag/v1.0.0-preview.3">Preview 3 &amp; checksums</a> &nbsp; · &nbsp;
<a href="https://github.com/0xSHSH/clipharbor/releases/download/v1.0.0-preview.3/ClipHarbor-Source.zip">Source ZIP</a>
</p>

<p align="center">
<a href="https://github.com/0xSHSH/clipharbor/actions/workflows/linux.yml"><img alt="Linux build and capture tests" src="https://github.com/0xSHSH/clipharbor/actions/workflows/linux.yml/badge.svg?branch=main"></a>
</p>

## From desktop to demo

Record the full display or draw a region around one window. Keep your original MP4 and export a second file locally. The native C++17 recorder uses GTK 3 and GStreamer. Clip Tools starts separately when you need FFmpeg.

| Recording console | Clip Tools |
|:---:|:---:|
| ![Record tab with source, audio, timer and screenshot controls](docs/console.png) | ![Clip Tools file, start, duration and export selectors](docs/tools.png) |

### Try a five-second bug report

1. Select **Region** and frame the control that misbehaves. Leave both audio sources off.
2. Set **Auto-stop** to 30 seconds. Start recording and reproduce the issue.
3. Open the saved file in **Clip tools**. If the problem appears at 14 seconds, set **Start** to 12 and **Length** to 5.
4. Choose **GIF** and **Export a copy**. Preview the loop for private details before attaching it to your issue.

| What you’re making | Capture settings | Export |
|---|---|---|
| A narrated lesson | Microphone, webcam, Smart Zoom and click sounds | Trim MP4 |
| A product teaser | Custom region, border and padding | Mute MP4 |
| A documentation cover | Frame the screen and capture a still | Screenshot or Poster PNG |
| A voice note from a demo | Microphone on, system audio off | Audio only |

## Install

For Ubuntu 24.04 on x86-64, download the DEB and SHA256SUMS from the same release. From the download directory run

```bash
grep ' clipharbor-amd64.deb$' SHA256SUMS | sha256sum -c -
sudo apt install ./clipharbor-amd64.deb
clipharbor --show
```

For a per-user build on Debian-based desktops, extract the source ZIP and open a terminal inside the project. The installer may request sudo to install missing system dependencies.

```bash
bash install.sh --user
~/.local/bin/clipharbor --show
```

Use `bash uninstall.sh --user` for this install or `sudo apt remove clipharbor` for the DEB.

## Make a recording

1. In **Record**, choose a display or select a custom region. Check the destination at the bottom. Close sensitive windows and silence notifications before sharing your desktop.
2. Switch on microphone, system audio, or both. Make a short test recording before a long session.
3. In **Camera**, position the overlay and choose a rectangle, circle, oval, rounded rectangle, diamond, hexagon, star or heart. Use **Design** to adjust borders and padding.
4. Try Smart Zoom and click sounds for tutorials. For a slower machine, start with a smaller region, lower frame rate and no webcam or zoom.
5. Choose **Auto-stop** for timed sessions from 30 seconds to an hour, or leave it off. Start, pause as needed and stop. Wait for the file to finish saving before closing the app.
6. Check **Recent** for captures. For a still image, use Screenshot or Screenshot region. Filenames include fractional seconds to reduce collisions.

## Export a highlight

Open **Clip tools**, select a saved recording and enter start and length in seconds. For example, start 12 and length 5 selects seconds 12–17. Export creates a new file and rejects existing destinations.

| Output | Use |
|---|---|
| Trim MP4 | A short H.264 clip with audio when available |
| Mute MP4 | Remove the soundtrack before sharing |
| GIF | A looping 12 fps demo up to 720 px wide |
| Audio only | An AAC track in M4A from a recording with sound |
| Poster PNG | One still at the chosen start time |

## Desktop shortcuts

Bind these commands in your desktop keyboard settings. Run them in the same logged-in session as the recorder.

```bash
clipharbor --show
clipharbor --start
clipharbor --pause-toggle
clipharbor --stop
clipharbor --screenshot
clipharbor --screenshot-region
clipharbor --quit
```

## Troubleshooting

- **Wayland** needs PipeWire, xdg-desktop-portal and the matching desktop backend. Approve the screen picker. Global pointer tracking and region selection may differ from X11.
- **Silent audio** — check `pactl info` and `pactl list short sources`. Check the selected microphone and monitor source.
- **Missing encoder** — check `gst-inspect-1.0 x264enc` and `gst-inspect-1.0 h264parse`. Install the GStreamer ugly and bad plugin sets respectively.
- **Export failed** — check free space, FFmpeg availability and that the start time falls inside the recording.

## Development and verification

See the dependency list in [install.sh](install.sh). With those packages available, run

```bash
cmake -S . -B build
cmake --build build -j2
python3 -m unittest test_clips
./build/clipharbor --show
```

[Linux CI](.github/workflows/linux.yml) stages the app on Ubuntu 24.04, starts it under virtual X11, takes a screenshot, records and decodes an MP4, checks five export modes with synthetic video and audio, then packages the build. Physical microphones, webcams, Wayland sessions and low-end performance still need device testing.

## Licensing

[Recorder terms](LICENSE) · [Clip Tools license](LICENSE-tools)

<p align="center"><img src="data/clipharbor.svg" width="68" alt="ClipHarbor wave icon"><br>
<b>ClipHarbor by Shanmukh Sharma</b><br>
<a href="https://github.com/0xSHSH/clipharbor/issues/new">Report an issue</a> · Include your distro, desktop, session type and steps to reproduce.
</p>


---

If you found this repository useful, you can support [Shanmukh Sharma’s open-source work](https://buymeacoffee.com/shanmukhsharma).

[![Buy me a coffee](https://img.shields.io/badge/Buy_me_a_coffee-FFDD00?style=flat-square&logo=buymeacoffee&logoColor=000000)](https://buymeacoffee.com/shanmukhsharma)
