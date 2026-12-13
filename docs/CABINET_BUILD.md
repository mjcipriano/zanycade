# Cabinet construction and artwork

Zanycade is a four-player pedestal control panel with a separate monitor. The source
collection contains panel outlines, control locations, underside mounting references,
artwork experiments and a finished-looking artwork proof. It does not contain a complete
pedestal woodworking plan or a verified bill of materials.

- [Editable panel drawings and revision gallery](../design/control-panel/README.md)
- [Artwork and original design brief](../design/artwork/README.md)
- [Electronics and wiring references](../references/electronics/README.md)
- [Complete source index and checksums](../references/README.md)
- [Photographed assembly](../media/README.md)

## Scale and drawing selection

| Source | Declared page size | Intended use |
|---|---|---|
| All supplied panel SVGs | 48.266384 × 20.118334 in (about 1226.0 × 511.0 mm) | Editable geometry and design layers |
| `control panel-zanybots-v4.pdf` and `control panel-zanybots-layoutPrint.pdf` | 3475.18 × 1448.52 pt, about 48.2664 × 20.1183 in | Large-format layout exports |
| `4 PLAYER CP.pdf` | 3384 × 1440 pt = 47 × 20 in | Artwork proof |

These are **page dimensions**, not measured panel dimensions or guaranteed cut extents.
The SVG viewBox is `0 0 14479.915 6035.5001`: approximately 300 drawing units per inch.
Do not interpret those units as millimeters or convert them using an assumed screen DPI.
The artwork PDF and SVG page sizes differ; stretching either to fit the other would
change hole alignment and possibly the artwork's aspect ratio.

The v7 cuts-only Inkscape file is the most focused editable source supplied, but its
visible `bg` layer still includes an inspiration image. The generic SVG retains that
image and loses Inkscape layer metadata. Neither is a ready-to-run CNC job.
No source is confirmed as the exact revision used for every installed hole.

## Drawing layers

| Layer / feature | Meaning |
|---|---|
| `outline` | Outer panel boundary and an inner dashed reference in the Inkscape cuts-only drawing |
| `buttons-real` | Control circles, centers, trackball and joystick mounting geometry |
| `button-assignment` | Labels and shortcuts; separate from machining geometry |
| `cut-notes` | Historical drill and router notes in the fuller v4–v7 designs |
| `Electronics`, `inverted`, `underside-guide` | Component placement and underside views; check orientation before transferring holes |
| `bg`, character layers, Pacman layers, `Player Dividers` | Inspiration and artwork experiments, not cut paths |
| `Instructions` in v7 | Embedded encoder references, including material outside the page bounds |

Some layers are hidden by default, and some notes sit outside the page. A normal PNG
or PDF page export cannot substitute for inspecting the editable source. The original
brief says the **outer border** is the panel boundary and the inner border is for
underneath mounting; it requests bleed and separately selectable button labels.

## Historical cutting and routing notes

These are transcribed from `cut-notes`, not independently measured machining specifications.

| Feature | Recorded tool / size | Limitation |
|---|---|---|
| 24 mm buttons | 1-inch cut | Nominal button size and cut size differ; verify the actual mounting barrel. |
| 30 mm buttons | 1⅛-inch cut | 28.575 mm cut; do not substitute a 30 mm bore solely from the label. |
| Joysticks | 1-inch cut | Shaft clearance only; mounting recesses and bolt holes need separate checks. |
| Routing | ⅝-inch straight bit | Recess depth is not specified. |
| Bottom edge | ¼-inch roundover, about halfway down | Final depth depends on panel thickness and desired profile. |
| Side edge | 1/16-inch slot cutter, about halfway down | Note calls for checking plexiglass and T-molding overlap to set slot height. |

Panel thickness, material specification, recess depths, fastener schedule, T-molding
size, trackball opening specification and dimensional tolerances are not established
by these notes. The trackball's listed 3.94 × 3.94-inch product size is not its ball
diameter or a cutout specification.

## Preparing a replacement panel or print

1. Work on a copy of the selected Inkscape source. Keep its declared physical units
   and page size. Inspect hidden layers and off-page material.
2. Match the outline and control centers against the installed panel. Establish which
   side each view represents; the underside guides are not top-facing button maps.
3. For a cutting template, isolate the outer boundary and required hole/mounting geometry.
   Exclude inspiration art, labels, inner mounting references and duplicate views unless
   they are deliberately needed for that operation.
4. Confirm every diameter, recess depth and mounting pattern against the actual buttons,
   joysticks and trackball. Resolve the historical nominal-size/cut-size differences.
5. Print a proof at **100% / actual size**, without fit-to-page. Measure known distances
   on the paper and check control alignment before transferring it to material.
6. Align artwork to the verified outline and control centers. Preserve aspect ratio,
   retain bleed beyond the panel edge, and keep optional labels on a separate layer.
   The 47 × 20-inch artwork page cannot be assumed to match the larger SVG canvas.
7. Produce a fabrication-specific export only after scale, geometry, tool diameters,
   depths and stock thickness are established. Keep the original source unchanged.

## Electrical assembly references

The source images show multiple USB encoder variants and historical lighting approaches.
Use the [electronics comparison](../references/electronics/README.md) when identifying
connectors; connector labels are not Linux input indices. The installed lighting path
is the [PCA9685 controller](LED_CONTROLLER.md). Arduino and shift-register files are
historical prototypes, not replacement firmware or current wiring instructions.

For game builds and deployment, use [DEPLOYMENT.md](DEPLOYMENT.md); physical panel
construction and software packaging have separate requirements.
