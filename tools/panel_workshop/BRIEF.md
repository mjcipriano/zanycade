# Icons for an LED panel: how to draw them

A family's arcade cabinet has an LED panel of 96x16 lamps above its screen. While somebody browses the games it shows the name, and beside it a small picture of the game. You draw these pictures by hand, as text, one letter per lamp. Look at the finished ones first: `style.png` (made with `tools/panel_icons.py style.png`); that is the quality wanted.

## What to draw

Each sheet shows 20 games: number, name, a real picture of the game being played. For **every number** draw **one** thing that says "this is that game":

1. the hero or best-known character, as he looks in the picture (or as you know him from this game): his colours, hat, hair, weapon; **a big head or the bust is better than a whole tiny body**; a whole body only for simple figures
2. else the vehicle or ship of the player, the monster, the animal
3. else the thing the game is about (a die, a burger, a mahjong tile, a pinball table, a bat and ball)

Never letters, scores, scenery or the whole screen. Two games on your sheets should not get the same drawing unless they are the same series.

## How

- **At most 16 rows, 8 to 18 columns** (20 at the very most). Use the height: 13 to 16 rows unless the thing is flat (a car, a submarine).
- Letters are colours, `.` is dark: w white, r red, o orange, y yellow, g green, m dark green, c cyan, l light blue, b blue, v violet, p pink, n brown, t tan, s skin, a light grey, d dark grey, e dark red, k almost black (for eyes, mouths and outlines **inside** the figure; on the black panel it is invisible at the edge).
- The panel is black. **Strong, bright areas, clear outline by contrast**, few colours (3 to 6), no shading with single lamps, no dithering. Eyes make a face: two white lamps with a dark one beside each, or dark ones on skin.
- It is seen from three metres away. Simple and bold beats detailed.
- A figure seen from the side looks to the **right**.
- Symmetrical things (faces from the front, ships from above, monsters): begin with `#12|` and draw only the **left half**; the right half is its mirror image. That saves work and looks better.

## The form

```
#231
....rrrrr...
...rrrrrrrr.
(more rows)
#375|
..rrrr
.rrwwr
(left half, more rows)
#692 =golf
```

`#NUMBER` or `#NUMBER|`, then the rows, nothing else: no names, no comments, no blank rows inside. Every row of a whole drawing should be equally long.

`#NUMBER =name` takes a ready-made icon; only for plain sports and games without any character of their own, and at most 3 on a sheet of 20. Ready-made: baseball soccer basketball football golf tennis bowling hockey ski pinball cards horse puzzle blocks bricks maze car motorbike.

## Work in this order, for each of your sheets

1. Look at the sheet (Read the png).
2. Write **all 20** drawings of that sheet into your file (one file for each sheet, named as you are told).
3. `python3 chk.py draw/FILE.txt draw/FILE.png`, mend what it reports, and look at the png **once**. Redraw what cannot be recognised or looks poor, check again, go on with the next sheet.

Write nothing else anywhere, change no other files, use no network. At the end answer with one line: how many drawings, and which numbers you are unhappy with.
