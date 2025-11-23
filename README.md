# FreactalTree

A small Python script that generates a fractal tree using an L-system and draws it with matplotlib.

## Overview

tree.py implements a simple L-system:
- Axiom: `X`
- Rules:
  - `X -> F+[[X]-X]-F[-FX]+X`
  - `F -> FF`
- Angle: 25°
- Iterations: 6
- Each `F` moves forward by a fixed length and draws a line. `+` and `-` rotate the current heading, `[` pushes the current position and heading to a stack, `]` pops them.

The script generates the final L-system string, interprets it as turtle-like drawing commands, plots the resulting points, saves `tree.png` and shows the plot.

## Requirements

- Python 3.7+
- numpy
- matplotlib

Install dependencies:

pip install numpy matplotlib

## Usage

Run the script:

python tree.py

After running it:
- A `tree.png` file will be created (dpi=300)
- A matplotlib window will open displaying the tree

## File: tree.py

Key variables near the top of the script:
- `w` — initial axiom (default `'X'`)
- `rules` — production rules (dict)
- `angle` — turning angle in degrees (default `25`)
- `length` — step length for `F` (default `1`)
- `n` — number of rule application iterations (default `6`)

You can edit these values directly in the file to change the shape of the tree.

## How it works (brief)

1. apply_rules() substitutes characters according to `rules`.
2. generate_axiom() runs the substitutions `n` times to produce the command string.
3. draw() interprets the command string, maintaining (x, y) coordinates, a heading angle, and a stack for branch state (`[` and `]`).
4. The script then plots the resulting polyline.

## Customization ideas

- Add CLI arguments (argparse) to change `n`, `angle`, `length`, and output filename without editing the script.
- Add color gradients or variable linewidth based on depth.
- Export vector output (SVG) instead of raster PNG.
- Add a random component to rules for more natural branches.

## Contributing

Feel free to open issues or submit changes. If you want, I can:
- add a README.md to the repo,
- convert tree.py to accept command-line options,
- create an example image in the repo.

## License

No license specified. Add a LICENSE file if you want to publish under an open-source license (e.g., MIT).