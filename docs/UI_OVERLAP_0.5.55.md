# UI overlap corrections — 0.5.55

Prepared from the public PS3/RPCS3 0.5.51 build for the five screenshots supplied on 2026-12-02. The user identifies RPCS3; the exact version shown in the pictures is unconfirmed.

- The Z-Crystal heading fits its plate. The existing nine compact effect names and cost-column separation remain present.
- The Full Upgrade Bonus panel uses short terrain labels and a separate `Barrier/Armor EN` label followed by the native `Halved` result. Its heading reads `Full Upg. Bonus`.
- The Mech Stats part-name column uses the existing font at 23 pixels. All 79 part-name records fit within 283 pixels. The complete name “Nyan-Nyan's Famous Tuna Bun” is retained in the review metadata; its compact display label is “Nyan-Nyan Sp. Tuna Bun”, where `Sp.` means specialty. Other part names keep their wording. IDs, effects, stats, icons and line pitch remain unchanged.
- All eight Team Setup support buttons fit; the longer labels become `Auto Setup`, `Auto Naming`, `Update Names` and `Search Options`. Both existing Team Setup/Next counter arrangements remain intact.
- All four shared AM/NT-D countdowns separate `Left:`, the native number and `turns`. Their original colon widgets are blank. Numeric fields are untouched; the conservative layout budget accommodates two digits.

The build also carries the reviewed Roger attack shout `Hyaah!` in place of `Damn it!`. Its voice cue, speaker binding and lifetime do not change.

The correction changes only EBOOT dictionary payloads, AID member 0, one RPW name allocation, one SRVC stored string and the title-version artwork. It preserves font archives and advance tables. The prepared image retains the public RPCS3 plain-ELF route; it is separate from the physical-PS3 0.5.54 diagnostic. The untranslated Scenario Chart recaps are outside this layout correction.

Reproduction uses `tools.review55_layout` (dry run, then `--apply`), `tools.review55_build` (dry run, then `--apply`), and `tools.verify_review55` (dry run, then `--apply`). The final readback compares all 4,803 text widgets with the current source plan, executes the nine changed native lookup cases, verifies the 79 part-name records and independently checks all 368 SRVC banks. A constructed preview uses the actual prepared font page; it is not a gameplay screenshot. Live navigation remains a user retest.

Existing installed UI files can conceal ISO-side changes. On this workstation, RPCS3 is registered to 0.5.51 but its installed AID archive matches 0.5.48/0.5.50. This does not establish which files produced the supplied screenshots. No installed files were changed during this work. The native install mapping is AIDDATAPACK.CPK → `INSCO/DATA0020.DAT`, RPW_DATA.CPK → `INSCO/DATA0014.DAT`, and EFFPS3.CPK → `INSCO/DATA0030.DAT`. Any future installation must verify those against the selected image; the separately investigated voice files, saves and trophies are not targets of this UI repair.

Prepare full-image Retro Trans routes from the original Japanese ISO, public 0.5.44 and public 0.5.51. Do not publish a release without the user's explicit consent. Existing Rei glossary edits are not part of this incremental build.
