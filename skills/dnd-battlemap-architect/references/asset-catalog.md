# Visual Asset Catalog

Curated benchmark maps and failed-generation anti-patterns bundled with `dnd-battlemap-architect`. Use this catalog when inspecting `assets/` to verify orthographic framing, lighting hierarchy, and common generation defects.

## Anti-Patterns (`assets/anti-patterns/`)

Failed AI generations illustrating exact defects forbidden by `SKILL.md`:

| File | Primary Defects Illustrated | Rule Enforced |
| --- | --- | --- |
| [01-characters-compass-side-profile-ovens.jpeg](../assets/anti-patterns/01-characters-compass-side-profile-ovens.jpeg) | Embedded NPCs/characters, compass rose, scale bar, front-elevation ovens, inward wall tilt, empty parchment margin | VTT Cleanliness, Anti-Profile, Outer Context |
| [02-white-void-inward-wall-collapse.jpeg](../assets/anti-patterns/02-white-void-inward-wall-collapse.jpeg) | Pure white void border, visible angled interior brick wall facades ("well" collapse), distorted barrel/door angles | Orthographic 90°, Outer Context |
| [03-side-profile-anvil-forge-tools.jpeg](../assets/anti-patterns/03-side-profile-anvil-forge-tools.jpeg) | Side-profile anvil, 3/4 forge dome, front-facing wall tool racks, floating/disconnected bellows tube, tilted walls | Anti-Profile, Grounding & Linkages |
| [04-severe-well-perspective-void-border.jpeg](../assets/anti-patterns/04-severe-well-perspective-void-border.jpeg) | Extreme inward "well" perspective collapse, side-profile fireplace & windows, detached center wall stub, empty parchment border | Orthographic 90°, Structural Integrity, Outer Context |

## Reference Benchmarks (`assets/references/`)

Approved top-down VTT cartography benchmarks illustrating target composition, lighting, elevation, and framing.

> **Note:** Several third-party reference images contain creator Patreon watermarks or square grids for archival attribution. Never reproduce watermarks or text in generated maps, and default to `no grid` unless requested.

| File | Setting / Biome | Key Techniques to Emulate |
| --- | --- | --- |
| [cozy-cauldron-tavern-25x25-v0-bx.jpg](../assets/references/cozy-cauldron-tavern-25x25-v0-bx.jpg) | Tavern interior + courtyard (`25x25`) | Crisp 90° wall top caps (zero inward collapse), grounded furniture flush to walls, clear thresholds, warm hearth + lantern hierarchy |
| [shardfall-22x33-v0-l0hfm858qizf1.jpg](../assets/references/shardfall-22x33-v0-l0hfm858qizf1.jpg) | Arcane crystal ritual pit in forest (`22x33`) | Strong primary arcane light contrast, stepped elevation rings, fallen tree cover, dense natural perimeter framing |
| [forest-crossroads-battlemap-24x4.jpg](../assets/references/forest-crossroads-battlemap-24x4.jpg) | River gorge with suspension & stone bridges | Multi-level cliff elevation, semi-transparent water with foam and bridge shadows, firmly anchored bridge spans |
| [A_New_Clouds_Variant_for_our_Rickety_Rope_Bridge_Map.jpg](../assets/references/A_New_Clouds_Variant_for_our_Rickety_Rope_Bridge_Map.jpg) | High-altitude rope bridge over clouds | Clean choke-point geometry, missing-plank hazard readability, firmly staked anchor posts on both cliff ledges |
| [DnD_5E_Battle_Maps___Mermaid_Coast___Hand-Painted___High_Quality_Maps___Darkest_Maps.jpg](../assets/references/DnD_5E_Battle_Maps___Mermaid_Coast___Hand-Painted___High_Quality_Maps___Darkest_Maps.jpg) | Coastal cliffs, ruins & wooden pier | Semi-transparent surf with foam and submerged rocks, tiered elevation steps, painterly dark-fantasy texture |
| [desert-hideout-battle-map-26x39.jpg](../assets/references/desert-hideout-battle-map-26x39.jpg) | Desert canyon hideout with giant ribs (`26x39`) | Organic rock choke points, ambush cover pockets, large grounded landmark bones with crisp contact shadows |
| [desert-outlaw-camp-40x30-v0-87kc.jpg](../assets/references/desert-outlaw-camp-40x30-v0-87kc.jpg) | Desert outlaw camp + fortified hall (`40x30`) | Indoor/outdoor combined encounter, top-down canvas tents with radial guy ropes, warm campfire lighting contrast |
| [Skeleton_Field_Map_25x50.jpg](../assets/references/Skeleton_Field_Map_25x50.jpg) | Terraced hills & colossal skeleton (`25x50`) | Clear terraced cliff contours, vertical sightlines, winding tactical paths around environmental cover |
| [lm2d00f8eze71.jpg](../assets/references/lm2d00f8eze71.jpg) | Countryside barn & pasture | Razor-thin orthographic wall caps, clean open doorway clearance, natural stream and tree-line perimeter |
