# Wave Physics Sim

An interactive string of beads built with pygame. Pluck it with the mouse, drive one end with a sine wave, and watch waves travel, bounce off the ends, and settle into standing waves.

![Wave sim with the driver on, showing a sine wave along the string](wsim-ss.png)

## How it works

The string is a row of nodes. Every frame, each node is pulled toward the average height of its two neighbours (tension), and loses a little of its speed (damping). That one rule is enough to make waves travel along the string and reflect off the ends.

- **Fixed end:** tied to the middle line, so a wave comes back upside down.
- **Free end:** slides up and down, so a wave comes back the same way up.
- **Driver:** moves the left end up and down in a sine wave. At the right speed the waves going out and coming back line up into a standing wave.

## Running it

Needs Python 3 and pygame (works with `pygame-ce` too).

```
pip install pygame-ce
python main.py
```

## Controls

| Key | Action |
|-----|--------|
| Left mouse (hold and drag) | Pluck the string |
| Space | Pause / resume |
| R | Reset the string to flat |
| Up / Down | Increase / decrease tension |
| Left / Right | Decrease / increase damping |
| D | Turn the driver on the left end on / off |
| [ / ] | Slow down / speed up the driver |
| + / - | Add / remove nodes (2 to 300) |
| F | Switch the right end between fixed and free |

The HUD in the top left shows FPS, node count, tension, damping, driver speed, and whether the right end is fixed or free.

## Tips

- For standing waves: press D, set damping close to 0, then tap `[` or `]` until the pattern stops moving sideways and just bounces in place.
- Keep tension below 1, or the string blows up.
- Pause, drag the string into a shape, then unpause to let it go.
