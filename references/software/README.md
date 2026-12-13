# Saved software references

These PDFs are historical snapshots supplied with the cabinet design material, not
instructions already applied to the running cabinet.

| Reference | Contents | Relationship to Zanycade |
|---|---|---|
| [Runcommand — RetroPie Docs](Runcommand%20-%20RetroPie%20Docs.pdf) | Four pages; saved April 2021. Launch menu, emulator/video preferences, launch images, hooks and user menu. | Explains the installed lighting start/end hook mechanism. |
| [Shift Register: 74×595 — Wiring Pi](Shift%20Register_%2074x595%20_%20Wiring%20Pi.pdf) | Four pages; saved April 2021. Chaining, setup API, example circuit and binary counter. | Background for old shift-register experiments; not current PCA9685 configuration. |
| [The sr595 extension — Wiring Pi](The%20sr595%20extension%20_%20Wiring%20Pi.pdf) | One page; saved April 2021. CLI extension and write examples. | Historical GPIO-writing interface, not a passive inspection command. |

## Runcommand reference

The saved document defines on-start and on-end hook arguments as system, emulator,
full ROM path and full launch command (`$1` through `$4`). Hook files live under
`/opt/retropie/configs/all/`. It identifies `/dev/shm/runcommand.log` as the diagnostic
log and describes directing custom hook messages to stderr.

It also distinguishes system/ROM emulator preferences (`emulators.cfg`), video
preferences (`videomodes.cfg`) and launch-menu options (`runcommand.cfg`). User-menu
scripts use exit codes 0 for returning to the menu, 1 for aborting launch and 2 for
launching the game. These are the saved document's semantics, not a fresh runtime test.
See [DEPLOYMENT.md](../../docs/DEPLOYMENT.md) and [LED_CONTROLLER.md](../../docs/LED_CONTROLLER.md)
for inspected cabinet behavior. The current lighting hook forwards only three arguments
and leaves them unquoted.

## Shift-register reference

The saved C example uses `sr595Setup(pinBase, numPins, dataPin, clockPin, latchPin)`
and wiringPi numbering. It describes a chain of up to four eight-output chips per
instance, virtual output numbers beginning at `pinBase`, and whole-chain shifting on
writes. Its timing and electrical claims belong to that historical example; actual
chip variant, supply levels and interface compatibility need verification for a rebuild.

The CLI PDF shows `gpio -x sr595:base:pins ...` with write operations. These commands
operate outputs. Neither reference proves the cabinet currently uses shift registers.
The [prototype notes](../../lighting/prototypes/README.md) identify missing dependencies
and syntax problems in the supplied Python snippet.

## Missing document

The supplied `mouse-enable.pdf` is zero bytes. No procedure is available from it;
use the [verified trackball inventory](../../docs/HARDWARE.md#trackball) until a readable
copy is supplied.
