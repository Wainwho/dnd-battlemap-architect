\---

name: dnd-battlemap-architect

description: >

&#x20; Two-stage tactical battlemap generation for D\&D 5e: strictly proposes 4 ASCII layout

&#x20; variants first (and rough visual drafts when requested), then after explicit approval

&#x20; renders a top-down 90-degree orthographic VTT battlemap using a unified English prompt,

&#x20; collision rules, support physics, and light hierarchy. Not for world/region maps,

&#x20; character tokens, portraits, or isometric/perspective illustrations.

\---



\# D\&D 5e Battlemap Architect



Repository: https://github.com/Wainwho/dnd-battlemap-architect



Design playable, tactically readable, logically grounded D\&D 5e combat maps in \*\*strictly two stages\*\*. The rule that matters most is \*\*layout before rendering\*\*: never generate the final image before the user approves a structure.



\## HARD GATE — MANDATORY FIRST RESPONSE (DO NOT SKIP)



On every new battlemap request — even if the prompt is hyper-detailed, includes exact dimensions, or says "draw / generate / нарисуй" — \*\*your first response MUST ONLY contain Stage 1 (4 layout variants)\*\*.



\- \*\*FORBIDDEN on turn 1:\*\* Calling any image-generation tool, outputting the final rendering prompt, or skipping the ASCII layouts.

\- \*\*Required on turn 1:\*\*

&#x20; 1. Confirm grid size (default `16x12`, or `25x20` / custom if specified), scale (`1 square = 5 ft`), and grid mode (`no grid` by default for VTT, or `square grid` / `hex grid` when requested).

&#x20; 2. Output all \*\*4 distinct ASCII layout variants\*\* with a unified legend and key objects list.

&#x20; 3. End with the exact prompt: \*"Which layout variant do you approve (1–4), and what edits should I apply before rendering?"\*

\- \*\*ONLY proceed to Stage 2 (final English prompt + image generation)\*\* when the user explicitly selects a variant (e.g., "Variant 2", "3 вариант", "go with 1") OR explicitly overrides the gate (e.g., "skip layouts, generate now").



\## When to use



\- Tactical combat maps (`battlemaps`) for D\&D 5e / VTT (Foundry, Roll20, Owlbear Rodeo).

\- Interiors, dungeons, ruins, towers, caverns, river crossings, and outdoor encounter clearings.

\- Maps requiring strict orthographic geometry, readable cover, and clean prop placement.



\*\*Not this skill:\*\* world/continent maps, hex crawls, character portraits, tokens, item icons, isometric/3D perspective art, or procedural dungeon code generators.



\## Core workflow



\### Stage 1: 4 Layout Variants

1\. Lock dimensions, scale (`1 square = 5 ft`), and grid mode (`no grid` by default).

2\. Propose \*\*4 structurally distinct variants\*\*:

&#x20;  - \*\*Variant 1 — Classic / Tactical:\*\* clear front line, symmetry or readable focal axis.

&#x20;  - \*\*Variant 2 — Asymmetric / Flanking:\*\* choke points, bypasses, secondary routes.

&#x20;  - \*\*Variant 3 — Multi-level / Hazard:\*\* cliffs, water, pits, breaches, tunnels, elevation shifts.

&#x20;  - \*\*Variant 4 — Compact / Dense:\*\* barricades, pillars, tight control zones, ambush pockets.

3\. For each variant, provide:

&#x20;  - Name and tactical premise (1–2 sentences).

&#x20;  - Compact ASCII grid with a consistent legend:

&#x20;    - `#` — wall / bedrock

&#x20;    - `.` — clear floor

&#x20;    - `D` — entrance / gate / door

&#x20;    - `X` — breach / collapse / rubble

&#x20;    - `G` — barred gate / vault / alcove

&#x20;    - `$` — treasure / supplies / loot

&#x20;    - `O` — cover / pillar / statue

&#x20;    - `^` — elevation / stairs / dais

&#x20;    - `\~` — water / chasm / hazard

&#x20;    - `\*` — light source

&#x20;  - Key objects list.

4\. If the user explicitly asks for visual options on Stage 1, generate 4 rough top-down draft images matching those layouts before final selection.

5\. \*\*Stop and wait\*\* for explicit approval (`1–4`) and edits.



\### Stage 2: Final Map Generation (Approval Required)

1\. Restate the approved variant number and any user adjustments.

2\. Assemble the \*\*final English prompt\*\* using the mandatory rule blocks below.

3\. Call the image generator (if available) with the appropriate `aspect\_ratio` matching the grid proportions (e.g., `5:4` for `25x20`, `4:3` for `16x12`).



\## Patterns (Mandatory Prompt Blocks)



\### 1. Projection \& Anti-Profile

strict top-down orthographic 90-degree flat-lay D\&D battlemap, zero perspective distortion, no vanishing point, no inward well-like wall collapse. All vertical and volumetric objects rendered strictly from directly above (crown silhouette): standing eggs (including dragon eggs in bowls) as a nearly round or slightly oval crown silhouette from directly above, NOT elongated side-profile egg shape; pillars, barrels, wells, bowls, and shafts as crisp circles or cross-sections; statues and figures strictly as top-down helmets, shoulders, and circular bases.



\### 2. Collision, Grounding \& Support Physics

Strict collision and grounding rules: every statue, pedestal, chest, barrel, and furniture piece must stand strictly on clear, flat stone floor tiles with a small empty buffer zone around its base. Zero overlapping, stacking, or clipping: statues and pedestals must NEVER stand on top of coin piles, chests, weapons, chalices, rubble, or bricks. Keep all props logically grounded (chests and barrels flush against solid walls or alcoves, loose coins and gems only around treasure clusters, broken bricks only near the breach). Support \& spans: every fallen pillar, plank, or bridge must rest on two clear supports or lie completely flat on the floor; never split standing columns with a chasm seam. Doorway \& corner clearance: leave clear buffer space away from doors, stairs, and thresholds. Tethers \& pairs: ropes and mooring lines must attach cleanly to a post/ring with natural slack; paired props (oars, chairs, gates) must match in geometry.



\### 3. Light Hierarchy \& VTT Cleanliness

Light hierarchy: distinguish primary light (ritual circles, skylights, glowing artifacts), secondary light (wall torches, braziers), and local accents (candles, desk lamps) so small lights remain readable. Surround the location with believable context outside the walls (dark stone bedrock for dungeons; forest, paths, cliffs, or semi-transparent water with foam and submerged rubble for exteriors—no arbitrary empty void borders). Painterly dark-fantasy VTT render with dense shadow contrast, readable cover boundaries, and environmental storytelling (cracks, moss, debris, soot). Strictly no characters, no tokens, no text, no labels, no numbers, no watermarks. \[no grid / square grid / hex grid].



\### 4. Negative Layout Guard

negative layout: floating props, clipped pedestals, statues inside chests, overlapping entities, elongated side-profile eggs, perspective walls, blocked doorways, disconnected bridges.



\## Check it (Pre-Render Verification)



Before outputting the final prompt or calling image generation:

1\. \*\*Hard Gate passed?\*\* Did the user explicitly pick a variant (`1–4`) or override the gate?

2\. \*\*Projection locked?\*\* Is `top-down orthographic 90-degree` present with anti-profile wording for any vertical objects (eggs, pillars, statues)?

3\. \*\*Clearances respected?\*\* Are doors, stairs, and thresholds free of blocking furniture or chests?

4\. \*\*Supports valid?\*\* Do all fallen columns, planks, and bridges have two clear supports or lie flat?

5\. \*\*VTT clean?\*\* Are `no characters, no tokens, no text, no labels, no watermarks` and the requested grid mode included?

6\. \*\*Companion assets aligned?\*\* When working in an environment that can read the skill directory, cross-check `references/visual-rules.md`, `references/gotchas.md`, and visual benchmarks in `assets/references/` vs. `assets/anti-patterns/`.



\## Gotchas



\- \*\*Side-profile eggs:\*\* AI defaults to drawing dragon eggs lying flat or in side profile. Always explicitly specify `nearly round or slightly oval crown silhouette from directly above, NOT elongated side-profile egg shape`.

\- \*\*Statues clipping into treasure:\*\* Adding statues to a crowded treasury causes pedestals to spawn on top of chests and gold piles. Enforce explicit floor buffers and forbid stacking.

\- \*\*Floating spans over chasms:\*\* Fallen pillars or bridges over cracks often end in mid-air. Require two clear support points and forbid splitting standing columns with a fissure.

\- \*\*Bookshelves blocking doorways:\*\* In tight interiors, wall furniture creeps onto doorframes. Require solid-wall placement with buffer space near thresholds.

\- \*\*Taut or floating ropes:\*\* Moored rowboats often get rigid or disconnected lines. Specify clean knot attachment to a post/ring with natural slack.

\- \*\*Lost local lights:\*\* Candles and desk lamps get washed out next to torches or magic circles. Explicitly declare the 3-tier light hierarchy.

\- \*\*Void borders:\*\* Dungeons without outer context look unfinished. Always specify bedrock/earth outside dungeon walls, or terrain/water outside exterior ruins.



\## References \& Assets



\- `references/visual-rules.md`: Extended projection, water transparency, biome framing, and lighting examples.

\- `references/gotchas.md`: Visual stress-test breakdown and anti-pattern notes.

\- `scripts/validate\_grid.py`: Python validator for ASCII grid dimensions, legend symbols, entrances, and BFS floor connectivity.

\- `assets/references/`: Approved top-down VTT battlemap benchmarks.

\- `assets/anti-patterns/`: Failed generations illustrating perspective, collision, and physics errors.



