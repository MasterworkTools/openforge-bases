# OpenForge Bases

OpenSCAD generators and batch scripts for 3D-printable [OpenForge](https://github.com/DevonJones/OpenForge) modular dungeon tile bases and risers (Apache-2.0).

## Quickstart

### Single base via OpenSCAD CLI or GUI

Install [OpenSCAD](https://openscad.org/downloads.html) (CLI `openscad` on `PATH`; `tests/run.py` targets 2021.01 or 2026 snapshots) and render any `bases-*.scad` or `risers_*.scad` file with `-D` overrides, or open the `.scad` file directly in the OpenSCAD Customizer:

```bash
openscad -o square-2x2-openlock-snap.stl \
  -D 'x=2' -D 'y=2' \
  -D 'SQUARE_BASIS="inch"' \
  -D 'LOCK="openlock"' \
  -D 'MAGNETS="snap_magnetic"' \
  -D 'TOPLESS="false"' \
  -D 'PRIORITY="lock"' \
  bases-square.scad
```

If you only need a custom base STL without installing OpenSCAD locally, you can also [generate an OpenForge base STL online](https://socialistic.ai/en/skill/openforge-bases-ffeb94?utm_source=github&utm_medium=readme&utm_campaign=20261204-3d-modeling-social-skills&utm_content=hyperlink).

### Batch generation (`bases.py`)

`bases.py` drives `openscad -D` across shape, connector, and magnet matrices and writes STLs under `plain/<shape>/<connection>/`.

- **Requirements:** Python 3 with [`sh`](https://pypi.org/project/sh/) and `openscad` on `PATH`.
- **Note on `main`:** The `_runme(...)` calls inside `generate_bases()` in `bases.py` are commented out by default. Uncomment the target generators you want (for example `generate_squares`, `generate_hexes`, `generate_curved_std`, or `generate_square_risers`) before running:

```bash
python3 bases.py
```

`bases.sh` is an older shell batch script targeting `bases.scad` and `convertSTL.rb`.

## Base entry files

| File | Tile family | Key geometry parameters |
|---|---|---|
| `bases-square.scad` | Square floors | `x`, `y`, `NOTCH` (`NOTCH_X`, `NOTCH_Y`), `CENTER`, `ELECTRONICS` |
| `bases-curved.scad` | Convex & large curved floors | `x`, `y`, `RADIAL_CONNECTORS`, `CURVED_MAGNETS`, `CURVED_LARGE` (`complete`, `a`, `b`, `c`, `ac`, `ax`, `cx`) |
| `bases-curved-inverted.scad` | Inverted curved floors | `x`, `cut`, `id_radial_connectors`, `CENTER` |
| `bases-curved-radial.scad` | Radial arc floors | `x`, `cut`, `angle` (`90`, `45`, `22.5`, `11.25`), `id_radial_connectors`, `od_radial_connectors`, `ID_MAGNETS`, `OD_MAGNETS` |
| `bases-diagonal.scad` | Diagonal floors | `x`, `y`, `DIAGONAL_BASIS`, `CENTER` |
| `bases-hallway.scad` | Hallway floors | `x`, `y`, `ELECTRONICS` |
| `bases-hex.scad` | Hex floors | `size`, `CENTER` (`MAGNETS` supports `magnetic`, `flex_magnetic`, `none`) |
| `bases-hex-corner.scad` | Hex corner floors | `ANGLE` (`60`, `120`, `240`, `300`), `CENTER` |
| `bases-portal.scad` | Portal bases | `x` (default `8`), `y` (default `2`), `HALF` (`right`, `left`, `none`) |
| `bases-square-wall.scad` | Separate-wall straight floors | `x`, `y`, `WALL_LOCKS` |
| `bases-square-corner.scad` | Separate-wall outer corners | `x`, `y`, `WALL_LOCKS` |
| `bases-square-internal_corner.scad` | Separate-wall internal corners | `x`, `y`, `NOTCH`, `CENTER`, `ELECTRONICS` |
| `bases-wall-primary.scad` | Standalone walls (plain & textured) | `TEXTURE` (Plain + 11 textured blanks), `SIZE` (`1x (IA)`–`4x (Q)`), `MIRROR_BA`, `DUAL` |
| `risers_square.scad` | Stackable square risers | `x`, `y`, `z` (half-square steps), `LOCK`, `SUPPORTS` |
| `risers_curved.scad` | Stackable curved risers | `x`, `y`, `z`, `LOCK`, `SUPPORTS` |
| `risers_walls.scad` | Stackable wall risers | `x`, `z`, `half`, `LOCK`, `SUPPORTS` |

## Switches & compatibility

| Variable | Values | Notes |
|---|---|---|
| `SQUARE_BASIS` (`DIAGONAL_BASIS` in `bases-diagonal.scad`) | `"inch"`, `"25mm"`, `"wyloch"`, `"drc"` | Grid unit: `25.4` mm (OpenLOCK/Dragonlock/Dungeonworks), `25` mm (Dwarven Forge/Hirstarts), `31.75` mm (Wyloch), `38.1` mm (Dragon's Rest). |
| `LOCK` | `"openlock"`, `"triplex"`, `"infinitylock"`, `"dragonlock"`, `"none"` | `dragonlock` and `infinitylock` require `"inch"` basis. OpenLOCK variants also take `TOPLESS` (`"true"`/`"false"`) and `SUPPORTS` (`"true"`/`"false"`). |
| `MAGNETS` | `"magnetic"`, `"flex_magnetic"`, `"snap_magnetic"`, `"none"` | `snap_magnetic` is OpenLOCK-only (`connectors.scad` asserts against `LOCK="dragonlock"` + `MAGNETS="snap_magnetic"`). |
| `MAGNET_HOLE` / `MAGNET_HEIGHT` | `6` / `2.6` (defaults, mm) | `MAGNET_HOLE=6` fits 5 mm buckyball or 5×3 mm disk magnets (`0` removes magnet pockets). `MAGNET_HEIGHT` sets the bottom insert slot for `snap_magnetic`. |
| `PRIORITY` | `"lock"`, `"magnets"` | Selects clip bay vs. magnet pocket when both compete on a side. |
| `HEIGHT` | `6` (default, mm) | Base height in mm (`bases-*.scad`). |

`bases-wall-primary.scad` also checks `missing_blanks` and stops with an explicit error for the 8 unmade facade/door/chimney texture-size pairs instead of exporting an untextured base.

## Utilities & tests

- **ASCII/binary STL conversion:** `ruby convertSTL.rb <file.stl>` converts between ASCII and binary STL (`*-binary.stl` / `*-ascii.stl`).
- **Regression suite:** `python3 tests/run.py` renders all `bases-*.scad`, `risers_*.scad`, and `tests/unit/*.scad` cases, validates `missing_blanks` and the `dragonlock`+`snap_magnetic` assert, and compares volume, bounding box, non-manifold edge counts, and warnings against `tests/golden.json`.

## License & contributing

- Code is licensed under the [Apache License 2.0](LICENSE).
- Contributions require copyright assignment per [CONTRIBUTORS.md](CONTRIBUTORS.md).
