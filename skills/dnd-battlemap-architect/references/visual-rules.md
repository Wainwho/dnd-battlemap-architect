# Visual Rules & Projection Standards

Extended reference for generating strict 90-degree zenith architectural floorplan D&D 5e battlemaps matching the 2D hand-inked watercolor VTT aesthetic of `assets/references/` purely from text prompts (zero user-attached reference images required). Use these blocks alongside [SKILL.md](../SKILL.md) when assembling the final Stage 2 English prompt.

## 1. True 90° Zenith Projection (Anti-RPG-Maker Flat-Plan Lock)

Saying `"orthographic"` alone is **not enough**: RPG Maker / 2.5D JRPG maps are also orthographic (parallel lines, no vanishing point), yet tilted at ~65°–75° oblique so vertical north walls, front-facing shelves, standing pillars, and upright doors remain visible.

- **Core camera directive:** `flat 2D architectural floorplan map viewed from a dead-vertical 90-degree zenith camera perfectly perpendicular to the floor plane (horizontal blueprint section cut), zero perspective distortion, no vanishing point, no inward well-like wall collapse — strictly NEVER use anything related to RPG Maker (NO RPG Maker style, NO RPG Maker tilesets, NO 2.5D JRPG oblique camera tilt, NO 3/4 angled view).`
- **Zero vertical facades rule:** `ZERO visible vertical wall facades, ZERO visible front faces of shelves, cabinets, bars, arched doors, chair backs, table legs, or railing balusters anywhere on the map.`
- **Per-object architectural top-plan rules:**
  - **Walls:** Clean flat horizontal section band (thin stone/timber top cap with crisp fine dark ink outline) + flat directional floor drop shadow — never tall vertical interior brick/plank facades.
  - **Doors:** Thin flat top-edge timber lines or flat swing leaves inside the wall gap — never upright arched doors showing vertical panels, iron bands, or front rings.
  - **Pillars & columns:** Crisp flat circular or square cross-section caps on the floor — never upright vertical posts showing column height or front plinth faces.
  - **Shelves, bars & barrels:** Flat rectangular tabletop strips and circular barrel tops/heads — never front-facing wall shelves displaying upright bottle profiles or front-facing barrel taps.
  - **Tables, benches & chairs:** Flat tabletops and seat tops only — never visible vertical legs or upright front-facing chair backs.
  - **Balcony railings:** Single thin flat top-down handrail beam — never rows of upright vertical balusters.
  - **Standing eggs (e.g., dragon eggs in bowls):** `nearly round or slightly oval crown silhouette from directly above, NOT elongated side-profile egg shape.`
  - **Hearths, ovens, forges, anvils & statues:** Flat 90° overhead footprints (chimney cap, hearth apron, anvil top face, statue helmet/shoulders on circular base) — never front or 3/4 elevations.

## 2. Self-Contained 2D Style DNA (No Reference Uploads Needed)

Because end-users should simply describe a map and get consistent 2D hand-drawn VTT cartography without ever attaching reference `.jpg` files, encode the exact visual signature of `assets/references/` strictly through medium, linework, color, and shadow vocabulary:

- **Medium anchor (never use `"render"` positively!):** `flat 2D hand-drawn pen-and-ink and matte watercolor tabletop RPG battlemap illustration (hand-inked indie VTT cartography aesthetic like Czepeku and 2-Minute Tabletop)`.
- **Hard Style Ban (Anti-RPG-Maker & Anti-3D):** Explicitly forbid anything related to **RPG Maker** (`strictly NEVER use anything related to RPG Maker, RPG Maker tilesets, or RPG Maker sprites`). Never put `"render"`, `"3D"`, `"CGI"`, `"cinematic"`, `"photorealistic"`, or `"dramatic volumetric lighting"` in positive descriptions.
- **Linework:** `uniform crisp fine dark-brown / black ink outlines on every wall cap, floorboard seam, stone flagstone, foliage cluster, and prop`.
- **Color & shading:** `soft flat matte hand-painted watercolor and gouache washes in muted natural earthy tones with gentle cel-shaded transitions; zero specular highlights, zero glossy varnished wood sheen, zero metallic bloom, zero digital airbrushing`.
- **Shadows:** `clean flat translucent directional drop-shadows offset consistently to one side to show height` (instead of heavy 3D ambient occlusion or glowing orange fire bloom).
- **Composition & framing:** Natural lived-in asymmetry (varied table sizes, slightly angled carpets, irregular stone tiles). For buildings, keep the structure around **60–75% of the canvas** surrounded by generous outdoor context (trees, yard, cobblestone street, rocks, wagons) instead of jamming a rigid symmetrical box edge-to-edge across 95% of the image.

## 3. Multi-Floor Architecture Consistency

When generating 2+ floors of the same structure (e.g., tavern ground floor + mezzanine/bedrooms):

- **Shared structural grid:** Outer wall footprint, staircase footprints/landings, chimney shafts, and load-bearing columns must align on the exact same coordinates across floors.
- **No ground-floor leakage:** NEVER draw the ground-floor street doorway, front porch, or ground-level entry mat on the 2nd floor.
- **Staircase continuity:** Every staircase must start and finish at a real walkable landing (clearly indicating up/down direction with subtle step shading) — never dead-ending into solid exterior walls or open air.
- **Open atrium / mezzanine voids:** If an upper floor has a balcony overlooking Floor 1, show the visible lower floor noticeably darker, cooler, and lower-contrast so players instantly distinguish the playable upper walkway from the drop below.

## 4. Outer Context & Biome Framing

Never leave a battlemap floating in a flat black, white, or parchment void, and avoid cramming building walls against the image border:

- **Dungeons & underground vaults:** Surround exterior walls with dark stone bedrock, earth fissures, and compressed rock strata (`surrounded outside by dark stone bedrock and fractured rock`).
- **Interiors & buildings in settlements:** Give buildings generous exterior breathing room (structure ~60–75% of canvas) — cobblestone streets, dirt yards, autumn trees, fences, wells, wagons, or neighboring roof edges.
- **Forests & outdoor ruins:** Dense tree canopies, worn dirt paths, boulders, moss, fallen logs, and undergrowth around the perimeter.
- **Cliffs & coastal structures:** Steep terraced rock shelves, crisp flat shadow drops along ledges, crashing white sea foam, and submerged coastal boulders below.
- **Deserts & canyon camps:** Wind-rippled sand, layered sandstone cliffs, scrub brush, wheel ruts, and anchored canvas tents with top-down guy lines.

## 5. Water & Elevation Cues

- **Water transparency:** `semi-transparent watercolor wash revealing submerged rubble, stones, sandbars, and fallen columns beneath the surface.`
- **Shorelines:** Crisp white foam strokes along rocks and banks, damp darkened sand/stone transition zone, clean flat shadow under bridges and docks.
- **Elevation without perspective tilt:** Use stepped stone rings, layered inked cliff contour lines, flat directional drop shadows, and subtle tonal shifts between tiers so high ground reads instantly from 90° above.
- **Bridges & spans:** Anchor both ends of every rope bridge, timber plank, or stone arch firmly to cliff ledges, masonry posts, or riverbanks with clear cast shadows onto the water or chasm below.

## 6. Three-Tier Light Hierarchy

Always separate light sources cleanly while preserving matte 2D ink clarity (never overpower linework with neon-orange bloom):

1. **Primary light:** Ritual circles, glowing crystals, artifacts, skylights, open portals. Sets the dominant color tint (arcane violet, cool cyan, crisp daylight).
2. **Secondary light:** Hearths, wall torches, braziers, forge coals, campfires. Soft warm watercolor pools along walls, doorways, and choke points.
3. **Local accents:** Candles, desk lamps, hanging lanterns. Tight, delicate warm halos on tables, bars, and alcoves so they stay legible beside brighter sources.

## 7. VTT Cleanliness & Grid Mode

- **Mandatory exclusions:** `strictly no characters, no NPCs, no monsters, no tokens, no compass roses, no scale bars, no text, no labels, no numbers, no watermarks.`
- **Grid mode:** `no grid` by default so VTT platforms (Foundry, Roll20, Owlbear Rodeo) apply crisp native grids; specify `square grid` or `hex grid` only when explicitly requested by the user.
