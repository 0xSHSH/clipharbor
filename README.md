# ClipHarbor

**Linux screen recorder and local clip editor · ClipHarbor edition by Shanmukh Sharma**

Record a walkthrough, pull out a GIF for a bug report, or save a still for your README. Capture runs in a native C++/GTK interface with GStreamer. Clip Tools starts separately when you need FFmpeg.

[Download the Ubuntu preview](https://github.com/0xSHSH/clipharbor/releases/tag/v1.0.0-preview.1) · [Build checks](https://github.com/0xSHSH/clipharbor/actions/workflows/linux.yml) · [Report a bug](https://github.com/0xSHSH/clipharbor/issues)

| Recording console | Clip Tools |
|:---:|:---:|
| ![Record tab with source, audio, timer and screenshot controls](docs/console.png) | ![Clip Tools file, start, duration and export selectors](docs/tools.png) |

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

## Desktop shortcuts and troubleshooting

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

## Credits and licensing

Shanmukh Sharma developed the ClipHarbor edition, including the interface refresh, timed recording and Clip Tools. The recorder uses Wiki-Record by Mohit Sati. Its [original license](LICENSE) restricts commercial use and redistribution. The [MIT license for Clip Tools](LICENSE-tools) applies only to the separate new tool.
