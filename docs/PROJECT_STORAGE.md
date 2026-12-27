# Project storage — cleanup of 2026-12-27

Keep authored source, translations, glossary, screenshots, verification records,
local credentials and Git history. Generated full-game copies are disposable;
preserve their small metadata and the compact patches instead.

The completed cleanup removed **79,160 files / 93.55 GiB** and 437 empty
directories. A fresh scan measured **30.80 GiB**, including Git history,
retained originals and both hardware-test ISOs. The current candidate passed
all 25 focused tests and native verification again after cleanup.

The retained working set includes:

- The pristine PS3 extraction and prepared analysis inputs under `work/tengoku/`.
- The original Vita PKG, matching local license, encrypted extraction and
  decrypted baseline. Source-intake checks use both extracted inventories.
- PS3 build components for 0.5.51–0.5.54 and 0.5.59–0.5.62. These cover the
  Vita source baseline, hardware diagnostic, public build and current candidate.
- The 0.5.60 **Automatic** delivery, complete 0.5.62 delivery, relevant
  0.5.51–0.5.54 patches, and independent Vita 0.1.4 delivery/components.
- The independent 0.5.49 DLC delivery.
- Both 0.5.53 and 0.5.54 hardware-test ISOs. The diagnostic patch requires
  the exact 0.5.53 input, and the user's hardware investigation remains open.
- Vita 0.1.1 components required by the 0.1.4 builder, current hardware
  components, source-bound asset plans and diagnostic evidence.
- All incoming reports/screenshots, emulator saved data, tools and dependencies.

The cleanup removes superseded PS3 binaries, scratch images and backups,
abandoned `.release-build-*` staging, obsolete full-game UI staging, decoded
archive caches, old release payloads and generated Vita PKGs/direct deltas.
The old 0.5.60 pre-Automatic payload copy is removed; its corrected Automatic
delivery is retained. Historical JSON, text, log and image records remain at
their original paths, so an old folder containing `build.json` does not imply
its generated binaries are still present.

Only the obsolete installed game copy inside the project's isolated Vita
runtime is removed. Its runtime configuration, logs, saved data and credentials
outside that application directory remain. No external emulator installation,
original external PS3 ISO, GitHub release or shared Tools checkout is changed.

Complete public-line ISOs can be generated again with `tools.iso_write` from
the retained build components and pristine source, or with the matching
Retro Trans patch and original input. The ordinary 0.5.60/0.5.61/0.5.62 ISOs
were already absent at the start of this cleanup. Archive-member caches are
regenerated from the pristine source when the relevant tools need them.
Old historical build-specific verification may require rebuilding its pruned
outputs first; its recorded verification evidence is preserved.

The exact reviewed deletion list is local at
`work/output/cleanup/2026-12-27/plan.json`. The compact outcome and verification
record is `work/ui/project_cleanup_2026-12-27.json`.

For future maintenance, remove abandoned verification images after failed
patch runs and prune superseded complete game copies after sealing the next
delivery. Retain the current candidate, required parents and active hardware
diagnostic until those workflows no longer need them.
