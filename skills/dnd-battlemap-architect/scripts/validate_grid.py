#!/usr/bin/env python3
"""Validator for D&D 5e ASCII battlemap grids.

Supports both compact (`##..#`) and space-separated (`# # . . #`) grids,
optional coordinate headers/row labels (single or multi-digit), and Markdown
files containing one or more fenced code blocks.
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from collections import deque
from pathlib import Path

WALL_CHARS = {"#"}
WALKABLE_CHARS = {".", "D", "X", "G", "$", "^", "*"}
NON_WALKABLE_PROPS = {"O", "~"}
ALLOWED_CHARS = WALL_CHARS | WALKABLE_CHARS | NON_WALKABLE_PROPS
ENTRANCE_CHARS = {"D", "X"}

_LABEL_RE = re.compile(r"^(?:[0-9]{1,2}|[A-Za-z])[:|]?$")
_FENCE_RE = re.compile(r"```[^\n]*\n(.*?)```", re.DOTALL)


def _is_header_line(tokens: list[str]) -> bool:
    """Return True if tokens look like column coordinate headers (e.g. 0 1 2 ... 15)."""
    if len(tokens) < 3:
        return False
    if all(t in ALLOWED_CHARS for t in tokens):
        return False
    return all(_LABEL_RE.match(t) for t in tokens)


def _tokenize_row(line: str) -> list[str]:
    """Parse a single grid row in either spaced or compact format."""
    stripped = line.strip()
    if not stripped:
        return []

    parts = stripped.split()

    # Strip leading row label (e.g. "0", "12", "A", "01:") when followed by grid cells
    if len(parts) >= 2 and _LABEL_RE.match(parts[0]) and parts[0] not in ALLOWED_CHARS:
        rest = parts[1:]
        if len(rest) == 1 and len(rest[0]) > 1:
            return list(rest[0])
        return rest

    # Compact row with no spaces (e.g. "####..D..####")
    if len(parts) == 1:
        return list(parts[0])

    # Space-separated row (e.g. "# # . . D . . # #")
    return parts


def extract_blocks(raw_text: str) -> list[str]:
    """Extract fenced code blocks if present; otherwise treat entire input as one block."""
    blocks = [match.group(1) for match in _FENCE_RE.finditer(raw_text)]
    if blocks:
        return blocks
    return [raw_text]


def parse_grid(raw_text: str) -> list[list[str]]:
    """Extract grid cells from raw ASCII text, stripping optional coordinate headers."""
    lines = [line.rstrip() for line in raw_text.splitlines() if line.strip()]
    if not lines:
        return []

    if _is_header_line(lines[0].split()):
        lines = lines[1:]

    grid: list[list[str]] = []
    for line in lines:
        row = _tokenize_row(line)
        if row:
            grid.append(row)
    return grid


def find_reachable(
    grid: list[list[str]], starts: list[tuple[int, int]]
) -> set[tuple[int, int]]:
    """BFS flood-fill over walkable tiles (4-directional movement)."""
    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set(starts)
    queue: deque[tuple[int, int]] = deque(starts)

    while queue:
        r, c = queue.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if grid[nr][nc] in WALKABLE_CHARS:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    return visited


def recommend_aspect_ratio(cols: int, rows: int) -> str:
    """Return reduced W:H aspect ratio for the given grid dimensions."""
    divisor = math.gcd(cols, rows)
    return f"{cols // divisor}:{rows // divisor}"


def validate(
    grid: list[list[str]], expected_size: tuple[int, int] | None = None
) -> list[str]:
    """Return a list of validation error messages (empty list means valid)."""
    errors: list[str] = []
    if not grid:
        return ["Grid is empty."]

    rows = len(grid)
    widths = {len(row) for row in grid}
    if len(widths) != 1:
        errors.append(f"Inconsistent row widths: {sorted(widths)}")
        return errors

    cols = len(grid[0])
    if expected_size is not None:
        exp_cols, exp_rows = expected_size
        if (cols, rows) != (exp_cols, exp_rows):
            errors.append(f"Expected size {exp_cols}x{exp_rows}, got {cols}x{rows}.")

    invalid: set[tuple[int, int, str]] = set()
    entrances: list[tuple[int, int]] = []
    walkable: set[tuple[int, int]] = set()

    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch not in ALLOWED_CHARS:
                invalid.add((r, c, ch))
            if ch in ENTRANCE_CHARS:
                entrances.append((r, c))
            if ch in WALKABLE_CHARS:
                walkable.add((r, c))

    if invalid:
        sample = ", ".join(f"{ch!r}@({c},{r})" for r, c, ch in sorted(invalid)[:10])
        errors.append(f"Invalid symbols found: {sample}")

    if not entrances:
        errors.append("No entrance or breach ('D' or 'X') found.")
        return errors

    # Verify each entrance opens onto at least one adjacent walkable tile
    for er, ec in entrances:
        neighbors = [
            (er + dr, ec + dc)
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
            if 0 <= er + dr < rows and 0 <= ec + dc < cols
        ]
        if not any(grid[nr][nc] in WALKABLE_CHARS for nr, nc in neighbors):
            errors.append(
                f"Blocked entrance '{grid[er][ec]}'@({ec},{er}) has no adjacent walkable tile."
            )

    reachable = find_reachable(grid, entrances)
    unreachable = walkable - reachable
    if unreachable:
        sample = ", ".join(f"({c},{r})" for r, c in sorted(unreachable)[:10])
        errors.append(
            f"Unreachable walkable tiles ({len(unreachable)} total): {sample}"
        )

    return errors


def parse_size(value: str) -> tuple[int, int]:
    parts = value.lower().split("x")
    if len(parts) != 2 or not all(p.isdigit() and int(p) > 0 for p in parts):
        raise argparse.ArgumentTypeError("Size must look like WxH, e.g. 16x12 or 25x20.")
    return int(parts[0]), int(parts[1])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate D&D 5e ASCII battlemap layouts (dimensions, legend, clearances, connectivity)."
    )
    parser.add_argument(
        "path",
        nargs="?",
        type=Path,
        help="Path to text/markdown file containing ASCII grid(s) (reads stdin if omitted).",
    )
    parser.add_argument(
        "--size",
        type=parse_size,
        default=None,
        help="Optional expected grid size as WxH (e.g. 16x12, 25x20).",
    )
    args = parser.parse_args()

    raw = args.path.read_text(encoding="utf-8") if args.path else sys.stdin.read()
    blocks = extract_blocks(raw)

    any_errors = False
    for idx, block in enumerate(blocks, start=1):
        prefix = f"[Grid {idx}/{len(blocks)}] " if len(blocks) > 1 else ""
        grid = parse_grid(block)
        errors = validate(grid, expected_size=args.size)
        if errors:
            any_errors = True
            print(f"{prefix}INVALID:")
            for err in errors:
                print(f"  - {err}")
        else:
            cols, rows = len(grid[0]), len(grid)
            ratio = recommend_aspect_ratio(cols, rows)
            print(
                f"{prefix}OK: {cols}x{rows} grid is valid and fully connected "
                f"(aspect ratio {ratio})."
            )

    return 1 if any_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
