# Scenario Chart and battle captions — 0.5.59

This candidate translates all **220 Scenario Chart entries**: 108 in Jigoku-hen and 112 in Tengoku-hen. These include 206 story recaps and all 14 route-choice entries. The original 257 stage/branch bindings, order and titles are preserved. The two independently assembled prologue prefixes also translate.

Three translation batches (80, 80, 60) received independent source-based meaning review. Source hashes bind every translation to the original bounded record. English preserves the complete recap and semantic paragraphs. Newly encountered names are bound in the glossary after meaning review; the source variant for Anti-Spiral's named technique uses the established **Multiverse Labyrinth** spelling. Colony Ariel remains explicitly marked as a proposed direct transliteration.

The chart's native draw passes the whole body directly to the text routine. Rebuilt records therefore grow freely with explicit terminators, 32-byte alignment and rewritten absolute next-record offsets. Six original bodies lack a terminator; extraction is bounded by the next record, never a search across records. Only CPK members 4 and 5 change.

The summary call alone uses a 30×34 glyph quad and 36px line pitch. The measured wrap budget is 992 font units: the longest line ends by native x1122, and 12 rows end by y654, inside the original x1128/y656 limits. Existing glyph shapes, advances and the complete font archive stay unchanged. Constructed actual-font previews are evidence of layout, not live RPCS3 captures.

Riddhe's reported `traito` cutoff came from a native 134-byte caption field, not missing source text. The unbounded final copy wrote beyond that field and the following native flag stores truncated the visible caption. The original constructor reproduces the exact screenshot ending. Oversized captions now pass short deterministic keys through that field; the existing draw hook resolves the full text in permanent relocated storage. The 370 source strings share 339 distinct complete captions. Voice cue selection, rule arrays, actor state and adjacent context are preserved. Four channel cases and all 339 full draw payloads execute in the native-code harness.

The build carries sealed 0.5.58 and its earlier UI/name/story fixes. It targets the established plain-ELF **RPCS3** route. The separate physical-console voice investigation is still unresolved. No emulator installation or GitHub publication is performed by these tools.

Build: `python -m tools.review59_build` (dry run), then `--apply`.

Readback: `python -m tools.verify_review59` (dry run), then `--apply` for preview/evidence files. The tools independently decode all packaged recaps, execute 257 native stage traversals and 220 body draws, check caption keys and preserve inherited lookups. Focused SRVC/hook regressions: `python -m unittest tests.test_srvc tests.test_ui_hook`.

Delivery preparation uses the official Retro Trans 0.5.4 SDK and verifies routes from the original Japanese ISO and public 0.5.44/0.5.51. Publication requires fresh explicit consent under AGENTS.md. Final delivery identities and validation are recorded in `work/ui/local_release_0.5.59.json` once sealing completes.

Installed data targets are read from the original native installation records and documented in `work/ui/review59_cache_files.json`. Existing installed archives may hide disc changes; do not delete saves, trophies, DLC or unrelated voice assets. The preparation tools do not alter any installed files.

For an RPCS3 retest, close the game and back up installed game data before requesting a reinstall. Compare the nine targets in the cache map; the new chart target is `dev_hdd0/game/BLJS10299_DATA/USRDIR/INSCO/DATA0091.DAT`. Keep the existing distinction between the decoded stage cache CPK and disc SDAT. Retest the first Tengoku prologue, a long Jigoku recap, route choices, both prologue prefixes and Riddhe's complete battle caption.

The 5,290,917,888-byte ISO passes all 82 files through both directory trees. SHA-256: `b46d34e88fb012d5743ab18586c8819726f8d935b559b522b9a0f461eb906471`.

Official Retro Trans 0.5.4 verifies all three complete-image round trips and confirms that every input remains unchanged. Patch sizes: 205,099,883 bytes from the original Japanese ISO, 22,577,222 bytes from public 0.5.44 and 22,225,410 bytes from public 0.5.51. The six sealed files are in `work/output/releases/0.5.59/artifacts`, with BUILD-MANIFEST.json, VALIDATION.json and SHA256SUMS.txt. Source identity is recorded in the manifest; publication still requires fresh explicit consent for 0.5.59.
