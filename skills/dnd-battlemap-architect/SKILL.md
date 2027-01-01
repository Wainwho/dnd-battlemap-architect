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
  version: "1.1.0"
  repository: https://github.com/Wainwho/dnd-battlemap-architect
---

# D&D 5e Battlemap Architect

Design playable, tactically readable, logically grounded D&D 5e combat maps in **strictly two stages**. Core principle: **layout before drawing** — never generate the final image or output the final image prompt before the user explicitly approves a layout structure.

## HARD GATE — Mandatory First Response (Do Not Skip)

On every new battlemap request — even if the prompt is hyper-detailed, includes exact dimensions, or says "draw / generate / нарисуй" — **turn 1 MUST contain Stage 1 ONLY (4 layout variants)**.

- **FORBIDDEN on turn 1:** Calling any image-generation tool for the final map, outputting the final English image prompt, or skipping the 4 ASCII layouts.
- **REQUIRED on turn 1:**
  1. Confirm grid size (default `16x12`, or custom if specified), scale (`1 square = 5 ft`), and grid mode (`no grid` by default for VTT, or `square grid` / `hex grid` when requested).
  2. Present **4 structurally distinct ASCII layout variants** with a unified legend and key objects list.
  3. End with the exact question: *"Which layout variant do you approve (1–4), and what edits should I apply before generating the map?"*
- **ONLY proceed to Stage 2** after the user explicitly selects a variant (e.g., "Variant 2", "3 вариант", "go with 1") OR explicitly overrides the gate (e.g., "skip layouts, generate now").

| Rationalization to Reject | Reality |
| --- | --- |
| "The user gave exact dimensions and props, so layout is already decided." | Prop lists do not resolve choke points, sightlines, or flanking geometry. Run Stage 1. |
| "The user said 'draw it now' / 'нарисуй'." | A normal generation request is not a gate override; only an explicit request to skip layouts overrides Stage 1. |
| "I'll include the final prompt below the 4 variants to save a turn." | Violates the hard gate and tempts premature generation before edits. Stop after Stage 1. |

## When to Use

- Tactical combat battlemaps for D&D 5e and VTT (Foundry VTT, Roll20, Owlbear Rodeo).
- Interiors, taverns, dungeons, vaults, ruins, towers, caverns, bridges, river crossings, and outdoor encounter clearings.
- Scenes requiring true 90° zenith architectural floorplan geometry, flat 2D hand-inked watercolor cartography style, readable cover, and clean prop collision.

**Do NOT use for:** world/continent maps, overland hex crawls, character portraits, tokens, item icons, isometric/3D perspective illustrations, or procedural dungeon code generators.

## Core Workflow

### Stage 1: Four Layout Variants

1. Lock grid dimensions, scale (`1 square = 5 ft`), and grid mode (`no grid` by default).
2. Propose **4 structurally distinct variants** — using **ONLY features that fit the user's requested setting**:
   - **Variant 1 — Classic / Tactical:** clear front line, readable focal axis, natural lived-in asymmetry (avoid sterile mirror-symmetry).
   - **Variant 2 — Asymmetric / Flanking:** choke points, bypass corridors, secondary routes.
   - **Variant 3 — Multi-level / Hazard:** setting-appropriate elevation or hazards (for intact buildings: raised stage/dais, balcony/stairs, hearth/firepit, cellar trapdoor; for dungeons/exteriors: cliffs, water, pits, ledges). **NEVER invent wall breaches, collapsed walls, ruins, or rubble (`X`) unless the user explicitly asked for damage, ruins, or a breach!**
   - **Variant 4 — Compact / Dense:** barricades, pillars, tight control zones, ambush pockets.
3. For each variant, provide:
   - Name and tactical premise (1–2 sentences).
   - Compact ASCII grid using **only the applicable symbols** from this unified legend (every symbol is optional — do NOT force unused symbols into a map):
     - `#` — intact solid wall / bedrock / solid obstacle
     - `.` — clear floor / walkable terrain
     - `D` — entrance / gate / door
     - `X` — breach / collapse / rubble passage *(ONLY when the user explicitly requests ruins, damage, or a breach)*
     - `G` — barred gate / vault / storage alcove
     - `$` — treasure / supplies / loot
     - `O` — cover / pillar / table / bar / prop
     - `^` — elevation / stairs / stage / dais
     - `~` — water / hearth / chasm / hazard
     - `*` — light source
   - Key objects list (explicitly stating exact door count/sides and, for multi-floor buildings, locking shared stair landing and load-bearing column coordinates across floors).
4. *(Optional validation)* When shell access and Python 3.9+ are available, verify ASCII grids for exact dimensions, legend compliance, and BFS floor connectivity before replying:
   ```bash
   python3 scripts/validate_grid.py --size 16x12 path/to/layout.txt
   ```
5. If the user explicitly asks for visual drafts on Stage 1, generate 4 rough top-down draft previews matching those layouts before final selection.
6. **Stop and wait** for explicit approval (`1–4`) and requested edits.

### Stage 2: Final Map Generation (Approval Required)

1. Restate the approved variant number and any user adjustments.
2. **Strict ASCII Blueprint Fidelity (NEVER IMPROVISE):** Treat the approved ASCII grid as an immutable architectural blueprint — NOT loose inspiration. Before assembling the image prompt, perform a strict zone-by-zone inventory from the approved ASCII:
   - **Exact wall integrity:** If there is NO `X` in the approved ASCII, explicitly state in the image prompt that **all exterior and interior walls are 100% intact, continuous, and undamaged — ZERO breaches, ZERO wall holes, ZERO crumbling stone, ZERO rubble piles**. Never invent unrequested ruins or destruction!
   - **Exact door count & wall sides:** Only draw doors (`D`) on the exact walls and positions shown in the ASCII, and explicitly state which exterior walls have **ZERO doors** (e.g., if `DD` is only on the south wall, explicitly write: `ONLY ONE double-door entrance at south center; north, east, and west exterior walls are completely solid with ZERO doors`).
   - **Exact zones & features:** Map every feature (`G`, `$`, `^`, `~`, `O`, `*`, `D`, `X`) to its exact compass quadrant/position from the ASCII. Do NOT hallucinate extra doors, extra staircases, unrequested balconies, extra rooms, or unrequested rubble.
3. Assemble one **unified English image prompt** combining that exact zone-by-zone layout translation with all 4 **Mandatory Prompt Blocks** below. Never ask the user to upload reference images — the self-contained **2D Ink & Watercolor Style DNA** in Block 3 carries the entire visual style automatically.
4. **HARD STYLE BAN (NEVER VIOLATE):** Under NO circumstances use anything related to **RPG Maker** (no RPG Maker style, no RPG Maker tilesets, no RPG Maker sprites, no 2.5D JRPG tile aesthetic). Also never use `"render"`, `"3D"`, `"CGI"`, `"cinematic"`, or `"photorealistic"` in positive descriptions. Describe the medium strictly as a **flat 2D hand-inked pen-and-watercolor architectural floorplan illustration** and explicitly forbid RPG Maker style and vertical facades.
5. Select the matching `aspect_ratio` from the table below and call the image generator (if available). If no image-generation tool is available, output the complete ready-to-paste English prompt and recommended `aspect_ratio`.

| Grid Proportions (W×H) | Recommended `aspect_ratio` |
| --- | --- |
| `16x12`, `20x15`, `24x18` | `4:3` |
| `25x20`, `20x16` | `5:4` |
| `20x20`, `25x25` | `1:1` |
| `24x16`, `30x20` | `3:2` |
| `32x18`, `16x9` | `16:9` |
| `16x24`, `20x30`, `22x33` | `2:3` |

## Mandatory Prompt Blocks

Include all 4 blocks in every Stage 2 English prompt (adapt object examples to the scene):

### 1. True 90° Zenith Architectural Floorplan & Anti-RPG-Maker Lock

> Flat 2D architectural floorplan map viewed from a dead-vertical 90-degree zenith camera perfectly perpendicular to the floor plane (horizontal blueprint section cut), zero perspective distortion, no vanishing point, no inward well-like wall collapse, completely flat 2D plan projection — strictly NEVER use anything related to RPG Maker (NO RPG Maker style, NO RPG Maker tilesets, NO 2.5D JRPG oblique camera tilt, NO 3/4 angled view). ZERO visible vertical wall facades, ZERO visible front faces of shelves, cabinets, bars, arched doors, chair backs, table legs, or railing balusters anywhere on the map. Every wall is drawn strictly as a thin flat horizontal cross-section band showing only its top cap thickness. Per-object flat plan silhouettes: doors shown strictly as thin top-edge timber lines or flat swing leaves in the wall gap (never upright arched doors with visible panels or handles); pillars and columns as flat square or circular cross-section caps on the floor (never vertical standing posts showing height); bars, counters, and wall shelves as flat rectangular tabletop strips only (never front-facing wall shelves with standing bottles); barrels, bowls, wells, and standing eggs (including dragon eggs) as crisp circular or slightly oval top-down crown silhouettes (never side-profile ovals or front spigots); tables, benches, and chairs as flat top surfaces only (never visible legs or upright chair backs); balcony railings as a single thin flat top-down handrail line (never rows of upright vertical balusters); ovens, forges, anvils, fireplaces, and statues strictly as flat 90-degree overhead plan footprints.

### 2. Strict Blueprint Fidelity, Collision, Supports & Multi-Floor Consistency

> Strict blueprint fidelity: follow the approved layout zone-by-zone with ZERO invented additions, deletions, or unrequested damage. `[If NO breach X in layout: All exterior and interior walls are 100% structurally intact, solid, and continuous — ZERO breaches, ZERO wall holes, ZERO broken masonry, ZERO scattered rubble.]` `[If breach X IS in layout: place ONLY the single specified breach at its exact wall coordinate and width, keeping all other walls intact.]` Draw doors ONLY at the exact compass sides specified; keep all other exterior walls completely closed with zero extra exits. Strict collision and grounding rules: every statue, pedestal, chest, barrel, and furniture piece sits cleanly on clear, flat floor tiles with a small empty buffer around its base. Zero overlapping, stacking, or clipping: statues and pedestals must NEVER sit on top of coin piles, chests, weapons, chalices, or debris. Keep all props logically grounded (chests and barrels flush against solid walls or alcoves, loose coins and gems only around treasure clusters). Support & spans: every fallen pillar, plank, or bridge rests on two clear supports or lies completely flat on the floor; never split standing columns with a chasm seam. Doorway, stair & corner clearance: leave open floor buffer space around all doors, stair landings, and thresholds; every staircase begins and ends at a real walkable landing, never dead-ending into a blank wall or mid-air. Tethers & pairs: ropes and mooring lines attach cleanly to posts or rings with natural slack; paired props (oars, chairs, gates) match in geometry. Multi-floor rule (when drawing upper floors): match the exact outer wall footprint, stair landing coordinates, and load-bearing columns of Floor 1; NEVER draw ground-floor street doors or porches on upper floors; any open mezzanine cutout overlooking Floor 1 shows the lower floor visibly darkened and muted in contrast so the walkable upper level reads immediately.

### 3. Self-Contained 2D Hand-Inked Style DNA, Lighting & VTT Cleanliness

> Visual medium & style: flat 2D hand-drawn pen-and-ink and matte watercolor tabletop RPG battlemap illustration (hand-inked indie VTT cartography aesthetic like Czepeku and 2-Minute Tabletop). Crisp, uniform fine dark-brown/black ink linework outlining every wall cap, floorboard seam, stone flagstone, foliage cluster, and prop; soft flat matte gouache and watercolor color washes in muted natural earthy tones with gentle cel-shaded transitions; clean flat translucent directional drop-shadows offset consistently to one side to indicate height. Zero specular highlights, zero glossy varnished wood sheen, zero metallic bloom, zero digital airbrushing, zero 3D beveled textures. Natural lived-in organic asymmetry (avoid sterile mirror-symmetry). Framing & outer context: for buildings, the structure occupies roughly 60–75% of the frame surrounded by generous outdoor ground (cobblestones, dirt yard, autumn trees, grass, fences, rocks, wagons); for dungeons, surround exterior walls with dark stone bedrock and fractured earth; for exteriors, frame naturally with forest canopies, cliffs, or semi-transparent water with foam and submerged rubble — never empty white, black, or parchment void borders. Subtle 3-tier lighting (primary focal light, warm secondary hearth/torch pools, delicate local candle/lantern halos that stay readable without washing out the matte ink linework). Strictly no characters, no NPCs, no tokens, no compass roses, no scale bars, no text, no labels, no numbers, no watermarks. `[no grid / square grid / hex grid]`.

### 4. Negative Layout & Style Guard

> negative layout: anything related to RPG Maker, RPG Maker style, RPG Maker tileset, RPG Maker sprites, 2.5D JRPG oblique camera tilt, 3/4 angled perspective, isometric projection, visible vertical wall facades, front-facing wall shelves or bottle racks, upright arched doors with visible handles, standing vertical pillar shafts, visible table legs or chair backs, front-facing balcony balusters, glossy varnished wood, plastic sheen, specular highlights, volumetric neon orange glow, airbrushed shading, unrequested wall breaches or crumbling ruins, unrequested rubble piles, extra doors on solid walls, unrequested balconies or stairs, floating props, clipped pedestals, statues inside chests, overlapping entities, elongated side-profile eggs, side-profile anvils or ovens, inward well-like wall collapse, blocked doorways, stairs dead-ending into walls, ground-floor street door on an upper floor, disconnected bridges, empty void borders, characters, NPCs, tokens, compass rose, scale bar, text, watermarks.

## Pre-Render Verification Checklist

Before outputting the Stage 2 prompt or calling image generation, verify every item:

1. **Hard Gate passed?** User explicitly picked a variant (`1–4`) or overrode the gate.
2. **Strict ASCII fidelity checked?** Door count/sides match the ASCII exactly (solid walls explicitly declared door-free); ZERO unrequested breaches/ruins/rubble if `X` is absent; every zone matches the approved ASCII without invented balconies, exits, or hazards.
3. **True 90° zenith & Anti-RPG-Maker locked?** Explicitly forbids anything related to RPG Maker (`NO RPG Maker style, NO RPG Maker tilesets, NO 2.5D oblique tilt`) and `visible vertical facades`, using `dead-vertical 90-degree zenith architectural floorplan` with flat-plan wording for walls, doors, pillars, shelves, railings, and stairs.
4. **Pure 2D ink-and-watercolor style locked?** Zero positive uses of `"render"`, `"3D"`, `"CGI"`, `"cinematic"`, or `"photorealistic"`; specifies crisp dark ink lineart, matte watercolor/gouache washes, and flat directional drop shadows.
5. **Clearances, supports & multi-floor logic valid?** Doors and stair landings connect logically; upper floors omit ground-floor street entrances and align stairs/columns with Floor 1; fallen columns/bridges have two clear supports; buildings occupy ~60–75% of the frame with generous exterior context.
6. **VTT clean?** Excludes characters, tokens, compass/scale bars, text, and watermarks, and states exact grid mode.

## Common Mistakes (Quick Reference)

| Failure Mode | Prompt Fix |
| --- | --- |
| Inventing unrequested wall breaches, ruins, rubble, or extra doors not in the ASCII | Never insert `X` in Stage 1 unless user asked for damage/ruins. In Stage 2, explicitly lock intact walls (`100% solid undamaged walls, ZERO breaches/rubble`) and declare exact door count + which walls have ZERO doors. |
| RPG Maker / 2.5D oblique tilt (vertical shelves, pillars, arched doors, balusters, boxy tiles) | Explicitly forbid **anything related to RPG Maker** (`NEVER use RPG Maker style, RPG Maker tilesets, or 2.5D oblique tilt`); lock `dead-vertical 90-degree zenith architectural floorplan, horizontal section cut, ZERO visible vertical facades`. |
| Glossy varnished look instead of matte 2D ink-and-watercolor style | Specify `flat 2D pen-and-ink + matte watercolor/gouache illustration, uniform fine dark ink linework, flat translucent drop shadows, zero specular sheen`. |
| Broken multi-floor maps (street door on Floor 2, stairs leading nowhere) | Enforce multi-floor footprint/stair lock; forbid ground-floor doors on upper floors; darken/mute open atrium cutouts. |
| Side-profile eggs, ovens, anvils, or fireplaces | Force `crown silhouette / flat 90-degree overhead plan footprint, NOT side profile`. |
| Statues/pedestals clipping into treasure or rubble | Require clear floor tiles + empty base buffer zone; forbid stacking. |
| Box jammed edge-to-edge, void borders, or NPCs/compass on map | Keep building to ~60–75% of canvas with generous outdoor terrain; ban `characters, NPCs, tokens, compass rose, scale bar, text, watermarks`. |

For detailed breakdowns and visual examples, consult the bundled references below.

## References & Assets

- [Visual Rules & Projection Standards](./references/visual-rules.md) — extended 90° zenith geometry, 2D pen-and-ink watercolor style DNA, biome framing, multi-floor standards, water transparency, and lighting guidelines.
- [Gotchas & Anti-Patterns](./references/gotchas.md) — stress-tested generation bugs (including oblique vertical facades, pink-elephant prompt triggers & multi-floor failures) paired with exact prompt fixes.
- [Visual Asset Catalog](./references/asset-catalog.md) — annotated index of approved benchmarks in `assets/references/` and failed renders in `assets/anti-patterns/`.
- [ASCII Grid Validator](./scripts/validate_grid.py) — Python CLI validating grid dimensions, legend symbols, entrances, and BFS reachability.
