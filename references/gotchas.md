\# Gotchas \& Anti-Patterns



Common generation bugs discovered during stress-testing, paired with the exact prompt fix to prevent them.



\## 1. Side-Profile Eggs

\- \*\*Symptom:\*\* Standing eggs (e.g., dragon eggs in a pedestal bowl) render lying flat or as an elongated side-profile oval, breaking the 90° top-down illusion.

\- \*\*Fix:\*\* Explicitly forbid the profile view: `viewed from directly above as a nearly round or slightly oval crown silhouette, NOT an elongated side-profile egg shape.`



\## 2. Statues \& Props Clipping Into Treasure

\- \*\*Symptom:\*\* In crowded rooms (treasuries, armories), pedestals and statues spawn on top of coin piles, chests, weapons, or rubble.

\- \*\*Fix:\*\* Require explicit floor buffers: `every statue and pedestal must stand strictly on clear, flat stone floor tiles with a small empty buffer zone around its base. Zero overlapping, stacking, or clipping.`



\## 3. Floating Spans Over Chasms

\- \*\*Symptom:\*\* Fallen pillars, planks, or bridges over cracks end in mid-air without a resting point, or fissures split right through standing columns.

\- \*\*Fix:\*\* `every fallen pillar, plank, or bridge must rest on two clear supports or lie completely flat on the floor; never split standing columns with a chasm seam.`



\## 4. Furniture Blocking Doorways \& Corners

\- \*\*Symptom:\*\* Bookshelves, chests, and cabinets creep onto doorframes, thresholds, or stair landings in tight interiors.

\- \*\*Fix:\*\* `keep wall furniture and chests flush against solid walls only, leaving clear buffer space away from doors, stairs, and thresholds.`



\## 5. Taut or Floating Ropes \& Asymmetric Pairs

\- \*\*Symptom:\*\* Mooring lines on boats look like rigid straight rods or detach from posts; paired items (oars, double gates, matching chairs) distort unevenly.

\- \*\*Fix:\*\* `ropes and mooring lines must attach cleanly to a post/ring with natural slack; paired props (oars, chairs, gates) must match in geometry.`



\## 6. Washed-Out Local Lights

\- \*\*Symptom:\*\* Candles and desk lamps cast almost no visible glow when wall torches or glowing ritual circles are present.

\- \*\*Fix:\*\* Declare the 3-tier light hierarchy explicitly (primary, secondary, local accent) and state that small lights must retain readable local halos.



\## 7. Inward "Well" Perspective Collapse

\- \*\*Symptom:\*\* Tall walls angle inward toward the center floor (shrinking playable border tiles and turning the room into a funnel/pit).

\- \*\*Fix:\*\* Lock `zero perspective distortion, no vanishing point, no inward well-like wall collapse.`



\## 8. Empty Void Borders

\- \*\*Symptom:\*\* Dungeon chambers sit inside a flat, unfinished black rectangle.

\- \*\*Fix:\*\* Always define outer context (dark bedrock/earth for dungeons; forest, cliffs, or water for exteriors).



\## Negative Layout Guard (Quick Append)

`negative layout: floating props, clipped pedestals, statues inside chests, overlapping entities, elongated side-profile eggs, perspective walls, blocked doorways, disconnected bridges.`



