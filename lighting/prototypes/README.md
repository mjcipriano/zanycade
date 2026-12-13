# Historical lighting prototypes

These owner-supplied source files are separate from the [installed PCA9685 lighting controller](../../docs/LED_CONTROLLER.md).
There is no evidence here that an Arduino runs either sketch on the cabinet.
Files are preserved unchanged; [hashes and provenance](../../references/source-manifest.json).

| File | Hardware assumptions | Behavior |
|---|---|---|
| [ArcadeLED.ino](ArcadeLED.ino) | LED outputs 2/3; pull-up button inputs 22/23; serial 250000 baud | Both lamps share a repeating brightness ramp. Buttons are reported, not used to control the ramp. Received characters are echoed, followed by a 500 ms pause. |
| [ArcadeLEDv2.ino](ArcadeLEDv2.ino) | LED outputs 2/3/4; pull-up button inputs 22/23/24; `Throttle.h`; serial 250000 baud | Green/blue falling edges increment/decrement shared brightness. Third button is reported. Each received character is converted to an integer and multiplied by 28, followed by a 500 ms pause. |
| [shift-register-example.py](shift-register-example.py) | Unspecified GPIO module, data/clock/latch pins and setup | Formats a value as a minimum-width 16-bit binary string, shifts characters in order, then pulses latch. |

## Arduino build prerequisites

The target board/FQBN and Arduino core version are not supplied. Pin numbers 22–24
require a board that exposes them; PWM capability of outputs 2–4 depends on the board.
A Mega-class board is a possible candidate, not an established target.
The exact `Throttle.h` library and version are absent, so v2 is not reproducibly buildable
from this archive alone.

For a future isolated build, place each sketch in its own same-named sketch directory
(`ArcadeLED/ArcadeLED.ino` or `ArcadeLEDv2/ArcadeLEDv2.ino`), select the verified board/core,
and supply the original Throttle dependency for v2. Keeping both sketches in one Arduino
sketch directory would combine duplicate `setup()` / `loop()` definitions. Compile before
connecting hardware; flashing or running these files is not part of cabinet documentation setup.
No compile or hardware execution result is claimed.

## Source limitations

- v1 reverses its ramp after incrementing past 150, so it reaches 151. Serial output
  and delays affect timing; this is not a calibrated PWM animation clock.
- v2 clamps `lastval` to 0–254 **before** applying button changes. A falling edge can
  therefore pass −1 or 255 to `analogWrite` for that iteration. Behavior outside the
  intended range is board/core-dependent.
- v2 reads and handles one character at a time, clears the string immediately and has
  no framed multi-digit protocol. Newlines or other nonnumeric characters can become zero.
  A 500 ms pause per received character and continuous logging limit responsiveness.
- v2's third button has no brightness action. `pulseDir` is printed but never changed.
- The Python snippet starts with a C-style `//` line, uses Python 2 print syntax and
  omits GPIO imports, pin definitions and initialization. It is incomplete even as a
  Python 2 example. Values beyond 16 bits are not truncated by the formatting expression.

The [saved WiringPi references](../../references/software/README.md) explain the historical
74×595 path. They do not establish the current board wiring or justify substituting it
for the PCA9685 implementation.
