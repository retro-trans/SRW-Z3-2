# 0.5.61 — replay, carry-over, naming and sound layouts

Prepared from public PS3/RPCS3 0.5.60 for the four screenshots reported on
2026-12-08. Public delivery requires separate approval for this version.

- **Replay Bonuses:** wrap the complete carry-over explanation inside the
  header. Give the colored 15-level phrase its own measured position. Separate
  all three playthrough labels from the native percentages, remove literal
  quotation marks/padding, and wrap the full part rule without a duplicate
  colored phrase. Cover both native replay-panel variants.
- **Power Parts carry-over:** fit the title, Selected/Limit counters, Owned/
  Carry column headings and category legend. Reduce the shared long-name
  list template's glyph quad to accommodate the complete existing part names,
  including Nyan-Nyan Sp. Tuna Bun. Keep icons, values and row spacing.
- **Name entry:** give Name/Nickname their own interval before the input
  cells. Replace the unsupported standalone separator with a drawable blank;
  preserve the editable names, limits and input controls.
- **Sound settings:** replace missing bullet glyphs with measured invisible
  padding, preserve every row in all four native settings variants, and
  separate Maximum Break BGM from its choices. The compact Mech Theme and
  User Theme labels retain the existing detailed help and option values.

The patch binds 35 original widget records by string and record hashes.
Replay line spacing is adjusted per bound widget. The underlying font archive,
letter shapes, advances, dialogue, voices, stage data, numeric elements and
gameplay values are unchanged. The 0.5.54 CFW diagnostic is a separate build;
this candidate continues the RPCS3 public line. Vita remains at 0.1.4.

Validation: all 4,803 packaged widgets match a fresh UI rebuild; 21 focused
tests pass, including line-pitch bounds and stale-source guards. Two input
encoding cases execute the native separator lookup; all 47 inherited UI
lookup cases and 750 operation-heading cases pass. The four actual-font
projections under `work/ui/0.5.61/` are constructed layout evidence, not
screenshots from a running game. Live confirmation remains pending.

The delivery is prepared for Retro Trans Automatic using registered BLJS10299,
with original-Japanese and public 0.5.60 source routes. Existing 0.5.51 users
can follow the registered 0.5.60 route before upgrading. No direct 0.5.44
upgrade is added. Original game images, installed data and saves are preserved.

Evidence: `work/ui/review61_verified_0.5.61.json`; the final image and patch
round-trip identities are recorded in `work/ui/local_release_0.5.61.json`
after delivery verification. No release is created by the build tools.

The final 5,290,917,888-byte ISO has SHA-256
`23c2e2d148b1a14fcb3455b83bfc58cffe009c1e9ce1f9e5d4fdbce6710373b7`.
All 82 files pass readback through both ISO trees. Both Retro Trans patches
reconstruct that exact image; the update from 0.5.60 is **22,054 bytes**.
Candidate catalog import, registered-package gates and Automatic route planning
pass. Unchanged Vita 0.1.4 archives and profiles are included as versioned
mirrors, preserving its existing Automatic entry.
