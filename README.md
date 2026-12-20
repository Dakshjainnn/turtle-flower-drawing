# Turtle Flower Drawing

A flower drawn with Python's built-in `turtle` graphics module — filled petals, a stem and leaves, composed from reusable drawing functions.

## Running it

```bash
python flower.py
```

No dependencies beyond the standard library. `turtle` requires Tk, which ships with most CPython installations (on Debian/Ubuntu: `sudo apt install python3-tk`).

## How it works

The drawing is split into small, composable functions:

| Function | Draws |
|---|---|
| `draw_petal(t, radius, color)` | A single filled petal from two arcs |
| `draw_stem(t, length, width)` | The stem, with two leaves |

Petals are drawn in a loop, rotating the turtle's heading between each one, so changing the petal count or colour palette is a one-line edit.

## Tweaking

Adjust the petal radius, colours and petal count at the call site to generate different flowers.
