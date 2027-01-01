# Gotchas & Anti-Patterns

Common AI battlemap generation bugs discovered during stress-testing (including real ChatGPT / Whisk failure captures), paired with visual anti-pattern evidence and exact prompt fixes.

## 1. RPG Maker / 2.5D Oblique 65°–75° Tilt & Vertical Facades

- **Symptom:** Even when prompted for `"top-down orthographic"`, models drift into an **RPG Maker / 2.5D JRPG** oblique camera (~65°–75°) — technically parallel (no vanishing point), yet exposing front-facing wall shelves with standing bottles, upright arched doors with rings, standing vertical pillars, visible table legs, vertical railing balusters, boxy tile layouts, and glossy varnished wood.
- **Visual evidence:**
  - [05-oblique-25d-vertical-facades.jpg](../assets/anti-patterns/05-oblique-25d-vertical-facades.jpg) — front-facing back-bar shelf & barrel spigots, standing vertical wooden pillars, upright arched doors, visible table/bench legs, sterile mirror symmetry, and glossy varnished wood.
  - [06-broken-multifloor-balcony-street-door.jpg](../assets/anti-patterns/06-broken-multifloor-balcony-street-door.jpg) — front-facing vertical balcony balusters, upright arched bedroom door, and glossy oblique tile-game shading.
- **Fix:** Explicitly ban anything related to **RPG Maker** AND lock a horizontal 90° blueprint section cut with 2D pen-and-ink watercolor style:
  `Under NO circumstances use anything related to RPG Maker (NO RPG Maker style, NO RPG Maker tilesets, NO RPG Maker sprites, NO 2.5D JRPG oblique camera tilt). Flat 2D architectural floorplan map viewed from a dead-vertical 90-degree zenith camera (horizontal blueprint section cut), ZERO visible vertical wall facades, ZERO front-facing shelves, upright arched doors, vertical pillar shafts, table legs, or railing balusters. Flat 2D hand-drawn pen-and-ink and matte watercolor tabletop RPG battlemap illustration with crisp fine dark ink outlines and flat translucent directional drop shadows, zero specular sheen.`

## 2. Hallucinated Destruction, Unrequested Breaches & ASCII Layout Drift

- **Symptom:** The model invents a broken/collapsed wall (`X`) and piles of scattered rubble inside an intact working tavern/building (just because `X` exists in the legend or Variant 3 says "Hazard"), OR during Stage 2 it improvises extra doors on solid walls (e.g., adding a north back door where the ASCII has solid `#`), moves stairs/balconies, or blows a 1-tile opening into a ruined corner.
- **Fix:**
  1. **Stage 1:** Never insert `X` (breach/collapse) unless the user explicitly requested ruins, damage, or a breach; for Variant 3 in intact buildings, use setting-appropriate hazards (raised stage, balcony, hearth/firepit, trapdoor).
  2. **Stage 2:** Perform a strict zone-by-zone translation of the approved ASCII. Explicitly declare exact door count/sides AND which walls have **ZERO doors** (`north, east, and west exterior walls are 100% solid with ZERO doors`). If no `X` is in the ASCII, explicitly write: `All exterior and interior walls are 100% intact, continuous, and undamaged — ZERO breaches, ZERO wall holes, ZERO crumbling stone, ZERO rubble piles.`

## 3. Broken Multi-Floor Continuity & Impossible Stairs

- **Symptom:** On 2nd-floor / mezzanine maps, the generator accidentally clones the ground-floor street doorway and porch onto Floor 2, places isolated staircases dead-ending into blank exterior walls or mid-air, or shifts columns/railings out of alignment with Floor 1.
- **Visual evidence:**
  - [05-oblique-25d-vertical-facades.jpg](../assets/anti-patterns/05-oblique-25d-vertical-facades.jpg) — both left and right staircases terminate dead against the top wall with no upper landing or exit.
  - [06-broken-multifloor-balcony-street-door.jpg](../assets/anti-patterns/06-broken-multifloor-balcony-street-door.jpg) — ground-floor front double doors and stone steps remain drawn at the bottom of the 2nd floor, stairs are detached from the mezzanine walkways, and the central bridge ignores Floor 1 pillar positions.
- **Fix:** Lock multi-floor continuity explicitly: `match the exact outer footprint, stair landing coordinates, and load-bearing columns of Floor 1; every staircase must connect two real walkable landings; NEVER draw ground-floor street doors or porches on upper floors; darken and mute any lower-floor area visible through balcony cutouts.`

## 4. Side-Profile Vertical Objects (Eggs, Ovens, Anvils, Fireplaces)

- **Symptom:** Standing objects (dragon eggs in bowls, bakery ovens, blacksmith anvils, stone fireplaces, wall tool racks) render in front/side profile or 3/4 elevation inside a top-down room, breaking the 90° nadir illusion.
- **Visual evidence:**
  - [01-characters-compass-side-profile-ovens.jpeg](../assets/anti-patterns/01-characters-compass-side-profile-ovens.jpeg) — row of arched ovens drawn in front elevation.
  - [03-side-profile-anvil-forge-tools.jpeg](../assets/anti-patterns/03-side-profile-anvil-forge-tools.jpeg) — anvil, forge dome, and hanging wall tools drawn in side/front profile.
  - [04-severe-well-perspective-void-border.jpeg](../assets/anti-patterns/04-severe-well-perspective-void-border.jpeg) — fireplace and windows rendered upright on angled wall facades.
- **Fix:** Explicitly forbid profile views and describe the top-down crown silhouette:
  `viewed strictly from directly above (90-degree top-down cross-section / crown silhouette), NOT side-profile or 3/4 elevation; standing eggs as a nearly round or slightly oval crown silhouette, NOT elongated side-profile egg shape.`

## 5. Inward "Well" Perspective Wall Collapse

- **Symptom:** Exterior walls angle inward toward the center floor, exposing tall interior wall facades that eat into playable perimeter squares and turn rooms into funnels.
- **Visual evidence:**
  - [02-white-void-inward-wall-collapse.jpeg](../assets/anti-patterns/02-white-void-inward-wall-collapse.jpeg) — all four walls visibly taper inward with exposed brick side faces.
  - [04-severe-well-perspective-void-border.jpeg](../assets/anti-patterns/04-severe-well-perspective-void-border.jpeg) — severe funnel distortion on all wooden walls and windows.
- **Fix:** Lock `strict 90-degree straight-down nadir architectural floorplan, zero perspective distortion, no vanishing point, no inward well-like wall collapse; walls shown strictly as clean thin flat top caps with tight floor drop shadows.`

## 6. Characters, NPCs, Compass Roses & Scale Bars on VTT Maps

- **Symptom:** Image generators default to old-school tabletop cartography clichés — baking in NPCs, compass roses (`N/S`), scale bars, or corner labels — which ruins VTT token playability.
- **Visual evidence:**
  - [01-characters-compass-side-profile-ovens.jpeg](../assets/anti-patterns/01-characters-compass-side-profile-ovens.jpeg) — four bakers drawn on the floor, a compass rose in the top-right corner, and a scale bar in the bottom-left.
- **Fix:** Explicitly include `strictly no characters, no NPCs, no creatures, no tokens, no compass roses, no scale bars, no text, no labels, no numbers, no watermarks.`

## 7. Empty White, Black, or Parchment Void Borders (or Boxed-In Cramming)

- **Symptom:** Buildings and dungeon chambers sit isolated inside a blank flat background, or a building box fills 95% of the canvas with barely a sliver of exterior context.
- **Visual evidence:**
  - [02-white-void-inward-wall-collapse.jpeg](../assets/anti-patterns/02-white-void-inward-wall-collapse.jpeg) — harsh pure white void outside the walls.
  - [01-characters-compass-side-profile-ovens.jpeg](../assets/anti-patterns/01-characters-compass-side-profile-ovens.jpeg) and [04-severe-well-perspective-void-border.jpeg](../assets/anti-patterns/04-severe-well-perspective-void-border.jpeg) — flat empty parchment margin around the structure.
  - [05-oblique-25d-vertical-facades.jpg](../assets/anti-patterns/05-oblique-25d-vertical-facades.jpg) — building jammed tightly against left, right, and top canvas edges.
- **Fix:** Always define generous outer framing context (`surrounded outside by dark stone bedrock and fractured rock` for dungeons; `generous dirt yard, trees, cobblestone street, grass, boulders, or water framing the building` for exteriors).

## 8. Statues & Props Clipping Into Treasure or Rubble

- **Symptom:** In dense rooms (treasuries, armories, vaults), pedestals and statues spawn on top of coin piles, chests, weapons, or scattered bricks.
- **Fix:** `every statue, pedestal, chest, and furniture piece must stand strictly on clear, flat floor tiles with a small empty buffer zone around its base. Zero overlapping, stacking, or clipping.`

## 9. Floating Spans, Disconnected Walls & Chasm-Split Columns

- **Symptom:** Fallen pillars, planks, or bridges over chasms terminate in mid-air without resting supports, fissures cut through standing columns, or interior wall segments float disconnected from doorways.
- **Visual evidence:**
  - [04-severe-well-perspective-void-border.jpeg](../assets/anti-patterns/04-severe-well-perspective-void-border.jpeg) — floating center partition stub detached from walls and doorway logic.
- **Fix:** `every fallen pillar, plank, or bridge must rest on two clear supports or lie completely flat on the floor; never split standing columns with a chasm seam; all walls must connect cleanly with deliberate doorways.`

## 10. Furniture Blocking Doorways & Thresholds

- **Symptom:** Bookshelves, barrels, chests, and cabinets creep across doorframes, thresholds, or stair landings in tight interiors.
- **Fix:** `keep wall furniture and chests flush against solid walls only, leaving clear open floor buffer space around all doors, stairs, and thresholds.`

## 11. Taut or Floating Ropes & Asymmetric Paired Props

- **Symptom:** Mooring lines on boats, bridge ropes, or bellows attachments render as rigid floating rods or detach from posts; paired objects (oars, double gates, chairs) warp unevenly.
- **Visual evidence:**
  - [03-side-profile-anvil-forge-tools.jpeg](../assets/anti-patterns/03-side-profile-anvil-forge-tools.jpeg) — awkwardly floating bellows nozzle disconnected from the forge body.
- **Fix:** `ropes, tethers, and mechanical linkages must attach cleanly to posts, rings, or fixtures with natural slack; paired props (oars, chairs, gates) must match in geometry.`

## 12. Washed-Out Local Lights

- **Symptom:** Candles, lanterns, and desk lamps lose all visible glow when bright torches, hearths, or glowing ritual circles are present.
- **Fix:** Explicitly declare the 3-tier light hierarchy (primary, secondary, local accent) and require tight, readable halos around small light sources.

## Negative Layout & Style Guard (Quick Append)

```text
negative layout: anything related to RPG Maker, RPG Maker style, RPG Maker tileset, RPG Maker sprites, 2.5D JRPG oblique camera tilt, 3/4 angled perspective, isometric projection, visible vertical wall facades, front-facing wall shelves or bottle racks, upright arched doors with visible handles, standing vertical pillar shafts, visible table legs or chair backs, front-facing balcony balusters, glossy varnished wood, plastic sheen, specular highlights, volumetric neon orange glow, airbrushed shading, unrequested wall breaches or crumbling ruins, unrequested rubble piles, extra doors on solid walls, unrequested balconies or stairs, floating props, clipped pedestals, statues inside chests, overlapping entities, elongated side-profile eggs, side-profile anvils or ovens, inward well-like wall collapse, blocked doorways, stairs dead-ending into walls, ground-floor street door on an upper floor, disconnected bridges, empty void borders, characters, NPCs, tokens, compass rose, scale bar, text, watermarks.
```
