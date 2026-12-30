# Visual Rules & Projection Standards

Extended reference for rendering strict top-down 90-degree orthographic D&D 5e battlemaps. Use these blocks alongside [SKILL.md](../SKILL.md) when assembling the final Stage 2 English prompt.

## 1. Orthographic Projection (Top-Down 90°)

- **Core directive:** `strict top-down orthographic 90-degree flat-lay D&D battlemap, zero perspective distortion, no vanishing point, no inward well-like wall collapse.`
- **Wall geometry:** Walls show only a crisp top cap (stone/wood thickness) and tight drop shadows onto adjacent floor tiles — never tall angled interior side facades that shrink playable border squares.
- **Anti-profile rule (vertical & volumetric objects):**
  - **Standing eggs (e.g., dragon eggs in bowls):** `nearly round or slightly oval crown silhouette from directly above, NOT elongated side-profile egg shape.`
  - **Cylinders & shafts:** Pillars, barrels, wells, bowls, and circular staircases appear as crisp concentric circles or clean top-down cross-sections.
  - **Statues & armor stands:** Top-down helmets, shoulders, tucked weapons, and circular plinth bases only — no 3/4 tilt.
  - **Hearths, ovens, forges, and anvils:** Rendered as flat top-down footprints (chimney cap, hearth apron, anvil face from directly above) — never upright side elevations.

## 2. Outer Context & Biome Framing

Never leave a battlemap floating in a flat black, white, or parchment void unless the encounter specifically takes place on a suspended astral platform or pitch-black subterranean abyss.

- **Dungeons & underground vaults:** Surround exterior walls with dark stone bedrock, earth fissures, and compressed rock strata (`surrounded outside by dark stone bedrock and fractured rock`).
- **Interiors & buildings in settlements:** Frame walls with believable exterior ground — cobblestone streets, dirt yards, grass, rocks, wagons, or neighboring roof edges.
- **Forests & outdoor ruins:** Dense tree canopies, worn dirt paths, boulders, moss, fallen logs, and undergrowth around the perimeter.
- **Cliffs & coastal structures:** Steep terraced rock shelves, crisp shadow drops along ledges, crashing white sea foam, and submerged coastal boulders below.
- **Deserts & canyon camps:** Wind-rippled sand, layered sandstone cliffs, scrub brush, wheel ruts, and anchored canvas tents with top-down guy lines.

## 3. Water & Elevation Cues

- **Water transparency:** `semi-transparent water revealing submerged rubble, stones, sandbars, and fallen columns beneath the surface.`
- **Shorelines:** White foam along rocks and banks, damp darkened sand/stone transition zone, crisp shadow under bridges and docks.
- **Elevation without perspective tilt:** Use stepped stone rings, layered cliff contour lines, distinct directional drop shadows, and subtle tonal shifts between tiers so high ground reads instantly from 90° above.
- **Bridges & spans:** Anchor both ends of every rope bridge, timber plank, or stone arch firmly to cliff ledges, masonry posts, or riverbanks with clear drop shadows onto the water or chasm below.

## 4. Three-Tier Light Hierarchy

Always separate light sources so subtle local accents are not washed out by dominant magic or fire:

1. **Primary light:** Ritual circles, glowing crystals, artifacts, skylights, open portals. Sets the dominant color temperature (arcane violet, cool cyan, bright daylight).
2. **Secondary light:** Wall torches, braziers, forge coals, campfires, hearths. Warm amber pools along walls, doorways, and choke points.
3. **Local accents:** Candles, desk lamps, hanging lanterns. Tight, soft halos on tables, bars, and alcoves so they remain clearly legible beside brighter sources.

## 5. VTT Cleanliness & Style Anchors

- **Style anchor:** Painterly dark-fantasy or hand-painted VTT cartography render with dense shadow contrast, crisp cover silhouettes, and grounded environmental storytelling (cracks, moss, soot, wood grain, scattered debris).
- **Mandatory exclusions:** `strictly no characters, no NPCs, no monsters, no tokens, no compass roses, no scale bars, no text, no labels, no numbers, no watermarks.`
- **Grid mode:** `no grid` by default so VTT platforms (Foundry, Roll20, Owlbear Rodeo) apply crisp native grids; specify `square grid` or `hex grid` only when explicitly requested by the user.
