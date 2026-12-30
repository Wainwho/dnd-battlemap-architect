---
name: dnd-battlemap-architect
description: >-
  Use when designing or generating top-down 90-degree tactical battlemaps for
  D&D 5e or VTT platforms (Foundry, Roll20, Owlbear Rodeo) — dungeons, interiors,
  ruins, towers, caverns, river crossings, and outdoor encounter clearings. Not
  for world or region maps, hex crawls, character portraits, tokens, item icons,
  or isometric/3D perspective illustrations.
license: MIT
compatibility: Works in any Agent Skills runtime; optional Python 3.9+ for scripts/validate_grid.py.
metadata:
  author: Wainwho
  version: "1.0.0"
  repository: https://github.com/Wainwho/dnd-battlemap-architect
---

# D&D 5e Battlemap Architect

Design playable, tactically readable, logically grounded D&D 5e combat maps in **strictly two stages**. Core principle: **layout before rendering** — never generate the final image or output the final rendering prompt before the user explicitly approves a layout structure.

## HARD GATE — Mandatory First Response (Do Not Skip)

On every new battlemap request — even if the prompt is hyper-detailed, includes exact dimensions, or says "draw / generate / нарисуй" — **turn 1 MUST contain Stage 1 ONLY (4 layout variants)**.

- **FORBIDDEN on turn 1:** Calling any image-generation tool for the final map, outputting the final English rendering prompt, or skipping the 4 ASCII layouts.
- **REQUIRED on turn 1:**
  1. Confirm grid size (default `16x12`, or custom if specified), scale (`1 square = 5 ft`), and grid mode (`no grid` by default for VTT, or `square grid` / `hex grid` when requested).
  2. Present **4 structurally distinct ASCII layout variants** with a unified legend and key objects list.
  3. End with the exact question: *"Which layout variant do you approve (1–4), and what edits should I apply before rendering?"*
- **ONLY proceed to Stage 2** after the user explicitly selects a variant (e.g., "Variant 2", "3 вариант", "go with 1") OR explicitly overrides the gate (e.g., "skip layouts, generate now").

| Rationalization to Reject | Reality |
| --- | --- |
| "The user gave exact dimensions and props, so layout is already decided." | Prop lists do not resolve choke points, sightlines, or flanking geometry. Run Stage 1. |
| "The user said 'draw it now' / 'нарисуй'." | A normal generation request is not a gate override; only an explicit request to skip layouts overrides Stage 1. |
| "I'll include the final prompt below the 4 variants to save a turn." | Violates the hard gate and tempts premature rendering before edits. Stop after Stage 1. |

## When to Use

- Tactical combat battlemaps for D&D 5e and VTT (Foundry VTT, Roll20, Owlbear Rodeo).
- Interiors, dungeons, vaults, ruins, towers, caverns, bridges, river crossings, and outdoor encounter clearings.
- Scenes requiring strict 90° orthographic geometry, readable cover, clean prop collision, and VTT-ready framing.

**Do NOT use for:** world/continent maps, overland hex crawls, character portraits, tokens, item icons, isometric/3D perspective illustrations, or procedural dungeon code generators.

## Core Workflow

### Stage 1: Four Layout Variants

1. Lock grid dimensions, scale (`1 square = 5 ft`), and grid mode (`no grid` by default).
2. Propose **4 structurally distinct variants**:
   - **Variant 1 — Classic / Tactical:** clear front line, balanced symmetry or focal axis.
   - **Variant 2 — Asymmetric / Flanking:** choke points, bypass corridors, secondary routes.
   - **Variant 3 — Multi-level / Hazard:** cliffs, water, pits, breaches, tunnels, elevation shifts.
   - **Variant 4 — Compact / Dense:** barricades, pillars, tight control zones, ambush pockets.
3. For each variant, provide:
   - Name and tactical premise (1–2 sentences).
   - Compact ASCII grid using this exact unified legend:
     - `#` — wall / bedrock / solid obstacle
     - `.` — clear floor / walkable terrain
     - `D` — entrance / gate / door
     - `X` — breach / collapse / rubble passage
     - `G` — barred gate / vault / alcove
     - `$` — treasure / supplies / loot
     - `O` — cover / pillar / statue / prop
     - `^` — elevation / stairs / dais
     - `~` — water / chasm / hazard
     - `*` — light source
   - Key objects list.
4. *(Optional validation)* When shell access and Python 3.9+ are available, verify ASCII grids for exact dimensions, legend compliance, and BFS floor connectivity before replying:
   ```bash
   python3 scripts/validate_grid.py --size 16x12 path/to/layout.txt
   ```
5. If the user explicitly asks for visual drafts on Stage 1, generate 4 rough top-down draft previews matching those layouts before final selection.
6. **Stop and wait** for explicit approval (`1–4`) and requested edits.

### Stage 2: Final Map Generation (Approval Required)

1. Restate the approved variant number and any user adjustments.
2. Assemble one **unified English prompt** combining the scene description with all 4 **Mandatory Prompt Blocks** below.
3. Select the matching `aspect_ratio` from the table below and call the image generator (if available). If no image-generation tool is available, output the complete ready-to-paste English prompt and recommended `aspect_ratio`.

| Grid Proportions (W×H) | Recommended `aspect_ratio` |
| --- | --- |
| `16x12`, `20x15`, `24x18` | `4:3` |
| `25x20`, `20x16` | `5:4` |
| `20x20`, `25x25` | `1:1` |
| `24x16`, `30x20` | `3:2` |
| `32x18`, `16x9` | `16:9` |
| `16x24`, `20x30`, `22x33` | `2:3` |

## Mandatory Prompt Blocks

Include all 4 blocks in every Stage 2 English rendering prompt (adapt object examples to the scene):

### 1. Projection & Anti-Profile

> strict top-down orthographic 90-degree flat-lay D&D battlemap, zero perspective distortion, no vanishing point, no inward well-like wall collapse. All vertical and volumetric objects rendered strictly from directly above (crown silhouette): standing eggs (including dragon eggs in bowls) as a nearly round or slightly oval crown silhouette from directly above, NOT elongated side-profile egg shape; pillars, barrels, wells, bowls, and shafts as crisp circles or cross-sections; statues and figures strictly as top-down helmets, shoulders, and circular bases; ovens, forges, anvils, and fireplaces strictly from top-down cross-section, never front or 3/4 side profile.

### 2. Collision, Grounding & Support Physics

> Strict collision and grounding rules: every statue, pedestal, chest, barrel, and furniture piece must stand strictly on clear, flat floor tiles with a small empty buffer zone around its base. Zero overlapping, stacking, or clipping: statues and pedestals must NEVER stand on top of coin piles, chests, weapons, chalices, rubble, or bricks. Keep all props logically grounded (chests and barrels flush against solid walls or alcoves, loose coins and gems only around treasure clusters, broken bricks only near breaches). Support & spans: every fallen pillar, plank, or bridge must rest on two clear supports or lie completely flat on the floor; never split standing columns with a chasm seam. Doorway & corner clearance: leave clear buffer space away from doors, stairs, and thresholds. Tethers & pairs: ropes and mooring lines must attach cleanly to a post/ring with natural slack; paired props (oars, chairs, gates) must match in geometry.

### 3. Light Hierarchy & VTT Cleanliness

> Light hierarchy: distinguish primary light (ritual circles, skylights, glowing artifacts), secondary light (wall torches, braziers, hearths), and local accents (candles, desk lamps, lanterns) so small lights remain readable with tight local halos. Surround the location with believable context outside the walls (dark stone bedrock for dungeons; forest, paths, cliffs, or semi-transparent water with foam and submerged rubble for exteriors — no arbitrary empty white, black, or parchment void borders). Painterly dark-fantasy VTT render with dense shadow contrast, readable cover boundaries, and environmental storytelling (cracks, moss, debris, soot). Strictly no characters, no NPCs, no tokens, no compass roses, no scale bars, no text, no labels, no numbers, no watermarks. `[no grid / square grid / hex grid]`.

### 4. Negative Layout Guard

> negative layout: floating props, clipped pedestals, statues inside chests, overlapping entities, elongated side-profile eggs, side-profile anvils or ovens, perspective walls, inward well-like wall collapse, blocked doorways, disconnected bridges, empty void borders, characters, NPCs, tokens, compass rose, scale bar, text, watermarks.

## Pre-Render Verification Checklist

Before outputting the Stage 2 prompt or calling image generation, verify every item:

1. **Hard Gate passed?** User explicitly picked a variant (`1–4`) or overrode the gate.
2. **Projection locked?** `strict top-down orthographic 90-degree` and anti-profile wording included for all vertical objects.
3. **Clearances respected?** Doors, stairs, and thresholds have open floor buffers free of blocking props.
4. **Supports valid?** All fallen columns, planks, and bridges rest on two clear supports or lie flat.
5. **Outer context defined?** Bedrock, terrain, forest, or water surrounds exterior walls (no blank void).
6. **VTT clean?** Excludes characters, tokens, compass/scale bars, text, and watermarks, and states exact grid mode.

## Common Mistakes (Quick Reference)

| Failure Mode | Prompt Fix |
| --- | --- |
| Side-profile eggs, ovens, anvils, or fireplaces | Force `crown silhouette / top-down cross-section from directly above, NOT side profile`. |
| Inward "well" wall perspective collapse | Lock `zero perspective distortion, no vanishing point, no inward well-like wall collapse`. |
| Statues/pedestals clipping into treasure or rubble | Require clear floor tiles + empty base buffer zone; forbid stacking. |
| Floating spans or chasm-split columns | Require two clear support points or flat placement; forbid fissure-split standing columns. |
| Blank white/parchment/black borders | Explicitly specify bedrock, earth, forest canopy, cliffs, or water outside walls. |
| NPCs, compass roses, or scale bars drawn on map | Explicitly ban `characters, NPCs, tokens, compass roses, scale bars, text, watermarks`. |

For detailed breakdowns and visual examples, consult the bundled references below.

## References & Assets

- [Visual Rules & Projection Standards](./references/visual-rules.md) — extended projection, biome framing, water transparency, elevation, and 3-tier lighting guidelines.
- [Gotchas & Anti-Patterns](./references/gotchas.md) — stress-tested generation bugs paired with exact prompt fixes.
- [Visual Asset Catalog](./references/asset-catalog.md) — annotated index of approved benchmarks in `assets/references/` and failed renders in `assets/anti-patterns/`.
- [ASCII Grid Validator](./scripts/validate_grid.py) — Python CLI validating grid dimensions, legend symbols, entrances, and BFS reachability.
