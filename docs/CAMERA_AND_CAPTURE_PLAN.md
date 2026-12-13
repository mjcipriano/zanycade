# Camera and capture plan

## Existing capability

No USB camera/capture card was found on the cabinet or this development host. Pi video10–16 are codec/ISP nodes, not optical cameras. The host has USB 3 capacity and FFmpeg. Another nearby capture computer was mentioned by the owner but has not been inventoried; proximity, USB controllers and cable routing remain open.

A software **DispmanX screenshot succeeded** on the current legacy Pi graphics stack and showed EmulationStation. It requires no package installation or cabinet file writes. The private evidence image is a 640×360 sample; do not present it as external HDMI or camera evidence. The public diagnostic wrapper supports this legacy snapshot operation. Modern KMS systems need a different path; [raspi2png's upstream notice](https://github.com/AndrewFromMelbourne/raspi2png) explains the DispmanX limitation. High-rate polling has not been profiled; start with sparse screenshots.

Pocket Heist's capture flag is useful for local rendered regression scenes but changes the game flow and exits; it is not passive capture. A future Godot screenshot endpoint can capture the game viewport. Neither proves monitor signal integrity or physical LEDs.

## Proposed connections

```mermaid
flowchart LR
  Pi[Pi HDMI] --> Capture[HDMI capture with loop-through]
  Capture --> Monitor[Cabinet monitor]
  Capture --> Host[Nearby Linux capture host]
  Panel[Button panel] --> Camera[Fixed overhead UVC camera]
  Camera --> Host
  Audio[Analog cabinet audio] --> AudioIn[Audio capture input]
  AudioIn --> Host
  Host --> Evidence[Timestamped frames, video and test evidence]
```

An alternative is a powered HDMI splitter with EDID management feeding both monitor and capture input. Preserve 1080p60 and verify cold-boot/monitor-off EDID behavior. Test both RGB color range and aspect ratio with a chart; the cabinet currently reports DVI mode. Keep the Pi-to-monitor path independent of video preview software latency.

## Specific purchase shortlist

| Item | Recommendation and tradeoff |
|---|---|
| Reliable screen capture | **Magewell USB Capture HDMI Plus**: Linux V4L2/ALSA support and HDMI loop-through. Prefer when reliability and integrated passthrough outweigh acquisition cost. [Manufacturer specifications](https://www.magewell.com/tech-specs/usb-capture-hdmi-plus). |
| Alternative screen capture | **Magewell USB Capture HDMI Gen 2** plus a powered 1×2 splitter: Linux support and 1080p60 capture, but separate splitter/power/cables. [Specifications](https://www.magewell.com/tech-specs/usb-capture-hdmi-gen-2). |
| Lower-cost candidate | **Elgato Cam Link 4K** plus splitter: manufacturer documents UVC and 1080p60. Linux operation is a test-before-commit candidate, not an official Linux compatibility promise. [Manufacturer comparison](https://help.elgato.com/hc/en-us/articles/360059486691-Cam-Link-Product-Lineup-Comparison). |
| Panel camera candidate | **Arducam B0485 IMX258 USB 3 camera**, with documented manual exposure, white balance and focus controls. Select the lens/mount after measuring the panel; confirm actual Linux V4L2 controls and modes with the exact SKU. [Manufacturer datasheet](https://cdn.arducam.com/downloads/datasheet/B0485_IMX258_USB3.0_Camera_Module_Datasheet.pdf). |
| Lower-resolution panel candidate | **Arducam B0490 IMX462 USB camera**, with documented manual exposure/white balance controls. Evaluate coverage and color rendition on real LEDs. [Manufacturer datasheet](https://www.arducam.com/downloads/datasheet/B0490_1080P_IMX462_USB_Camera_Datasheet.pdf). |

No purchase was made. Obtain current quotes before ordering; these are compatibility-based candidates, not verified current prices. For planning only, allow roughly $350–500 for reliable capture, $80–200 for camera/lens, and $50–150 for mount/cables/splitter if required; these are budget allowances, not vendor offers. A lower-cost UVC setup may be adequate after a returnable trial. Avoid buying a generic “4K” dongle based on input resolution: verify its actual 1080p frame rate, UVC formats and sustained dual-device operation.

## Optical calibration

Measure panel width W and camera distance D: horizontal field of view must exceed `2*atan(W/(2*D))` plus margin. Mount rigidly and include Start buttons and front-facing Select controls; one overhead view may not see the vertical front face. An angled view or a second panel camera may be necessary. Do not promise complete 30-button coverage until a photo confirms visibility.

Disable auto exposure, gain, white balance and autofocus where available. Use diffuse stable ambient light, avoid highlights, fix button ROIs, and record per-button off/full/dim references under approved lighting tests. Require enough pixels per button for an unclipped interior region. RGB versus fixed lamp colors must be established before specifying color tests.

The configured PWM frequency is 60 Hz, with actual oscillator timing unmeasured. Start exposure experiments near 1/60 or 1/30 second to average PWM periods; real frequency error, rolling shutter and camera cadence can still create banding/beats. Short exposures help animation timing but alias PWM. Use multi-frame measurements, exposure sweeps and hysteresis; distinguish intentional flashing from PWM artifacts. Thirty fps may detect slow effects, while 60+ fps is preferable for timing. Very fast pulses require higher-rate/triggered hardware. Camera brightness is relative, not a calibrated photometer reading.

## Capture software and synchronization

Use one FFmpeg/V4L2 recorder per source with explicit formats/frame rates, bounded buffering and device identifiers stable across reboot. Keep the sources on separate USB root controllers when possible; inspect actual bandwidth, especially uncompressed 1080p60. MJPEG reduces USB load but adds decode latency/artifacts. Perform OpenCV ROI intensity/color analysis on the capture host.

Timestamp frames and input commands with one host monotonic clock, retain device PTS and dropped-frame counters, and preserve both raw recordings. Two ordinary UVC cameras are not hardware synchronized. Measure relative latency/jitter with a visual event observable in both views (panel camera briefly including the screen, or a future shared test indicator). Use an uncertainty window in comparisons instead of asserting simultaneous frames. [FFmpeg device documentation](https://ffmpeg.org/ffmpeg-devices.html) describes device formats and timestamp options.

The cabinet currently plays through analog card 1. Capture that signal separately if sound matters; HDMI capture audio can be silent even when cabinet speakers work. Benchmark capture latency and return-to-menu visibility before automating pass/fail decisions.

## Placement evidence from owner photos (2026-12-13)

The cabinet sits beside a bright window, with a reflective clear control-panel
surface. Speakers and decorative objects can obstruct an oblique camera view.
Prefer a measured overhead view covering all four stations, and a separate view
or wider framing for front-face Select controls. Lock exposure and white balance;
qualify daylight changes, glare and saturated lamp centers before choosing
brightness thresholds. Photographs establish these constraints but supply no
physical dimensions or camera calibration.

Photo evidence: [reviewed gallery and provenance](../media/README.md).
