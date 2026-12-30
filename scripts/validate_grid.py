#!/usr/bin/env python3
"""Validator for D&D 5e ASCII battlemap grids."""

from __future__ import annotations

import argparse
import sys
from collections import deque
from pathlib import Path

WALL_CHARS = {"#"}
WALKABLE_CHARS = {".", "D", "X", "G", "$", "^", "*"}
NON_WALKABLE_PROPS = {"O", "~", "E"}
ALLOWED_CHARS = WALL_CHARS | WALKABLE_CHARS | NON_WALKABLE_PROPS
ENTRANCE_CHARS = {"D", "X"}


def parse_grid(raw_text: str) -> list[list[str]]:
    """Extract the grid cells, stripping optional coordinate headers."""
    lines = [line.rstrip() for line in raw_text.splitlines() if line.strip()]
    if not lines:
        return []

    # Drop leading column header line (e.g., "0 1 2 3 ... A B C")
    first_tokens = lines[0].split()
    if len(first_tokens) > 2 and all(len(t) == 1 and t.isalnum() for t in first_tokens):
        lines = lines[1:]

    grid: list[list[str]] = []
    for line in lines:
        tokens = line.split()
        # Drop leading row label (e.g., "0", "1", "A", "B") if followed by grid chars
        if (
            len(tokens) > 2
            and len(tokens[0]) == 1
            and tokens[0].isalnum()
            and all(t in ALLOWED_CHARS for t in tokens[1:])
        ):
            tokens = tokens[1:]
        grid.append(tokens)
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


def validate(grid: list[list[str]], expected_size: tuple[int, int] | None = None) -> list[str]:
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
    if len(parts) != 2 or not all(p.isdigit() for p in parts):
        raise argparse.ArgumentTypeError("Size must look like WxH, e.g. 25x20.")
    return int(parts[0]), int(parts[1])


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate ASCII battlemap layout connectivity and legend."
    )
    parser.add_argument(
        "path",
        nargs="?",
        type=Path,
        help="Path to text/markdown file containing an ASCII grid (reads stdin if omitted).",
    )
    parser.add_argument(
        "--size",
        type=parse_size,
        default=None,
        help="Optional expected grid size as WxH (e.g. 25x20).",
    )
    args = parser.parse_args()

    raw = args.path.read_text(encoding="utf-8") if args.path else sys.stdin.read()
    grid = parse_grid(raw)
    errors = validate(grid, expected_size=args.size)

    if errors:
        print("INVALID:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"OK: {len(grid[0])}x{len(grid)} grid is valid and fully connected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
