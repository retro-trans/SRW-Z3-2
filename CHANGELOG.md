# Changelog

## 0.5.62 combined release — 2026-12-28

- Combine the verified PS3 original and 0.5.60 patches with all 32 PS3 DLC patches and the unchanged Vita 0.1.4 deliveries. Retro Trans Tools 0.5.30 adds folder recognition for NPJB00692. See [the release instructions](docs/RELEASE_0.5.62.md).

### Tengoku PS3 DLC Automatic mode — 2026-12-28

- Added installed-folder detection and registered all 32 packs in the Retro Trans Tools development branch. Automatic opens PS3 DLC for NPJB00692 and searches retro-trans/SRW-Z3-2 for the matching English base.
- Tested with local release metadata and catalog pins for 0.5.60 and 0.5.62. All 64 files matched the prepared English copies byte for byte. Public Tools users still need the matching local ZIP until the app update and DLC assets are published.

### Tengoku PS3 DLC for 0.5.60 and 0.5.62 — 2026-12-28

- Matched all 32 incoming ZIPs by SHA-256 against the translated workset. Rebuilt 24 scenarios and eight gifts with 4,666 dialogue and narration records, 32 titles, 16 conditions and 146 team names. Applied current Rei Ayanami wording in DLC2313 and DLC2320. Preserved Premium Present for DLC2334 when resolving its placeholder.
- Prepared separate local Retro Trans PS3 DLC bundles under `work/output/english-dlc/<base version>/`. Select the matching ZIP in the PS3 DLC tab with the original installed EDAT folder and English base. The English subfolder contains the verified output for all packs. Only replace corresponding installed EDAT files after backup.
- Verified 32 full round trips per version using extracted base files, mixed original/current subsets and wrong-base rejection. Local ZIP selection is required because the checked Tools build limits online DLC discovery to Jigoku. No installation, publication or gameplay test.

### Project storage maintenance — 2026-12-27 (no game build)

- Remove 79,160 generated files and 437 empty directories, freeing 93.55 GiB. Prune superseded builds, scratch ISOs, unfinished verification staging, obsolete UI/game copies, generated Vita packages, old release payloads and archive caches. A fresh scan measures 30.80 GiB including Git.
- Retain authored source/translations/glossary, all screenshots and metadata, original PS3/Vita inputs and local credentials, required working builds, both hardware-test ISOs, the 0.5.60 Automatic and 0.5.62 deliveries, independent Vita 0.1.4 and DLC delivery, and saved data. Preserve all tracked files and Git history; no external installation or public release changes.
- Repeat the 25 focused tests and native 0.5.62 verification after cleanup. Record the exact local deletion plan and compact storage report; document retained dependencies and regeneration in `docs/PROJECT_STORAGE.md`.

## 0.5.62 — 2026-12-16 (complete emblem footers; prepared locally)

- Reproduce the untranslated Combat Record footer: the native menu constructs a requirement/newline/effect string, while the existing dictionary covers only individual fields. Translate all five emblem combinations for obtained/unobtained states and both drawer input encodings.
- Preserve the project's established requirements and effects, including Silver's non-stacking rule and Gold's Luck stacking rule. Use complete footer-specific “kills” phrasing to fit the two longer effects in one row at the original 28px size; the longest measures 798px within the 860px budget. Keep the native constructor, tables, ownership rules, thresholds, font and panel geometry unchanged.
- Carry all prepared 0.5.61 fixes and preserve its UI archive byte-for-byte. Pass 25 focused tests, 20 native emblem construction/draw cases, two invalid-selector checks, 47 inherited UI lookups and 750 heading cases. Inspect the five-emblem actual-font projection. Live RPCS3 confirmation and publication remain pending.
- Verify all 82 ISO files through both filesystem trees. Both official Retro Trans patches reconstruct the same 5,290,917,888-byte image, SHA-256 `dd4ed255043b0d4be49047f1bd29394bf1fcf0c4a9a30f71f3696b45bc214208`; the public 0.5.60 update is 22,569 bytes. Pass registered-package publication checks and local candidate Automatic plans from original, 0.5.60 and 0.5.51 through 0.5.60. Preserve the removed 0.5.44 route and six unchanged Vita 0.1.4 files. Seal the eleven-file delivery and nine installed-file mappings. No release or catalog has been published.

## 0.5.61 — 2026-12-08 (four UI panels; prepared locally)

- Fit both Replay Bonuses variants, preserve all explanation words and the colored 15-level phrase, separate percentages from playthrough labels, and remove duplicate highlights and literal quote/padding artifacts.
- Fit part carry-over headings/counters/category labels and the shared long-name list template. Separate Name/Nickname from editable input cells and replace the missing standalone separator glyph with measurable blank space. Preserve names, quantities, limits and icons.
- Fit Maximum Break BGM choices and all four native sound-settings variants; replace unsupported bullet glyphs with measured invisible padding while retaining line spacing, detailed help and actual options.
- Carry sealed public 0.5.60 without changing fonts, advances, stage or voice data. Compare all 4,803 fresh/packaged widgets, pass 21 focused tests, execute two separator encoding cases, 47 inherited UI lookups and 750 heading cases, and inspect four actual-font projections. Live RPCS3 confirmation and release publication remain pending.
- Verify all 82 ISO files through both filesystem trees. Both official Retro Trans routes (original and public 0.5.60) reconstruct the same 5,290,917,888-byte image, SHA-256 `23c2e2d148b1a14fcb3455b83bfc58cffe009c1e9ce1f9e5d4fdbce6710373b7`; the 0.5.60 update is 22,054 bytes. Pass registered-package publication gates and candidate Automatic plans, including the existing 0.5.51 chain through 0.5.60. Include six unchanged Vita 0.1.4 files in the 11-file delivery; preserve the removed 0.5.44 route. Seal local metadata and nine installed-file mappings without publishing or modifying an emulator installation.

### Hardware-test evidence — 2026-12-08 (no new build)

- Record the user's Simon intro-demonstration photographs: two complete ordinary captions and the matching portrait. Bind them to nonempty SRVC bank 134, attack/counterattack cue 0x4826 and weapon cue 0x489B; verify their cue fields match the original in the prepared 0.5.54 data.
- Document that the diagnostic overlay appears only on fallback captions. Preserve original photographs locally and distinguish expected file-derived numbers from hardware observations. The user confirms the prepared 0.5.54 diagnostic ISO and audible Simon speech: captions and pilot voice work in this intro sequence. Other battles and the original failure cause remain unverified; no game binary, installed data or public delivery changes.

### 0.5.60 delivery revision — 2026-12-07 (Automatic and Vita inclusion)

- At the user's request, register PS3 BLJS10299 and expose the original / public 0.5.51 routes to 0.5.60 through Retro Trans Automatic. Remove the direct 0.5.44 upgrade from the current release's manifest, validation, checksums and assets; preserve historical releases and the original preparation seal.
- Include unchanged Vita 0.1.4 PKG/rePatch archives, profiles, validation and instructions in the same public release, with versioned external filenames. Vita Automatic retains its established 0.1.4 entry, preserving independent platform versions and original-PKG identity.
- Validate the revised package with the current Tools publication gate. Preserve both retained PS3 patch bytes, target ISO hash, all Vita payload bytes and the immutable game-build tag. No new game build or Tools app build.
- Verify all 11 public asset sizes/digests, re-download the hosted release through the current catalog importer, and pass the public catalog workflow. Exercise the actual client refresh against the published catalog: both supported PS3 inputs select 0.5.60, while Vita PKG/rePatch selects 0.1.4. Record `work/ui/public_release_0.5.60_automatic.json` and preserve the initial publication record separately.

## 0.5.60 — 2026-12-07 (six screenshot checks and all operation headings; published)

- Check Riddhe's source direction against 80 story rows and ten neighbors. Use “So you're coming at me, Banagher!”; the proposed “Here I come” would reverse the approaching actor. Change only the bound story block, preserving controls and unrelated script bytes.
- Keep canonical Monica / Monica Lange. Reproduce the name-encoding flag overwrite from her 135-byte caption; the inherited relocation restores the correct name lookup. Confirm Doctrine's reported caption and label belong together, while the long caption corrupts the portrait identity. Verify the inherited fix for the complete “beasts!” ending with native name/identity/audio-state cases.
- Wrap Doctrine's flames/Baal caption into two complete control-safe lines, preserving all words and native voice cues. Synchronize the active source, worksheet and English-only repository copies.
- Translate every assembled operation-stage heading from all 375 native records in both text encodings: 750 native formatter/lookup cases, 320 distinct draw keys. Cover final episodes, prologues, epilogues, branches, DLC and special stages; add eight missing auxiliary display labels without changing game identifiers or native title tables. Carry all 220 translated chart entries and sealed 0.5.59 fixes.
- Pass 50 focused SRVC, hook, dialogue and mission tests. Independent packaged readback, actual-font preview, native cases, ISO verification and official Retro Trans delivery are tracked in the release evidence. Live RPCS3 confirmation remains pending; no installed game data changes.
- Verify all 82 files through both ISO directory trees. The 5,290,917,888-byte target has SHA-256 `6d528c1d795add32d1413a59b79578a5d0d2edb8e4531729310e46f1ddf83afa`. All three official Retro Trans 0.5.4 routes from the original, 0.5.44 and 0.5.51 reconstruct the same image and preserve inputs. Seal six delivery files and nine native cache mappings; the update from 0.5.51 is 22,232,942 bytes. No installed game data changes.
- At the user's explicit request, publish [v0.5.60](https://github.com/retro-trans/SRW-Z3-2/releases/tag/v0.5.60) as the latest RPCS3 release. Verify all six GitHub asset sizes and SHA-256 digests against the immutable local seal before publication, record the public release/tag identities, and update the project download link. Preserve the existing Vita 0.1.4 release and assets. Publication evidence is in `work/ui/public_release_0.5.60.json`.

### 0.5.59 follow-up verification — 2026-12-07 (no new game build)

- Investigate the public 0.5.51 screenshot showing Holy Advent's name/voice with Hibiki's previous portrait. Reproduce the exact visible cutoff at “... and” for source-bound battle string `33:3753`. Its 147-byte displayed caption overruns the 134-byte native field, corrupting the speaker identity at context+0x103c after the audio cue is submitted.
- Execute the unchanged native identity handoff at 0x14884c/0x148858. Confirm corrupt identities in 32 original cases and correct fixture identities/full text in 32 packaged 0.5.59 cases across four channels and eight prepared speaker slots. Recheck all 339 relocated captions and the existing three Retro Trans artifacts. Actual portrait retention/rendering remains a live RPCS3 check; this is a native-state reproduction, not a gameplay capture.
- Preserve the sealed ISO, patches and release metadata. Add the reported screenshot and a separate reproducible regression audit; no new release or emulator installation is created.

## 0.5.59 — 2026-12-02 (complete Scenario Chart and safe battle captions; prepared locally)

- Translate all 220 Scenario Chart entries across Jigoku-hen and Tengoku-hen, including 206 recaps and all 14 route choices. Independently review three source-bound batches and preserve every stage/branch binding, title and semantic paragraph. Add researched glossary terms and translate the native prologue prefixes.
- Grow both chart tables freely with bounded extraction, explicit terminators and rebuilt record links. Adjust only the summary call's glyph size and line pitch so complete English fits the measured panel. Preserve ordinary glyph shapes, advances and the font archive.
- Reproduce Riddhe's exact `traito` cutoff in the native constructor. Prevent its 134-byte caption field from overflowing by resolving short keys to complete relocated captions; cover all 370 oversized source strings (339 distinct texts), preserving voice cues, selection rules and adjacent state. Carry sealed 0.5.58 fixes.
- Native harness checks cover all 257 chart stage variants, 220 full body draws, 339 caption payloads and four caption channels. Independent packaged readback, ISO checks and official Retro Trans validation are recorded in the release evidence. Live RPCS3 confirmation and GitHub publication remain pending.
- Pass 34 focused SRVC/hook regression tests and 47 inherited native lookups. Independently decode all 220 packaged summaries and verify all 370 packaged caption keys. Inspect three actual-font constructed previews. Verify all 82 ISO files through both trees; the 5,290,917,888-byte target has SHA-256 `b46d34e88fb012d5743ab18586c8819726f8d935b559b522b9a0f461eb906471`. Official Retro Trans 0.5.4 round trips from the original, 0.5.44 and 0.5.51 reproduce that image without changing inputs. Seal six delivery files and nine native cache mappings; the update from 0.5.51 is 22,225,410 bytes. No emulator installation, GitHub release or draft is created.

## 0.5.58 — 2026-12-02 (scene heading and canonical names; prepared locally)

- Check Clouseau's killing-intent line against 80/80 surrounding Japanese rows; its meaning and descriptive fragments are accurate, so retain the English. Review 80/80 rows around the Merida Island heading and split it into two portrait-safe centered lines, preserving Mithril, the full Western Pacific Fleet name, HQ and Office. Execute the shipped centering helper at 28px and 32px without changing ordinary glyphs.
- Use Absolute Defense System and Psycho-Frame in the requested ability labels. Synchronize Psycho-Frame in active glossary/UI copies, 17 story records, Library prose and three battle captions. Preserve the separate canonical Psyco Waves term.
- Compile the previously authored unqualified Rei Ayanami correction into 36 story records, the pilot display, Library short name, speaker lookup and all four numbered states of the affected mission condition. Preserve explicitly qualified full/given names, actor identities, voice cues and selection rules. Repoint the unqualified pilot field instead of overwriting a shared qualified-name payload.
- Carry all 0.5.55–0.5.57 fixes. Pass 57 focused tests, all 4,803 fresh widget comparisons, 47 native lookup executions, 54 compiled story records, 19 Library records, three battle-caption strings and independent checks of all 368 voice banks. The stage passes a full SDAT decrypt round trip. Inspect the actual-font preview; live RPCS3 confirmation and GitHub publication remain pending.
- Verify all 82 ISO files through both directory trees. The 5,289,738,240-byte image has SHA-256 `2b0ad1cfdf01a6bf25c56a2757cab0a4d693e745a513b2ea756a1c8fc587e165`. Official Retro Trans 0.5.4 round trips from the Japanese original, public 0.5.44 and public 0.5.51 reproduce the same image and preserve all inputs. Seal six delivery files, including the 21,056,443-byte update from 0.5.51, with eight native installed-cache mappings. No GitHub release or draft is created.

## 0.5.57 — 2026-12-02 (compact Sub Order and Team Setup panels; prepared locally)

- Separate Sub Order's total capacity and remaining count with Slots/Left captions and a source-bound capacity-number endpoint. Preserve all values, numeric styles, digit limits and row spacing; execute twelve native number-placement cases through each displayed digit range.
- Match the mini pilot cards' SKL/DEF/EVD/HIT captions to the existing one-cell CQB/RNG alphabet. Fit mini mech cards with Arm./Mob./Hit, an Upgrades heading, and MV movement captions in small caps and both footer templates. Fit the complete Mech/Wpn Upg command at a 25px quad. Preserve the already compact larger training cards.
- Bind ten text widgets and one numeric element to their source fingerprints. Update four exact runtime card-text lookups to the same compact captions. Carry every sealed 0.5.56 correction; preserve fonts, advances, story, stage, voice data and RPW bytes. Inspect the actual-font constructed preview; live RPCS3 confirmation remains pending.
- Pass all 4,803 fresh-source widget comparisons, 40 native lookup executions, twelve native counter cases and eight inherited Gold formatter cases. The focused regression suite reports 51 passed and one optional check skipped. Complete ISO and official Retro Trans delivery verification is tracked in the sealed local release metadata; GitHub publication requires separate consent.
- Verify all 82 files through both ISO directory trees. The 5,289,738,240-byte target has SHA-256 `9b66525ed2c7190bc980540e19cd2f8f35fcd7b493ed81601d07e91f30e768c2`. Official Retro Trans 0.5.4 round trips from the original Japanese ISO, public 0.5.44 and public 0.5.51 reproduce that exact image and preserve all inputs. Seal the six delivery files, including the 21,054,130-byte update from 0.5.51; no GitHub release or draft is created.

## 0.5.56 — 2026-12-02 (six screenshot corrections; prepared locally)

- Keep clickable terms intact during wrapping. The source names the prior conflict Time Prison War; Jeffrey's linked term no longer splits across lines. Check all 223 linked dialogue records and correct wrapping in ten records. Correct Rand's missing “L” and final period while preserving the player-name placeholder. Rebuild only eleven dialogue blocks in ten stage members; preserve unrelated compiled text and script bytes.
- Add 34 reviewed native-line translations for all eleven consumables in part records 48–58, covering 66 description cells and 155 line occurrences. Translate Insaraum's Treasure's Love effect and once-per-map footer, optional DLC qualifiers and related consumable lines. Preserve source-line meaning, recovery amounts and targets.
- Separate the microwave countdown prefix, live number and turn suffix. Fit standalone result faction labels as “Human Gal. Alliance” while retaining the full canonical name in story, glossary and stored team names. Translate the native Gold prefix before its live numeral assembly; preserve every reward amount and the shared fallback zero. Carry all 0.5.55 overlap and Roger corrections into the new public-compatible candidate.
- Pass 72 focused tests, all 4,803 fresh-source widget comparisons, 36 native lookup executions, eight native Gold amount cases and eleven compiled dialogue block checks. The stage SDAT passes a full decrypt round trip. Inspect the constructed native-font preview; live RPCS3 confirmation remains pending. No emulator installation or GitHub publication is included; Retro Trans delivery validation is tracked separately.
- Fit all 34 consumable aliases within the conservative 540px panel at a 28px quad (maximum 536.375px), using regular glyphs and no additional line breaks. Verify all 82 ISO files through both directory trees. The complete 5,289,738,240-byte image has SHA-256 `882d44b33feadc2ea93d994aa9b208a3fed1b9582732656c3ecd670b5f38d0b9`.
- Verify all five relevant native INSCO install records and target hashes, including STGZ3OF2.SDAT→DATA0150.DAT for the dialogue changes. Document precise cache checks and backups for a future retest; no installed data is modified.
- Confirm the existing RPCS3 stage cache has a plaintext CPK header. Distinguish its decoded 21,008,740-byte CPK target from the encrypted on-disc SDAT in the retest hashes and guide. Validate the decoded target against the independently checked stage archive and preserve installed data.
- Refine all five AM/NT-D/microwave suffix copies for the narrow panel: use the existing font at a 20px quad and x=691.5, leaving at least 8px after a conservative two-digit number and before the right edge. Preserve the live counters and original glyph shapes.
- Pass the official Retro Trans 0.5.4 full-image round trips from the original Japanese ISO, public 0.5.44 and public 0.5.51. All reconstruct the verified final image and preserve every input. Seal all six delivery assets in `work/ui/local_release_0.5.56.json`; the update from 0.5.51 is 21,054,137 bytes. GitHub publication and live RPCS3 confirmation remain pending.

## 0.5.55 — 2026-12-02 (UI overlap corrections; prepared locally)

- Fit the Z-Crystal header, Full Upgrade Bonus heading, terrain-rating labels and separate Barrier/Armor EN result. Fit all eight Team Setup support buttons and all four AM/NT-D countdown copies, keeping live numbers, states, icons and row spacing. Preserve and recheck the existing nine Crystal effect/cost labels and both Team Setup/Next counter arrangements.
- Review all 79 part-name records. Give the Mech Stats part column a uniform 23-pixel text size with its original row pitch. Keep every other part name; abbreviate the signature-food name as “Nyan-Nyan Sp. Tuna Bun” for display, retaining its complete source translation in the review metadata. Preserve item identities, effects and statistics. Carry Roger's reviewed “Hyaah!” attack-shout correction through all three existing cue references.
- Build incrementally from public PS3 0.5.51, preserving its fonts, spacing tables, story, DLC, trophies and RPCS3 executable format. No Vita rebuild, CFW diagnostic change, local emulator installation or GitHub publication is included. Public delivery and gameplay confirmation remain pending.
- Pass all 58 focused tests, compare all 4,803 prepared text widgets with the fresh source layout, execute all nine changed native dictionary lookups, and validate all 79 part-name fields and 368 SRVC banks. Inspect a preview drawn from the actual font page. Verify all 82 ISO files through both directory trees; target SHA-256 is `e0873d4e973c7c0856bed560dc094ab232fbdac7fd10a0b27024cbfe8775bc41`. Record installed UI-cache differences without modifying RPCS3 data.
- Pass the official Retro Trans 0.5.4 full-image round trips from the original Japanese ISO, public 0.5.44 and public 0.5.51. All reconstruct the same verified image and preserve every input. Seal the six delivery assets, including the 22,176-byte update from 0.5.51, in `work/ui/local_release_0.5.55.json`. Publication and live gameplay confirmation remain pending.

## Unreleased — Roger attack shout correction — 2026-11-30

- Review the supplied `incoming/1130(1).mp4` against Roger's Moby Dick Anchor voice-bank entries. His final attack shout starts during Big O's punch and remains across the enemy camera cut until the soldier's destruction response. Roger's portrait, attack-slot binding and tester-confirmed voice agree; this clip does not establish a speaker-selection defect. Correct the misleading “Damn it!” to “Hyaah!” in stored string `300:1683`, covering its three line references. Preserve speaker selection, timing, cue/rule arrays and every other caption. Review 80/80 surrounding source entries, synchronize the English-only repository copy, and verify an isolated native-data rebuild against public PS3 0.5.51. Source correction only; no rebuilt or published release.

## Rei name correction — 2026-11-27 (compiled in 0.5.58)

- Correct the unqualified アヤナミレイ glossary token to Rei Ayanami, removing the added “Tentative Name” from 34 dialogue speaker labels and four spoken references, including her introduction. Preserve the explicitly qualified full name and pilot identity. Synchronize unqualified UI display-name copies, translator research and canonical naming rule. Validate all 1,267 rows in 17 affected dialogue slices and actual rendering of 36 affected records. Full-script validation retains the same pre-existing caption line-count error at dlg_2089_00.json 628:t_1:3 with both original and corrected glossaries. Initially a source-only correction; compile it into the 0.5.58 candidate with packaged readback. Publication remains pending.

## Unreleased — Vita patcher startup report — 2026-11-26

- Inspect the supplied Retro Trans 0.5.23 Windows log: both attempts verify the published Vita 0.1.4 profile, ZIP and all 19 component patches, then the official Vita3K converter exits with 3221225781 (`0xC0000135`, missing DLL) in about 0.21 seconds. The generic work.bin advice does not establish a license problem; the exact missing dependency and successful retry remain unconfirmed.
- Document the official Microsoft x64 Visual C++ runtime remedy and capture sanitized report evidence. Prepare a local Retro Trans diagnostic-message correction in an isolated checkout, retaining existing process cleanup, other failures and license privacy. No published app/game asset changes or new release.

## Combined release addition — 2026-11-25

- At the user's explicit request, add the unchanged validated PS3 0.5.51 RPCS3 build to the existing Vita/Vita3K 0.1.4 release. Supply the original-Japanese and public-0.5.44 xdelta routes, separate PS3 manifest/validation/checksums and installation guide. Preserve all published Vita bytes and distinguish the two platform versions.
- Verify the five sealed PS3 delivery assets and original/source/output image identities against their recorded round-trip proofs. Retain the PS3 native/ISO and 372-test evidence; no new gameplay or physical-PS3 compatibility claim. PS3 uses Retro Trans Apply xdelta; Vita's existing automatic routes remain intact.

## Vita 0.1.4 — 2026-11-25

- First public Vita release, with separate Retro Trans component-patch ZIPs for physical Vita rePatch and Vita3K PKG reconstruction. Keep PS3 0.5.44 as the latest PS3 release.
- The user confirms the physical first-battle correction works. Bind original immutable constants in 287 stage scripts and one shared helper to remove the captured missing `LOCAL_FLAG` failure. Preserve game text, commands, native archive storage and all nine shared-script cache lengths; retain readable diagnostics.
- Carry the PS3 0.5.51 English translation and the earlier Vita post-intro storage correction. Verify 19 delta round trips, all 141 installed Vita3K files, and the complete original-PKG/work.bin hardware reconstruction. Lua checks verify 6,481 native definitions, 288 compiled script pairs and 4,617 equivalent modeled event cases. Focused suite: 33 tests, 32 passed, one optional skip.
- Publish patches and metadata only; users supply their original PCSG00494 v01.00 PKG and matching license. No Vita DLC, trophy translation, fresh 0.1.4 emulator gameplay or complete story playthrough is claimed. Publication of this version is explicitly authorized.

## Unreleased

- 2026-11-21 — Prepare Vita hardware correction candidate 0.1.4 for the captured `EventCheck_ActionEnd` line-174 failure: `LOCAL_FLAG` is nil instead of native value zero. Bind read-only native constant references into 287 stage scripts and the shared battle helper, resolving 6,481 original definitions and preserving numeric/string types, text and commands. Reproduce the exact error in Lua 5.1, verify the corrected first-stage event with shared constants absent, compile 288 script pairs and match 4,617 modeled event-check cases (three cases require unmodeled game behavior). Preserve all nine fixed shared-Lua cache lengths, including 541 bytes of harmless trailing padding in the common helper; retain the rejected unpublished unpadded candidate for analysis. Keep the working error reporter, stamp the 0.1.4 title and prepare Retro Trans delivery with fourteen hardware components plus auth. The device-specific initialization cause and physical first-battle retest remain unconfirmed. No GitHub publication is authorized.
- 2026-11-21 — Correct the diagnostic's own invisible text in hardware diagnostic 0.1.3. The tester's 0.1.2 photograph shows only “Vita diagnostic 0.”; reproduce that exact opaque prefix and transparent suffix through the original UTF-8 converter and glyph loop. ASCII `1` is a native color-command escape, so emit a fullwidth UTF-8 digit for literal ones in the version, callback and error. Verify all diagnostic glyphs and lines remain opaque and within the viewport in three native draw cases, including numeric error locations and long messages; retain the 28 native register/buffer/layout checks and original game failure lockout. Prepare a replacement one-file update and verify the original PKG/work.bin Retro Trans reconstruction of thirteen game components and sanitized auth. This fixes the diagnostic display; the physical first-battle failure still needs its underlying error captured. No GitHub publication is authorized.
- 2026-11-21 — Prepare hardware diagnostic 0.1.2 over Vita 0.1.1 after the tester's first-battle script failure and input lockout. The user confirms Vita3K works and the physical tester used the latest supplied build. Display the failing callback and Lua error in the existing bounded error buffer, with a smaller left-aligned label; preserve the original error lockout and all normal game code, data and permissions. Execute 28 native ARM diagnostic/layout checks, including shifted segments, overlong errors and buffer/register guards; round-trip the executable delta and verify both ZIP manifests. Provide a one-file update for the existing 0.1.1 overlay and verify the original PKG/work.bin Retro Trans reconstruction of all thirteen game components plus sanitized auth. This is a diagnostic, not a freeze fix; physical validation and the actual failure cause remain pending. No GitHub publication is authorized.
- 2026-11-20 — Add the requested direct original-PKG to Vita3K 0.1.1 xdelta. Pin the original Japanese PCSG00494 v01.00 source and verified target hashes, disable the application header and secondary compression, and decode the complete patch back to the exact target SHA-256. The whole encrypted-PKG patch is 2,944,202,756 bytes. Include source/output identities, checksums and instructions for Retro Trans Tools' Apply xdelta route. Leave both input packages and the existing smaller component-patch deliveries unchanged; no publication is authorized.
- 2026-11-20 — Prepare Vita 0.1.1 for Vita3K and physical-Vita rePatch. Fix the post-intro black screen by retaining the original uncompressed storage for effect assets 229 and 232. Reproduce the failure and verify the original Japanese control, then confirm the corrected assets pass the full intro, English title/menu and battle demonstrations in Vita3K 4377. The final 0.1.1 build reaches the map and the user confirms it works. Preserve compression choices for all 2,573 members in eleven modified archives, including 43 small Library records. Keep the executable and font unchanged, stamp the new title version, and pass 29 focused tests with one optional check skipped. Verify all 18 component deltas, all 141 reconstructed Vita3K package files, and the Retro Trans PKG/work.bin route for all 13 rePatch components plus sanitized auth. Prepare both local installable outputs and separate compatible Retro Trans patch ZIPs. Physical-console retesting and a full story playthrough remain unverified; no GitHub publication is authorized.
- 2026-11-19 — Complete the Vita 0.1.0 hardware permission path using the supplied work.bin and original encrypted SELF. Verify optional type 1 capabilities/type 3 attributes against upstream reF00D and an independent existing auth profile; omit type 2 seed data and zero all secret/license regions. The earlier separate-console-dump requirement was too strict. Preserve native boot parameters, add the separate Retro Trans rePatch ZIP and validate the PKG/work.bin overlay route. Game components and the Vita3K package are unchanged; physical gameplay still needs testing.
- 2026-11-19 — Vita 0.1.0 port candidate: transfer 63,553 active dialogue records and 9,628 quoted stage strings using exact source/context matches; retain Vita script commands. Port the five text archives, 368 battle voice blocks, P8 fonts, 604 native widget changes and the English GXT artwork. Add nine guarded Thumb hooks and independent execution checks (44,638 cases), source-bound CPK rebuilding and 18 round-tripped Retro Trans component patches. Fix startup repainting at the native resolution. Retro Trans reconstruction and Vita3K's isolated native installation verify all 141 files. Physical delivery awaits the original PCSG00494 console auth dump; live gameplay and publication remain unverified/unauthorized. Document the historical font regression's Pillow 12.3.0 requirement.
- 2026-11-19: start the user-requested Tengoku-hen Vita port for both physical Vita and Vita3K. Identify supplied PCSG00494 PKG and matching license; preserve both originals and keep license values private. Add source-intake tooling and a title-specific native offline PFS adapter, using the sibling project's public dependencies read-only. Reserve initial Vita version 0.1.0; source verification and porting are in progress, with no translated Vita package or gameplay claim yet. See `docs/VITA_PORT.md`.
- 2026-11-14: record the tester's follow-up: Evilnat 4.93 with Cobra 8.5, and the unpatched Japanese game boots on the same setup. Update the hardware report and remaining unknowns. This strengthens investigation of translated-image packaging; it does not establish a unique cause or a successful fix. No build assets changed.
- 2026-10-21: record a reported CFW PS3 launch failure on a file named 0.5.44 (`80010017`), plus a separate manager error referencing `.iso.ntfs[PS3ISO]` under `/dev_hdd0/tmp/mmtmp/`. Inspect both 0.5.44 and prepared 0.5.48 EBOOTs: both are plain ELF, matching the documented RPCS3-only packaging limitation. A console SELF wrapper is still missing; the photos do not establish this as the only cause. Preserve the two photos and evidence in `incoming/2026-10-21-cfw-boot-report/report.json`. Exact firmware, manager, image checksum and unpatched-game control test remain unconfirmed. No build assets changed.
- Record the user's release policy: prepare fixes locally, but create or publish a GitHub release only with explicit consent for that release. Acceptance of 0.5.18 is a one-time exception.
- Reported on public 0.5.18: the result screen's team-name field displays malformed text resembling `1l,`. The exact runtime cause and intended team name remain unverified.

## 0.5.54 - 2026-11-24 (PS3 quote/voice diagnostic; prepared locally)

- 2026-11-29: interpret the first physical-PS3 readout, `B007 H03 N0000 O006CC0 S00130 F1C0000`, under the visible ASI label. The diagnostic is active and this bank's translated offset/length match the build. Bank 7 is an unchanged, byte-identical 304-byte empty bank in the original Japanese data too; the selected fallback/cue zero is expected for this bank. Preserve the photo and record limited hardware execution without claiming general voice recovery or a corruption diagnosis. Request a named voiced pilot's opening attack quote before the enemy response; no new build or cache change.
- 2026-11-27: provide the prepared diagnostic ISO directly at the user's request. Re-read all 5,587,206,144 bytes and confirm SHA-256 `3467f9f0af7e35b86bbe1e215e9b24fde469b5d53582eaa4baff5e5d21b799b3` matches its sealed Retro Trans target. Record readiness in `work/ui/ps3_iso_readiness_2026-11-27.json`; retain the existing build version and assets.
- Add two bounded native observers for the combined all-ellipsis battle-quote and missing-speech report. Associate completed voice-bank buffers with their actual bank/offset/length and show the post-parser header/line count plus selected fallback flag/cue inside the existing fallback quote box. Stamp the title and readout as 0.5.54. This gathers runtime evidence; no hardware cause or audio fix is claimed.
- Preserve native register/flag state, selection context, ordinary quotes and voice-play calls. Reuse the current font/private alphabet and 768 bytes of lookup headroom, with 1,576 bytes of added RX code. Keep the 134-byte caption limit, all voice files, original trophies and data LOAD layout. Pass 379 observer cases, eight side/actor cases, unknown/null-buffer checks, both native caption paths, four converter-model checks and the 25-test focused regression run. No console/emulator installation or GitHub publication is performed.
- Verify all 82 ISO files through both filesystem trees and independently decode all 390 injected PPC instructions. Prepare the 139,575,552-byte Retro Trans 0.5.4 xdelta from exact 0.5.53; full-image reconstruction matches target SHA-256 `3467f9f0af7e35b86bbe1e215e9b24fde469b5d53582eaa4baff5e5d21b799b3`, with both input ISOs unchanged. Seal all four delivery assets in `work/ui/local_release_0.5.54.json`. The tester should mount the new image, replay one attack and photograph the versioned quote readout; cached title artwork may retain an older footer. Physical validation and publication remain pending.

## 0.5.53 - 2026-11-22 (single-file CFW trophy control; prepared locally)

- 2026-11-24: refocus on the user's combined report of all-ellipsis battle captions and absent speech; Voice Volume alone is not an established explanation. Execute the unchanged native PPC read/parser/entry/playback chain with paired and mismatched table controls. The paired bank yields 214 lines, its translated caption and one voice-play call; original offsets over the same English data yield zero lines, a flagged fallback entry, the built-in ellipsis and no voice-play call. Record modeled boundaries and leave the actual hardware cause unconfirmed. No game or release assets changed.
- 2026-11-24: compare the user-supplied installed DATA0133.DAT SHA-256 with the sealed original TALK archive; it matches exactly. Both voice-file identities now agree with the verified build. Record the console hash as user-reported, preserve installed data and avoid an unsupported reinstall. The tester cannot currently check the mounted executable hash; active executable identity, voice settings and runtime failure cause remain pending. No game files or release assets changed.
- 2026-11-23: record the tester's exact installed DATA0133.DAT size, 872,459,864 bytes, matching the voice archive; its contents remain unverified. Execute the packaged native PPC start-read chain/parser over all 368 translated banks and verify read ranges plus array/pool pointers, including the largest 76,048-byte window. Streaming, allocation, bank selection and audio playback are outside this bounded check. Defer a duplicate mounted-disc EBOOT request after confirming the local ISO executable was already verified. No hardware cause or new game fix is established; preserve installed data and release assets.
- Inspect the tester's supplied DATA0046.DAT and UPDATE.LOG. The installed voice metadata is byte-for-byte identical to the verified English build; rule out a stale/corrupt supplied copy and leave the cache unchanged. Decode all 38 logged source/destination pairs and verify them against the native install table, including TALKZ3TENPS3.CPK to INSCO/DATA0133.DAT. Record that the log proves neither the running executable nor installed audio integrity. Request the mounted-disc EBOOT for program/table identity checks; no game build, console files or release assets changed.
- Record the tester-confirmed 0.5.52 hang at the “Installing trophy data” screen, showing 100%. The tester may use webMAN; exact manager/version and duration remain unknown. This establishes reported progress beyond the earlier launch error, not successful title-screen/gameplay verification.
- Prepare a one-file control restoring the complete original `TROPHY.TRP`, including both original SFM metadata documents and their comments. Preserve the wrapped executable and all other 81 disc files exactly. Keep the title artwork at 0.5.52 deliberately; identify this diagnostic by its 0.5.53 ISO filename and checksum.
- Preserve installed trophy progress, saves, game registrations and firmware. Do not bypass trophy APIs or assume that a container checksum proves physical-console SFM acceptance. The two translated metadata files omit 352-byte original comments; this is an isolated candidate difference, not a confirmed cause.
- Prepare a Retro Trans complete-image route from exact 0.5.52 to this control. No release or draft is authorized. See `docs/CFW_TROPHY_TEST_0.5.53.md`.
- Pass all 21 focused CFW, trophy, native-message and ISO-reader checks. Verify all 82 disc files in both directory trees. The 5,293,670,400-byte target has SHA-256 `274cd6220c3851f41d11b3dfbf5bed5251157c9fe614f777150017049d6bf3be`. Carry the unchanged program's prior 379-test evidence separately; do not claim a fresh full-suite or hardware run.
- Pass the official Retro Trans 0.5.4 complete-image round trip from exact 0.5.52. The 3,619,858-byte xdelta reconstructs the verified target and preserves both inputs. Seal all four delivery assets in `work/ui/local_release_0.5.53.json`; physical retesting and publication remain pending.
- Hardware follow-up: the user confirms 0.5.53 reaches the opening and reports battle voices missing, captions all ellipses and music/effects working. Read back the paired on-disc SRVC/executable and all four unchanged SOUND archives; retain all 78,302 cue references. Reproduce 359 invalid bank headers and 109 out-of-file reads when the original 3,499,808-byte Japanese cache is used with the new table requiring 4,946,624 bytes. Pass all 16 SRVC checks. Document a read-only size/hash check and recoverable installed-cache refresh in `docs/PS3_VOICE_CACHE.md`; the tester's actual cache and audio recovery remain unconfirmed. No binary, installed data, save, trophy or firmware changes are made.
- Record the user's exact installed-file size, 4,946,624 bytes. It matches the expected length, so do not refresh the cache based on the old-size hypothesis. Add the reverse pairing check: the original executable table with translated data gives 363/368 invalid headers and 280/283 invalid text banks. Request the actual DATA0046.DAT hash and a read-only check for an installed update EBOOT. Its presence/use and the cause of the no-voice report remain unconfirmed; no game/cache files change.
- Record that the user found no EBOOT.BIN in the requested installed-game USRDIR, only INSCO and UPDATE.LOG. Set that path-specific result to absent; do not infer an override exists. Request copies of the actual DATA0046.DAT and UPDATE.LOG for read-only inspection. The voice-file contents, loaded executable identity and hardware audio recovery remain unconfirmed; no installed files change.

## 0.5.52 - 2026-11-15 (experimental CFW test; prepared locally)

- At the user's request, prepare a console-wrapper test for the tester on Evilnat 4.93 / Cobra 8.5, whose original Japanese image boots on the same setup. Wrap the complete sealed 0.5.51 program with pinned PSL1GHT fself and retain the original Tengoku disc application identity and capabilities. Preserve every embedded ELF byte, all program mappings and the existing three nonempty LOADs. This is not a retail signature or a confirmed hardware fix.
- Change only the EBOOT container and title-version artwork. Preserve all other disc assets, fonts, translated DLC 0.5.49, installed games and saves. Add independent SELF/container checks and corruption regressions. Document the exact filename, checksum, mounting and title-screen results required from hardware testing in `docs/CFW_TEST_0.5.52.md`.
- Prepare complete-image Retro Trans delivery from the original Japanese ISO and public 0.5.44. No GitHub release or draft is authorized by the build request.
- Pass seven focused wrapper/carry-forward tests and all 82 disc files through both directory trees. The 5,289,738,240-byte ISO has SHA-256 `e3c01ec31f186ddc22e8e53c89c9bf90d0a2352c9dafea83e02b47988ad2ecfd`. Store full wrapper and image evidence in `work/ui/cfw_verified_0.5.52.json`; no hardware or live emulator boot is claimed.
- Pass the full 379-test regression: 377 passed, two optional independent checks skipped. Log: `work/output/scratch/startup-0.5.52-tests.log`. Keep the existing RPCS3 installation and all sealed 0.5.51 artifacts unchanged.
- Build and verify both official Retro Trans 0.5.4 complete-image round trips. The original-image patch is 204,214,254 bytes; the public 0.5.44 upgrade is 21,412,113 bytes. Both reconstruct the verified 0.5.52 image and preserve their inputs. Seal the five delivery assets in `work/ui/local_release_0.5.52.json`. Publication and physical-console boot remain pending; no release or draft was created.

## 0.5.51 - 2026-11-06 (prepared; publication requires consent)

- Translate and bind the complete 74-entry bonus-scenario menu category: 35 summaries, 29 prompt/fragment records, nine menu states and one rules notice. Include connection, entitlement and purchase messages found during the wider scan. Add 63 distinct split-row lookups; preserve complete wording and restore one synopsis clause to its original row. Center each rules row using the installed scene marker.
- Separate the overlapping episode/status and synopsis/reward columns with shorter labels. Fit complete summary rows with a 27-pixel quad and the existing condensed alphabet where necessary; preserve font assets, row pitch, vertical positions and colors.
- Relocate native UTF-8 prompts and add DLC-only adapters for all 40 menu titles and 60 reward names. Audit the five pack-description labels separately. Preserve original mission tables, amounts, control/format operands and choice behavior. Keep all old lookup payloads intact and use a separate read/execute LOAD for adapter code. See `docs/DLC_MENU_0.5.51.md`.
- Carry 0.5.50 narration alignment and DLC 0.5.49 unchanged. Complete image, native execution, regression and Retro Trans validation. No GitHub release is authorized.
- Pass the full 372-test regression: 370 passed, two optional independent checks skipped. Execute all 70 launch/claim combinations, all five pack-title conversions, 29 native prompt consumers, nine menu states and the four rules-row copies/origins. Confirm unknown title/part inputs retain their original paths.
- Verify all 82 ISO files through both filesystem trees. The complete 0.5.51 image is 5,289,738,240 bytes; SHA-256 `ece8ec2f3ba945329d13bbf8170703f55b9896622990a04a99437698765fb0f9`. Keep in-game visual confirmation separate from native execution and file verification.
- At the user's request, register 0.5.51 in local RPCS3 after the user confirmed it was closed. Verify all 69 installed files; only the game registration changes. Back up its previous 0.5.50 value in `work/output/dlc-install/0.5.49-20261106T111216Z/before/`. DLC 0.5.49, licenses and saves remain unchanged.
- Build and validate both official Retro Trans 0.5.4 complete-image routes, from the original Japanese ISO and exact public English 0.5.44. Both round trips reproduce the verified target hash. Seal all five delivery assets in `work/ui/local_release_0.5.51.json`; patches are 204,213,828 and 21,411,793 bytes respectively. No release or draft was created; publication remains pending explicit consent.

## 0.5.50 - 2026-11-06 (prepared; publication requires consent)

- Center all 197 timed narration rows using measured English glyph widths, including the DLC page beginning “Before the overwhelming military might of the New Earth Empire.” Preserve all wording, fonts, vertical positions and timing; remove only obsolete decorative padding from the encoded captions.
- Reuse the installed scene-centering marker and renderer code. Relocate 189 narration payloads into verified reserved dictionary space; preserve all 20,251 unrelated lookup pointers and payloads, the complete narration archive, dialogue and DLC 0.5.49. Update title-version artwork separately. See `docs/NARRATION_ALIGNMENT_0.5.50.md`.
- Verify 197 final narration bindings and 394 native origin cases at two glyph sizes. Five focused tests pass; all 82 ISO files verify through both filesystem trees. The computer-use capture helper could not initialize, so live visual confirmation remains pending. No GitHub release or draft is authorized.
- At the user's request, register the verified 0.5.50 image in local RPCS3 after the user closed it. Back up the previous 0.5.48 registration in `work/output/dlc-install/0.5.49-20261106T091902Z/before/`. Verify all 69 installed files; only the registration changes. DLC 0.5.49, supplied licenses and saves remain unchanged.
- Make the historical weapon comparison test accept previously reviewed differences that the sibling project has since resolved, while rejecting new disagreements and preserving the reviewed English names. No weapon text changes.
- Pass the full 369-test regression run: 367 passed and two optional independent checks skipped. Preserve the initial failed comparison log separately; the corrected comparison also passes its four focused tests.
- Build and validate both official Retro Trans 0.5.4 complete-image routes, from the original Japanese ISO and exact public English 0.5.44. Both round trips reproduce SHA-256 `7d4cba195a9f628e47e3bb8f7c79127e3c79e09380f4e8951f275a05b58d5120`. Seal the five delivery assets in `work/ui/local_release_0.5.50.json`; publication remains pending explicit consent.

## 0.5.49 - 2026-11-06 (DLC; prepared; publication requires consent)

- At the user's explicit request, install all 32 translated DLCs and supplied licenses into local RPCS3 for testing. Verify all 69 installed files, including four shared metadata files and the game registration. Replace the missing 0.5.40 ISO registration with the verified English 0.5.48 image; preserve the old registration in `work/output/dlc-install/0.5.49-20261106T081420Z/before/`. No saves changed and no release was published. The local installer previews its actions, backs up overwritten files and rolls back completed writes if installation fails.
- Translate all 32 supplied Tengoku-hen DLC packages: 24 bonus missions and eight reward packs, covering DLC2301–DLC2331 and DLC2334. Author all 4,666 dialogue/narration records in 78 consecutive context-reviewed slices, all 32 titles, 16 distinct mission-condition strings and 146 distinct team names.
- Expand glossary tokens before measuring and encoding. Add source-scoped DLC terminology research, preserve canonical names, runtime placeholders and positional links. Mark proposed English terminology explicitly. Preserve all six triads in AG's long speech with the existing 85% alphabet; leave the ordinary font unchanged.
- Rebuild licensed EDAT v4 containers with their original NPD identity, content IDs and license type. Verify header, block and metadata authentication, every archive member and program bytes outside approved text spans. Preserve all original source ZIPs, internal asset labels and mission logic. Retail Sony signatures and console compatibility are not claimed; live RPCS3 gameplay verification is pending.
- Prepare separate DLC delivery for the verified font/text hooks in English base-game 0.5.44 and 0.5.48. Keep base-game images and installed games unchanged. Include optional English system-title patches for the shared NPJB00692 installation folder. See `docs/DLC_0.5.49.md`; Retro Trans delivery and final test evidence are recorded when sealed. No GitHub release or draft has been created.
- Keep new DLC research compatible with the shared Library glossary schema. Pin the historical font regression dependency to Pillow 12.3.0 in an isolated local folder: Pillow 13 changes some coverage pixels. Preserve the sealed game fonts byte for byte.
- Pass the final 366-test regression run: 364 passed, two optional checks skipped. Read the historical 0.5.40 popup test's replacement list from its tracked release seal rather than a disposable local ISO workset.
- Complete final readback of all 216 DLC archive members and all 4,666 translated records; preserve 357 internal long-string asset labels. Build all 64 official Retro Trans 0.5.4 patch routes with complete-file round trips and verify all 64 offline Automatic routes. Delivery evidence is in `work/ui/dlc_verified_0.5.49.json` and `work/ui/local_dlc_release_0.5.49.json`; publication and gameplay tests remain pending.

## 0.5.48 - 2026-10-18 (prepared; publication requires consent)

- Replace the native separator in translated pilot full names with a space, including `Asakim Dowin`. Bind complete default names from the active name table; preserve custom names and punctuation elsewhere.
- Align the weapon requirement warning's orange emphasis with the same word in its complete English sentence, retaining native colors and row geometry.
- Translate composed headings for every titled Tengoku stage record, including both prologues and all four final-stage variants. The reported heading is `Final Episode: World Without End`.
- Audit all 129 Tengoku titles across 163 titled stage records, the broader 342-title catalog (682 records), 128 translated title-card textures, the existing English card and the separate final-stage texture. No catalog title remains untranslated. In-game visual confirmation remains pending.
- Carry all prepared 0.5.45–0.5.47 corrections and preserve font artwork, character allocation and letter advances. Public delivery and verification are recorded separately below when complete.
- Pass 357 regression tests with one optional check skipped (358 run). Read back 1,542 name/title keys, 326 native stage-prefix cases, 1,464 native caption origins and all 4,803 widgets. Preserve all 19,576 prior lookup pointers and English payloads.
- Verify all 82 image files in both filesystem trees. Image SHA-256: `2bcf561802d5d1fd29d13b8b75df6824010a5537a0bb2821ab7812232b6df184`. Live RPCS3 visual confirmation remains pending.
- Build and validate both complete-image Retro Trans 0.5.4 patch routes: original Japanese ISO (204,201,400-byte patch) and exact public 0.5.44 (21,403,650-byte patch). Both reconstruct the verified target hash. Seal all five assets in `work/ui/local_release_0.5.48.json`. No GitHub release or draft has been created; publication requires explicit consent.

## 0.5.47 - 2026-10-17 (prepared; publication requires consent)

- Use Lowen and Schlan, including full-name aliases, linked dialogue and Library references.
- Translate the assembled D-Trader purchase sentence for all Power Part names, including names already translated by the RPW getter. Preserve the confirmation question and purchase behavior.
- Give every generic Yes/No state explicit English with matching grey and selected-word origins, retaining native colors and selection behavior.
- Fit the map command as `Sphere Act`; leave the explanatory ability descriptions intact.
- Carry all prepared 0.5.45 and 0.5.46 changes. The two purchase screenshots are identical. In-game visual confirmation remains pending.
- Pass 353 regression tests with one optional check skipped. Preserve font artwork, allocation and advances. Verify all 82 ISO files in both filesystem trees. Image SHA-256: `7d8c0842d2a7f4602c160cf268c359fa62b4ed7e4da9b2d630213a80c4cf5359`.
- Read back 156 installed purchase lookups, 156 native constructor cases, 316 native caption centers, 24 choice origins, all 4,803 widgets, three affected dialogue records, three changed Library keyword entries and six native name lookups. Actual keyword-popup data and 572 native keyword consumers pass, as do the twelve carried no-pilot/live-name cases.
- Build and validate both complete-image Retro Trans 0.5.4 patch routes: original Japanese ISO (204,182,093-byte patch) and exact public 0.5.44 (21,388,535-byte patch). Both reconstruct the verified target hash. Seal all five assets in `work/ui/local_release_0.5.47.json`. No GitHub release or draft has been created; publication requires explicit consent and in-game visual confirmation remains pending.

## 0.5.46 - 2026-10-17 (prepared; publication requires consent)

- Use Herald / Heralds for the 御使い faction, with singular articles and plural references reviewed. Preserve Evangelion Angels, Aquarion Shadow Angels, the pilot Angel and Tenshi.
- Correct the no-pilot name fallback encoding, preserving live pilot names and all unit stats.
- Fit conversion-part captions with `Emerg. Deploy Booster`, `Light Config.` and `Assault Config.` in both lists and selected-name boxes.
- Shorten fundraising headings to `Funds` and fit its remaining-pilot caption around the native count.
- Fit the Unit Stats indicator as `Ability Active`.
- Carry all prepared 0.5.45 fixes and Chaos Caper. In-game visual confirmation is pending.
- Pass 349 regression tests with one optional check skipped. Read back all 424
  affected dialogue records, 21 installed UI lookups, all 4,803 widgets, 12
  native no-pilot/live-name cases and 572 native keyword consumer cases.
  The 48 carried command-state cases and three palace-caption origins pass.
- Preserve the font archive, both font pages, font codes and letter advances.
  Verify all 82 ISO files through both filesystem trees. Image SHA-256:
  `fc812465c5f6974fda191ae702f29bddd384c7dfa0b4e0d1be2c96210df49036`.
- Build and validate both complete-image Retro Trans 0.5.4 patch routes:
  original Japanese ISO (204,177,498-byte patch) and exact public 0.5.44
  (21,379,015-byte patch). Both reconstruct the verified target hash.
  Seal all five delivery assets and record `work/ui/local_release_0.5.46.json`.
  No GitHub release or draft has been created; live visual QA remains pending.

## 0.5.45 - 2026-10-17 (prepared; publication requires consent)

- Replace retained bullet glyphs in all six D-Command captions with existing
  invisible padding, preserving selected, preloaded and disabled geometry.
- Fit Keep Combo's complete effect into the two native help rows.
- Display the full Wrath Babylon Imperial Palace / Spirit Quanta Absorption
  System caption on two centered lines, clear of the portrait.
- Use `Hyperdim. Target Lock` so the part name clears inventory counts;
  preserve all stats and effects.
- Retain the reported narration's complete wording and timing while selecting
  the existing narrower alphabet for that source-bound row.
- Include **Chaos Caper** in both dialogue references, with its confirmed
  active glossary/seed spelling preserved during proofreading.
- Document measured bounds and verification in `docs/SCREEN_FITTING_0.5.45.md`.
  In-game visual confirmation and release publication remain pending.
- Pass ten installed UI lookups, 48 selected/preloaded command origins and
  three native palace-caption origins. Preserve all 4,803 widget states and
  geometry, part stats and all font archives/codes/advances. Verify all 82 ISO
  files through both filesystem trees; image SHA-256:
  `bc1edfb8c1a38a9190834b5ea0bbc1887cf4c6fa1ca8e404e54fa250d22d8c7e`.
- Pass both official Retro Trans 0.5.4 complete-image patch round trips and
  validate all five assets. Original-image patch: 204,175,412 bytes; exact
  public-0.5.44 upgrade: 21,049,982 bytes. No GitHub release or draft created.
- Complete the final 348-test regression run: 347 passed, one skipped.
  Update the oversized Back Log row inventory from 125 to 124 because the
  palace caption now fits two short rows; all native storage checks pass.

## 0.5.44 - 2026-10-16

- Use **Colony Laser** in the active glossary, all thirteen dialogue
  references and ten affected Library records. Preserve both capitals in
  scene headings and running speech; keep historical research archival.
- Separate Sub Order reward labels and values with `EXP each:`, `PP each:`
  and `Kills each:`. Move the three right-aligned numeric endpoints together,
  retaining values, native styles, colors and animations. All thirty-three
  native digit-boundary checks, including eight-digit rewards, clear the labels.
- Fit `Mech/Wpn Upg` inside the deployment submenu's existing button.
- Replace retained Japanese bullet prefixes in deployment commands with
  invisible padding. Preserve their advance and both selection states.
  No font artwork, glyph allocation or ordinary lettering changes.
- Use measurable blank padding for those prefixes, avoiding the native
  fullwidth-cell centering fallback. Twenty renderer cases confirm matching
  origins for all five labels in selected and preloaded paths.
- Confirm that the full-build catalogue reproduces all fourteen corrected
  runtime outputs, including the measured blank prefixes.
- Include all previously prepared 0.5.41–0.5.43 fixes. Public upgrades
  start from the exact 0.5.40 image.
- Pass all four focused checks and the final 348-test regression run:
  346 passed, with two optional skips. Read back all 82 ISO files through
  both filesystem trees. Image SHA-256:
  `80d6b7f92ae584ecd78994bc1ab7c83abef0d3a302ee826d2b770cd61101c9dd`.
  Corrected-build in-game visual confirmation remains pending.
- Pass both official Retro Trans 0.5.4 complete-image patch round trips and
  validate all five delivery assets. The original-image patch is 204,181,888
  bytes; the public 0.5.40 upgrade is 21,351,721 bytes. Both reconstruct the
  same verified 0.5.44 image.
- Publish [v0.5.44](https://github.com/retro-trans/SRW-Z3-2/releases/tag/v0.5.44)
  as the latest stable release after the user's explicit `publish` instruction.
  Verify all five public download checksums and both Retro Trans Automatic
  Latest routes after the scoped catalog refresh succeeded.

## 0.5.43 - 2026-10-15 (prepared; publication requires consent)

- Center the complete end-phase warning with its live team count using actual
  glyph widths. Keep the Yes/No choices and their selected state unchanged.
- Replace overlapping Aboard/Team label fragments with `Aboard:`; preserve
  the live count. Translate twelve movement and terrain component entries
  before native composition, retaining the compact terrain cell pitch.
- Correct Syam's `An Tenshi` to `A Tenshi` in the active and compiled script.
- Shorten the command to `Trans-Am` while retaining `Activate Trans-Am?`
  as its separate confirmation question. Reuse the existing font and text pool.
- Carry the unpublished 0.5.41/0.5.42 keyword-popup, deployment, Psyco Waves
  and war-front fixes. Preserve all font shapes and advances.
- Pass the four focused checks: fourteen native phase origins, four native
  command-caption states/sizes, both command/question lookups, terrain cell
  composition and article isolation. All 4,803 widget states/geometry remain.
- Read back the deployed components, changed stage record, carried news,
  unchanged assets and all 82 ISO files through both filesystem trees.
  Image SHA-256: `aef256e93637155bda9a8d3b760c53cb7ae3993bc8ac3e3dd2282b5ee64d2ea9`.
  Visual playtesting and publication consent remain pending.

- Complete the full regression run: 344 tests, 342 passed and two optional
  skips. All four current focused tests also pass without skips.
- Pass both official Retro Trans 0.5.4 complete ISO patch round trips and
  validate all five delivery assets. The original-image patch is 204,181,528
  bytes; the public 0.5.40 upgrade is 21,351,215 bytes. Both reconstruct the
  same verified 0.5.43 image. No GitHub release has been created.

## 0.5.42 - 2026-10-15 (prepared; publication requires consent)

- Translate seven missed movement-type blocks (45 terrain rows), including
  the deployment list's ten-row columns. Retain the native cell pitch,
  line breaks, padded rows and active/dim state fields.
- Use source-bound `Left:`, `Sel.` and `MV` labels to clear deployment
  counters, the Team heading and the movement bracket/value.
- Apply the user's exact **Psyco Waves** spelling to both active glossary
  aliases and remove lowercase modifiers from four dialogue rows. All eight
  active references use the same term; historical drafts remain archival.
- Relocate all 22 war-front report paragraphs at their 38 scenario bindings
  before native row splitting. Use measured rows and English draw keys;
  split the Northern Europe headline into two independently centered lines,
  and deliver the South America/Pacific Rim update as English rows.
- Include the actual keyword-popup archive correction prepared in 0.5.41.
- Pass all four focused checks and final compiled readback: 38 native
  scenario selections/copies and 70 row origins, 45 terrain rows, all eight
  Psyco Waves references, both Search tab states and 286 popup descriptions.
  Confirm all 4,803 widget identities/styles and unrelated archive members;
  the font archive, glyph allocation and advances match public 0.5.40.
- Verify all 82 ISO files through both filesystem trees. Image SHA-256:
  `1d081d3d00f033ec907fd342bcca0143570aa097d9c0a78bc3206b4ed01639f9`.
  In-game visual testing and publication consent remain pending.
- Complete the full regression run: 340 tests, 338 passed and two optional
  skips. The four focused deployment/news/terminology checks also pass
  without skips, including execution of the native scenario selector.
- Pass both official Retro Trans 0.5.4 complete ISO patch round trips and
  validate all five delivery assets. The original-image patch is
  204,181,594 bytes; the public 0.5.40 upgrade is 21,348,127 bytes. Both
  reconstruct the same verified image. Publication remains unapproved.

## 0.5.41 - 2026-10-15 (prepared; publication requires consent)

- Confirm the actual popup source by read-only inspection of public 0.5.40:
  all 143 runtime records and 572 fields match the still-Japanese
  `MTV_ALL_KEYWORD_DEF.CPK`. Earlier Library/executable audits missed this
  third copy and did not establish linked-popup translation coverage.
- Translate all 143 entries and both description variants (286 fields) in
  the actual popup archive, including Messenger, Meganoid, Avalon and NERV.
  Expand its masked CP932 pool, update containing lengths, and preserve
  lookup names, series, IDs, flags, order and provenance trailer.
- Deploy the additional corrected archive in full builds and the ISO.
  Retain all public 0.5.40 game assets except the title-version stamp.
- Pass sixteen focused popup/archive, Library, font and selection checks.
  The source-binding audit confirms the old bug; corrected-build visual
  testing and publication consent remain pending.
- Verify the corrected archive in the final ISO inventory and all 82 files
  through both filesystem trees. Image SHA-256:
  `34c53111145196f8c8a86cf660fca989bab209758822b08e6e5a0da1bea37686`.
- Correct the older keyword audit to distinguish the executable/Library
  copies from the actual popup archive, reproducing the 0.5.40 omission
  and checking the deployed English data in 0.5.41.
- Pass both official Retro Trans 0.5.4 complete ISO patch round trips,
  from original and public 0.5.40, and verify all five protocol assets.
  Record the validated local release; the direct 0.5.40 patch is 126,825
  bytes. Publication awaits explicit consent for 0.5.41.

## 0.5.40 - 2026-10-15 (published)

- Reformat the published notes to follow SRW-Z3 release 0.9.2: add a clear
  source/patch table, grouped changes, compatibility and coverage sections,
  translation-process notes, acknowledgements and contribution guidance.
  Preserve Tengoku's exact hashes, assets and RPCS3-only limitations. No game
  files, release assets, catalog identities or version tags are changed.
- Store Spirit and Skills in English in both Search tab states before
  native text positioning, matching the working Abilities treatment.
  Preserve all native coordinates, font metrics, center flags, colors and
  selection fields; leave both Abilities states unchanged.
- Limit UI changes to four text pointers/strings. Carry the 0.5.39 side
  selector fix and the 0.5.38 font changes, executable and dialogue.
- Pass eleven focused UI/font checks, preserving the earlier 12 selector/UI
  checks and 324 full regression passes (two optional skips) by matching
  certified parent asset hashes.
- Execute 12 native caption-rendering cases for both Spirit and Skills
  states plus Abilities. Check the real drawer's text, centered origins,
  vertical coordinates and caller-state preservation in both native modes.
- Pass final archive readback and all 82 files in both ISO trees. The
  verified image hash is
  `f80b9be177a4040b92488b745c9594906b2794ffa746787334a0eed974066fe4`.
- Validate both complete ISO patch round trips with official Retro Trans
  0.5.4, from the original game and public 0.5.28. Verify the manifest,
  validation report and checksums for all five delivery assets; record
  local release readiness. In-game visual confirmation remains pending.
- Publish the approved release with both patches and all three protocol
  files. Verify all five hosted SHA-256 digests and mark 0.5.40 as Latest.
  Refresh the scoped Retro Trans catalog successfully and confirm Automatic
  selects 0.5.40 directly from both the original game and public 0.5.28.
  Record the release, consent and catalog-route evidence in
  `work/ui/public_release_0.5.40.json`.

## 0.5.39 - 2026-10-15 (prepared; carried into 0.5.40)

- Make both map-menu side selector states display `Allies / Enemies`.
  Replace the differing Allies/Enemy and Ally/Enemies fragments with the
  same plural words and one separator. Give all four widgets matching
  26px metrics and fixed measured origins, preserving native colors,
  selection flags and behavior. The 204.75px label leaves 7.625px per side
  within its 220px button.
- Pass 12 focused UI/font checks and compiled isolation across all 4,803
  widgets. Carry the fully verified 0.5.38 executable, fonts and dialogue,
  with its 324 passing regression checks and two optional skips.
- Pass final selector/archive readback and all 82 files in both ISO trees.
  The verified image hash is
  `3fd2ac67d375cb0d1d6f72ab517a0e92feadb34978c96d01af16b4aa8d50964c`.
- Validate both original-game and public-0.5.28 Retro Trans 0.5.4 patch
  routes through complete ISO decode round trips and protocol checksums.
  Record the five delivery assets in `work/ui/local_release_0.5.39.json`.
  Publication requires consent; emulator visual confirmation is pending.

## 0.5.38 - 2026-10-15 (prepared; carried into 0.5.39)

- Remove the globally added border from all 260 ordinary glyph cells on
  both font pages. Preserve their current letter shapes, baselines,
  antialiasing, advances and codepoints, including condensed dialogue.
- Keep the separate 41-character native-label alphabet with the original
  fill and border masks. Select it for Team, Mech and Kills across 19
  unit-list headings, preserving all positions, colors and states.
- Preserve native PP / Next-Lv, all unrelated font cells, and the complete
  0.5.37 executable, backlog fix and stage dialogue. Save a font-mask
  comparison preview and record the user's confirmed font preference.
- Pass final font/archive readback and all 82 files in both ISO trees.
  The verified image hash is
  `b7b1fd39e8b4f4f0c2f67725a0eb6ff7fc03995d0e245f578bcd17e3a5609785`.
- Pass 324 regression checks, with two optional checks skipped. Preserve
  the final native/archive proof in `work/ui/review38_verified_0.5.38.json`.
- Validate original-game and public-0.5.28 patches through official Retro
  Trans 0.5.4, including complete ISO decode round trips to the same target
  hash and all protocol checksums. Record all five delivery assets in
  `work/ui/local_release_0.5.38.json`. Publication requires explicit consent;
  visual confirmation in the emulator remains pending.

## 0.5.37 - 2026-10-15 (prepared; carried into 0.5.38)

- Fix Back Log corruption caused by its separate 308-byte entry copy cutting
  an encoded font cell in half. Expand inline text to 1,076 bytes across both
  constructors, the writer, ring compaction and all reset paths. Keep all
  event identities and six keyword-link slots intact.
- Expand the separate Back Log row copy from 128 to 255 bytes, with a larger
  stack frame and matching saved-register/local offsets. Preserve complete
  English lines and the caller's registers.
- Audit all 63,553 dialogue entries: 204 exceed the old entry limit and 125
  rows exceed the old drawing limit. Reproduce the reported Leonard entry's
  split font cell in the old writer, then exercise every affected entry/row
  through native instruction paths, including both constructors, scrolling,
  duplicate suppression, link metadata, canaries and reset behavior.
- Carry all previous fixes from verified 0.5.36. Game changes are limited to
  114 guarded backlog instruction constants and the version's title stamp;
  dialogue, fonts, stage wrapper and unrelated archive members stay intact.
- Pass 320 current regression checks (two optional skips), final native
  backlog readback and all 82 files in both ISO trees. The image hash is
  `345da8e95b2d974e9622ae1921aab0a1086a4fd566d4db078f490a2797f12892`.
- Validate both original-game and public-0.5.28 Retro Trans 0.5.4 routes with
  complete ISO decode round trips to that same hash. Record all five delivery
  assets in `work/ui/local_release_0.5.37.json`. Creating/publishing a GitHub
  release awaits explicit consent; in-game visual confirmation is pending.

## 0.5.36 - 2026-10-15 (prepared; carried into 0.5.37)

- Confirm the newly reported Episode 41 Angel SR overflow is already fixed
  in this candidate. Read back the compiled condition and execute both native
  color states through the final drawer: four complete rows fit, including
  Support Attacks, songs and the guarding/evading exception. Preserve the
  report and focused evidence without changing game assets.
- Move the Funds caption left in all three intermission footer layouts,
  reserving the full eight-digit 99,999,999 range with a conservative glyph
  and outline allowance. Preserve its existing wording, font, colors, row
  pitch, numeric endpoint and neighboring counters.
- Check the original cap getter, digit counter and alignment arithmetic for
  zero, every digit boundary, the reported amount, the maximum and oversized
  inputs. Retain the centered two-line Central Asia disruption headline.
- Carry the fully verified 0.5.35 executable, fonts, stage wrapper and all
  unrelated archive members unchanged; only three UI x coordinates and the
  title stamp require rebuilding.
- Pass six current layout regression checks, all 12 native amount cases and
  both final headline centering cases. Carry the parent's 317 passing full
  regression checks (two optional skips) by matching unchanged binary hashes;
  those full checks were not rerun for this coordinate-only change.
- Verify all 82 ISO files through both directory trees. Validate both original
  and public-0.5.28 Retro Trans 0.5.4 routes with full ISO decode round trips to
  `ba9f823799e3d392d5215ec70765ddcd79a037fb7fa4c487187432c992af1d63`.
  Record all five assets. In-game visual confirmation remains pending; no
  GitHub release was created or published.

## 0.5.35 - 2026-10-15 (prepared; carried into 0.5.36)

- Fix combined war-front updates that remained Japanese after the native
  128-byte paragraph copies. Bind all 13 independently drawn rows across six
  multi-paragraph messages, including the final three-line worldwide report.
- Retain all wording, route occurrences, captured-base counts and native row
  spacing. Center each translated row using its actual font widths, with the
  existing condensed alphabet where needed. Leave stage logic unchanged.
- Reproduce all 13 misses in 0.5.34 and verify every one of the 22 messages
  through native paragraph copying and translation lookup; check 26 origins
  at both tested font sizes. Carry all previous fixes into 0.5.35.
- Pass 317 regression checks (two optional checks skipped) and complete final
  native/asset readback, including all 22 news messages across 38 scenario
  occurrences. Preserve the scenario table and native copying instructions.
- Retain the exact verified startup/font archive from 0.5.34; independently
  decrypt the shipped stage wrapper and confirm unchanged script content.
  Verify all 82 ISO files through both directory trees.
- Validate both original-game and public-0.5.28 Retro Trans 0.5.4 patch routes
  with complete ISO decode round trips to SHA-256
  `93ad9ea9c3a6c6e720874bf443d6f2990164b0bcb48058d4861b2f0ac3798b25`.
  Record all five delivery assets. In-game visual confirmation remains pending;
  no GitHub release was created or published.

## 0.5.34 - 2026-10-15 (prepared; carried into 0.5.35)

- Recheck the follow-up messenger, Avalon and NERV screenshots against the
  prepared assets. Both linked-popup variants and the Library archive already
  contain English for all 143 keywords. Pass 572 native description-consumer
  cases and read back all nine repaired D-Trader/deployment captions. Preserve
  the four new screenshots and audit evidence; game bytes and version unchanged.
- Carry all prepared 0.5.29–0.5.33 fixes forward from public 0.5.28.
- Translate the complete startup bitmap notice family: the warning and all
  20 Japanese copyright rows across two pages. Preserve every credited owner,
  copyright year, production relationship and three already-English rows.
- Preserve the original logo screens, warning frame, screen dimensions, alpha,
  GTF descriptors and all pixels outside the translated text rectangles.
- Read back the three final English screens and check all other game files and
  archive members against the fully verified 0.5.33 candidate. Prepare both
  original-game and public-0.5.28 Retro Trans delivery routes.
- In-game visual confirmation remains pending. Creating or publishing a GitHub
  release of 0.5.34 requires explicit user consent for this version.
- Pass 315 regression checks (two optional checks skipped). Read back all three
  English startup images; verify the complete warning, all 20 translated rows,
  preserved logos/English credits, alpha, frames and GTF descriptors.
- Match unchanged game files and every other archive member to the verified
  0.5.33 candidate. Independently decrypt the rebuilt stage wrapper and confirm
  identical story/mission bytes. Retain all earlier native execution evidence.
- Verify all 82 ISO files through both directory trees. Validate both Retro
  Trans 0.5.4 routes with complete ISO decode round trips to SHA-256
  `24cd2da75317d8fc71610c8016b8994b5383f4ee9af95610a8179a9e617a24f6`.
  Record all five delivery assets; no GitHub release was created or published.

## 0.5.33 - 2026-10-15 (prepared; carried into 0.5.34)

- Carry all prepared 0.5.29–0.5.32 fixes from public 0.5.28.
- Translate the complete player-facing GIFT report category through the actual
  independently copied rows: 22 notices, 97 occurrences and 36 whole/line keys.
  Cover all AG bonus amounts, part/unit awards, upgrade refunds and unlocks.
  Center every report from its English glyph widths; preserve reward values,
  table IDs, native paragraph copies and stage logic.
- Remove the lowercase override from the active Arm Rakers reference, matching
  the glossary. Protect the spelling in the dialogue proofreading rules.
- Carry the Previous Quote repair for both Back Log variants, including its
  fixed R1 icon gap. Preserve all navigation and fast-forward controls.
- Prepare validated original-game and exact-public-0.5.28 Retro Trans patches.
  Publication of 0.5.33 requires explicit consent; runtime confirmation is pending.
- Pass 311 regression checks (two optional checks skipped), all 22 native reward
  paragraph-copy cases, all 36 report draw/centering keys and final Arm Rakers
  archive readback. Pass all carried checks, including 539 scene/news origin
  cases, 210 SR panels, both Back Log guide variants and all save paragraphs.
- Verify all 82 disc files through both directory trees. Validate both Retro
  Trans 0.5.4 routes by complete ISO decode round trips; both reproduce SHA-256
  `6994227fe27fd4e28a96d1ba89965469b1f7aeffffdbe71b808e91200e955683`.
  Record all five delivery assets. No GitHub release was created or published.

## 0.5.32 - 2026-10-15 (built; carried into 0.5.33)

- Carry all prepared 0.5.29–0.5.31 fixes forward from public 0.5.28.
- Center all 517 decorated location captions from their displayed widths,
  including the Jindai High School old-building classroom caption in Back Log.
  Normalize location separators and preserve the source blank rows and words.
- Fit eleven long/combined news headlines into two centered lines. Split the
  Wrath Babylon headline at its colon, preserving every word. Use the existing
  condensed alphabet for four combined headlines that need it.
- Shorten Sub Order labels around its three fixed counters; suppress duplicate
  pilot-word fragments. Fit Sub Order and Back Log hints around the original
  controller icons. Separate Team Setup's MV labels from its movement brackets.
- Relocate all three native save questions before paragraph copying, keeping
  both English lines and the original save/choice operations. Preserve original
  Japanese strings and bind only their three display pointers.
- Exercise the real marked-text origin helper and native question constructor;
  check complete text, caller registers, font geometry and numeric fields.
- Prepare original-game and public-0.5.28 Retro Trans patches. Publication of
  0.5.32 requires explicit consent; in-game visual confirmation remains pending.

## 0.5.31 - 2026-10-15 (prepared; carried into 0.5.32)

- Carry all prepared 0.5.29–0.5.30 fixes forward from public 0.5.28.
- Confirm the complete Episode 20 SR requirement: defeat all enemies within
  three turns without any allied battleship taking damage. Episode 21 requires
  one allied pilot to shoot down at least six enemies before clearing the map.
  Their English translations were correct; preserve both full native rows.
- Audit all 101 distinct SR conditions in the actual panel assembler. Its SR
  slot has four 103-byte rows; reproduce six five/six-row overruns in 0.5.30.
- Fit those six explanations into four normal-font rows after source meaning
  review. Preserve attack/support/song exceptions, every shootdown quota and
  deadline, ELS invalidation and SR Point bonus/difficulty rules.
- Add full native-panel and final-drawer verification for all SR conditions,
  both color states and default/maximum live names and counters. Preserve
  phase IDs, native code, state fields and gameplay rules.
- Prepare original-game and public-0.5.28 Retro Trans delivery routes, with
  changes measured from the previous public version. Publication of 0.5.31
  requires explicit consent; in-game visual confirmation remains pending.
- Pass 305 regression checks (two optional checks skipped), all 210 complete
  native SR panel cases, all 180 compiled SR literal occurrences and all ten
  reported native phase/color cases. Pass all carried checks and verify all
  82 disc files through both directory trees.
- Validate both Retro Trans 0.5.4 routes by complete ISO decode round trips.
  Both reproduce SHA-256
  `302890a89ce18481f741c2aab776573c590382ec4eecb9ca6c76e3fc6111c388`.
  Record all five local delivery assets; no GitHub release was created.

## 0.5.30 - 2026-10-15 (prepared; carried into 0.5.31)

- Carry the completed 0.5.29 Spirit, Inazuma Kick and mission-condition repairs
  into the next candidate; public 0.5.28 remains the release baseline.
- Translate all native skill-learning, level-raise and overwrite questions,
  covering all 81 named skill records and both source/translated name routes.
  Bind the actual name field used by the native composer, including the two
  Element abilities whose full and display names differ.
- Translate every four-cell movement mask and its numbered forms; preserve
  terrain flag order, disabled dashes and live movement numbers.
- Separate D-Trader labels and owned-item suffix from their fixed value fields.
  Shorten the unit card's movement caption to Move. Keep original label fonts.
- Capitalize Earth Sphere in four dialogue rows and twelve encyclopedia fields.
- Fit battleship selection, ship name, movement, pilot and remaining-unit
  captions around their neighboring columns and unchanged live count.
- Pass 301 regression checks (two optional checks skipped) and seven focused
  checks after the final name-field correction. Verify all 6,191 new draw keys,
  402 native skill questions, all 16 native movement masks and all nine captions.
  Read back the corrected dialogue/encyclopedia fields and all carried fixes;
  check all 82 disc files through both directory trees.
- Prepare original-game and public-0.5.28 Retro Trans delivery routes, with
  release notes headed “What changed since last version.” Publication requires
  explicit consent for 0.5.30; in-game visual confirmation remains pending.
- Validate both Retro Trans 0.5.4 routes by complete ISO decode round trips.
  Both reproduce SHA-256
  `57294ceeeb4b7d31250e88ef7c10c5b20bc7a3a30f553ed8d8a1cfd469d140e5`.
  Verify and record all five delivery assets locally; no GitHub release was
  created. Preserve superseded local build/package evidence separately.

## 0.5.29 - 2026-10-14 (local candidate; carried into 0.5.30)

- Use Break for the defense-bypass Spirit command and Fury for the guaranteed
  critical-hit command, matching the requested Z3 list. Update related
  descriptions, badges, native flags and trophy text.
- Use Inazuma Kick throughout active weapon names, glossary and battle captions.
- Fix numbered victory/defeat conditions showing internal translation keys.
  Cover all 262 static conditions in four prefix states, preserving numbered
  slots, colors, native row bounds and gameplay logic. Check the actual native
  composer before each translation lookup, including the Episode 23 examples.
- Fit all 25 live-name/counter conditions to the native row and string limits;
  test substitution followed by numbering with default and maximum-size values.
  Shorten one long SR condition after source review, preserving every turn,
  target and individual kill requirement.
- Complete the local build, all 82 disc-file checks and final native/readback
  verification. Regression suite: 294 passed, two optional checks skipped.
  Preserve this candidate ISO; carry its fixes into the 0.5.30 delivery assets.
  In-game visual confirmation remains pending.

## 0.5.28 - 2026-10-13

- Translate all 249 map defeat-quote entries (178 distinct strings), including
  Nigel's reported quote and all nonverbal entries. Bind the native static
  quote selector to relocated English; preserve pilot codes, selection modes,
  alias, sentinel, source strings and consumer code. Keep the RPW copy aligned.
- Review all 176 verbal barks with speaker context. Apply 21 meaning fixes,
  preserve interrupted clauses and nonfatal retreats, and synchronize active
  executable/RPW text with answer copies. Record omissions and uncertainty.
- Carry all prepared 0.5.19–0.5.27 repairs into both original-game and public
  0.5.18 Retro Trans routes.
- Verify every native quote reference/state store and all 249 RPW quote cells,
  along with carried fixes and all 82 disc files through both directory trees.
  Regression suite: 287 passed, two optional checks skipped; four focused
  native-quote/audit checks passed after the audit serialization repair.
- Validate both Retro Trans 0.5.4 patch routes by complete ISO round trips;
  both reproduce the same verified 0.5.28 image. Record the five checked
  delivery assets locally. In-game appearance remains pending user testing.
- Publish v0.5.28 with the user's explicit consent. Confirm all five hosted
  asset sizes and SHA-256 digests against the validated local files; retain
  RPCS3 playtest limitations. Verify the successful scoped Retro Trans catalog
  refresh and both direct Automatic / Latest routes to 0.5.28.
- Revise the public release notes to “What changed since last version,” using
  public 0.5.18 as the baseline and removing unchanged features already shipped.
  Apply the same format to release preparation guidance and the note template.

## 0.5.27 - 2026-10-13 (prepared; publication requires consent)

- Confirm that the Library Full Name overlap is covered by the earlier shared
  Name caption fix; retain the complete official mech name.
- Apply the user's Zuul / Emperor Zuul spelling throughout active names,
  glossary expansions, team labels and battle voice text. Preserve Gundam Zulu.
- Reserve six native full-width cells for the runtime Z-BLUE name in all 800
  dialogue records using it. Wrap earlier without rewriting dialogue, links,
  controls or saved team names; all independent speech blocks fit three rows.
- Bind all five distinct lines of the three map-save confirmation dialogs,
  including Save complete / Continue playing, for the independent drawing path.
- Carry every unpublished 0.5.19–0.5.26 fix into original-game and public
  0.5.18 Retro Trans patch routes. Publication requires explicit consent.
- Verify all 209 stage members containing the 800 runtime team-name records,
  ten Library entries mentioning Zuul, three corrected battle-voice strings,
  the shared Library Name widget and all five independent save-line lookups.
  All 82 ISO files pass both filesystem-tree checks; in-game confirmation
  remains pending.
- Regression checks: 284 tests passed, with two optional tests skipped.
- Validate original-game and public 0.5.18 patches through complete ISO
  round trips with Retro Trans 0.5.4; verify all five release assets.
  Record local readiness in `work/ui/local_release_0.5.27.json`.

## 0.5.26 - 2026-10-12 (prepared; publication requires consent)

- Translate all 22 player-facing GIFT reports across 97 stage occurrences:
  command unlocks, item/unit grants, AG bonuses, refunds and Lecture Plates.
  Cover the two developer test notices separately; preserve reward parameters.
- Replace the middle dot with an English space in the default Hibiki Kamishiro
  full-name assembly. Preserve custom names, native consumer and savedata.
- Translate assembled skill-level requirements, including Newtype Lv 2,
  without changing the required skill or level.
- Confirm the complete Episode 13 SR condition through the earlier static
  mission-copy fix: defeat the other enemies and lower Shiseiten's HP to
  99,999 or less within four turns.
- Compare all 686 full weapon names and 606 list names with the sibling SRW Z3
  project. Expand 75 fitting list names, including Radiant Wave Surger. Retain
  seven width-bound abbreviations and eight reviewed full-name differences.
- Carry all unpublished 0.5.19–0.5.25 fixes into original-game and public
  0.5.18 patch routes. Publishing 0.5.26 requires explicit consent.
- Regression checks: 279 tests passed, with two optional tests skipped.
- Final readback passes for all 3,424 report/skill lookup cases, all 99 native
  report occurrences, all 5,624 weapon-name fields and four full-name cases.
  Both filesystem trees verify all 82 ISO files. In-game confirmation is pending.
- Both official Retro Trans 0.5.4 patch routes reproduce the same complete ISO;
  all five release assets pass protocol and checksum validation. Publication
  remains pending explicit consent for 0.5.26.

## 0.5.25 - 2026-10-12 (prepared; publication requires consent)

- Space and center all seven Gargantia fleet commander's room captions using
  their final expanded font widths, preserving blank rows and source records.
- Apply the user-selected Ameria spelling in the active glossary and location
  captions; all dialogue tokens use that spelling. Preserve historical exports.
- Separate Team Setup from Next and its live counter in both heading states.
  Preserve the title font, two-digit count and movement fields.
- Restore the normal dialogue font for Mao's Baal explanation. Reviewed
  wording retains its meaning and keyword link within three complete rows.
- Confirm that both reported Rescue Unit / Target Lock unlock screens, Team
  Setup terrain labels and the complete Episode 11 SR condition are covered
  by earlier unpublished fixes, carried into this build.
- Prepare original-game and public 0.5.18 Retro Trans patches. Publication
  requires explicit consent for 0.5.25; in-game confirmation remains pending.
- Regression checks: 275 tests passed, with two optional tests skipped.
- Final readback passes for all seven captions, six full dialogue members,
  both Team Setup states, and the reported unlock and NPC SR condition paths.
  Mao's normal-font row widths are 948, 940 and 912 units against 960 allowed.
- The expanded active-text audit covers 116,641 fields and finds 22 canonical
  Ameria occurrences with no obsolete spelling. All 82 ISO files pass both
  filesystem-tree checks.
- Both original-game and public 0.5.18 patches pass complete ISO round trips.
  Retro Trans 0.5.4 validates all five release assets, checksums and source
  provenance. The local package is ready; publication still requires consent.

## 0.5.24 - 2026-10-12 (prepared; publication requires consent)

- Translate assembled Clear Report Z-Chip and funds award rows, remove their
  six-cell number padding, and retain all live amounts and award calculations.
  Align the three PP report rows with “each” stated only once.
- Separate the Weapon and RANK footer captions in both upgrade list variants;
  shorten upgrade headings to fit the right edge. Preserve numbers and bars.
- Fit deployment menu commands inside their buttons. Shorten the deployed
  team caption and remove its redundant suffix around the unchanged live count.
- Carry all unpublished 0.5.19–0.5.23 fixes. Prepare original/public 0.5.18
  Retro Trans patches; publication requires explicit consent for 0.5.24.
  In-game visual confirmation remains pending.
- Regression checks: 271 tests passed, with two optional tests skipped.
- Twenty native Clear Report executions pass with zero, ordinary and large
  amounts. Both PP award paths retain per-pilot amounts and completion state;
  the resource rows retain their values and all row canaries remain intact.
- The finished ISO passes all 82 file checks through both filesystem trees.
- All 11 layout edits and five deployment command lookup variants pass final
  readback. Labels fit their measured bounds with at least six pixels of space.
- Both original-game and public 0.5.18 patches pass complete ISO decode round
  trips and official Retro Trans 0.5.4 validation. All five package assets pass
  checksum and provenance checks. GitHub publication awaits explicit consent.

## 0.5.23 - 2026-10-12 (prepared; publication requires consent)

- Relocate all 262 static mission conditions through short display keys,
  avoiding the native UI's 128-byte intermediate buffer. Keep all 25 live
  name/counter substitution conditions on their existing route. Fit complete
  English lines to 980 pixels at the condition drawer's native size.
- Restore the complete Episode 3 SR condition: defeat all other enemies
  before shooting down the Tenth Angel. Source review confirms the reported
  beta character is not part of the gameplay requirement.
- Correct Sacks and Giltar throughout active name fields, Library text,
  executable text and glossary expansions; record both as canonical spellings.
- Shorten deployment headers around the unchanged remaining count. Translate
  all seven repeated movement templates, retaining cell pitch, line breaks,
  flag masks and numeric fields. Compact its selection and movement captions.
- Carry the 0.5.20 translation of the Z Crystal Grade 3 item-unlock condition
  and Fox Mask announcement, plus all other unpublished 0.5.19–0.5.22 fixes.
  Prepare original/public 0.5.18 Retro Trans routes for review. Publication
  requires explicit consent for 0.5.23; in-game visual confirmation is pending.
- Regression checks: 267 tests passed, with two optional tests skipped.
- Final-file checks passed for 262 native mission-copy cases and drawer
  lookups, all 110 mission members, and all 12 deployment edits. Both ISO
  filesystem trees passed the full 82-file check. The expanded name audit
  examined 116,553 English fields with zero old spellings.
- Both original and public 0.5.18 Retro Trans patches passed complete ISO
  reconstruction and official 0.5.4 protocol validation. All five release
  assets passed checksum checks. GitHub release creation remains pending
  explicit consent for 0.5.23.

## 0.5.22 - 2026-10-12 (prepared; publication requires consent)

- Separate Z Crystal payment text from its live amount and align selected
  Yes / No words with the neutral confirmation row in all native states.
- Fit all 23 combat/team tutorial selector titles into their columns and
  measure every fixed tutorial row. Condense long rows without adding line
  breaks; shorten two exceptional rows after checking their source meaning.
- Shorten Combat Record labels around live names, totals and arrows. Match
  both emblem footer caption paths and remove the redundant Pilots suffix.
- Replace the reported heavy yellow label letters with proportional copies
  of the game's original Latin fill and outline masks; preserve native colors,
  baseline, row pitch and separate numeric fields.
- Fit Power Parts movement, range, effect, category and count captions.
  Translate its separate Air / Ground / Water formatter table, preserving
  all eight flag combinations, dashes and both comparison columns.
- Carry all unpublished 0.5.19–0.5.21 fixes. Prepare original and public
  0.5.18 Retro Trans patches; GitHub release creation/publication requires
  explicit consent for 0.5.22. In-game visual confirmation remains pending.
- Regression checks: 264 tests passed and two optional checks skipped.
  Audit 244 fixed help rows, including 23 selector titles; verify all 82 ISO
  files through both directory trees. The native font masks and all eight
  parts movement combinations pass focused source/converter checks.
- Both original and public 0.5.18 patches passed complete ISO reconstruction
  and checksum checks. Retro Trans 0.5.4 validated all five delivery assets;
  readiness is recorded in `work/ui/local_release_0.5.22.json`. No GitHub
  release has been created; publication remains pending explicit consent.

## 0.5.21 - 2026-10-12 (prepared; publication requires consent)

- Correct Heero Yuy and Crowe Bluest throughout active token-backed text,
  executable names and pilot surname pieces; preserve unrelated Yui names.
- Center Raise Stats / Learn Skills across all four training tab states,
  separate PP labels from Owned / Cost / Left, and restore normal-size stat
  and compact terrain labels without moving live values or grades.
- Fit all nine Z Crystal effects, including hidden Grade 5, before the
  unchanged cost column; shorten its headings to Effect / Cost.
- Carry all unpublished 0.5.19 and 0.5.20 fixes forward. Prepare original and
  public 0.5.18 Retro Trans patches locally; publication requires explicit
  consent for 0.5.21. Runtime visual confirmation remains pending.
- Final checks: 260 tests passed, two optional checks skipped; all 82 ISO
  files verified through both directory trees. Read back all 38 new widgets,
  nine crystal names and three pilot surname pieces; audit 116,553 rendered
  text fields for obsolete full-name spellings. Earlier native upgrade,
  mission-name, narration, font and trophy checks also pass.
- Both original and public 0.5.18 patches passed complete ISO reconstruction
  and checksum checks. Retro Trans 0.5.4 validated all five delivery assets;
  readiness is recorded in `work/ui/local_release_0.5.21.json`. No GitHub
  release has been created; publication remains pending explicit consent.

## 0.5.20 - 2026-10-12 (prepared; publication requires consent)

- Translate the complete source-table families behind the reported upgrade popups: 23 item-unlock conditions, all 24 D-Trader item announcements (including already-English part-name bytes), and all nine selectable Full Upgrade Bonus confirmation messages. Preserve condition/part IDs, menu choices, live data and game logic.
- Fix both layered Custom Bonus award headers and the matching Ace Bonus header. Compose the colored subject and black remainder once with measured origins, retaining native font, colors, icon position and row pitch.
- Translate all 35 trophy names/descriptions and both trophy-set title fields in both metadata variants (144 text fields total). Rebuild and verify the TRP container checksum; preserve all trophy identities, types, hidden flags, configuration and icons. Compatibility remains RPCS3 only.
- Proofread all 104 new wording fields; correct HP/EN upgrade wording to level 10 and use the bound Spirit glossary for Fury and Luck. Verify all assembled strings using the original native composers and real UTF-8 conversion.
- Include the unpublished 0.5.19 corrections. Update the retro-trans title footer to v0.5.20; prepare original and public 0.5.18 upgrade routes locally. Publication still requires explicit consent for 0.5.20.
- Run 260 regression tests: 258 passed and two optional checks skipped. Build and read back the complete matched archives/executable, including the trophy pack. Measure report text conservatively at a 31-pixel glyph size; use 5+ in the longest condition while retaining its threshold and simultaneous MAP-weapon requirement.

## 0.5.19 - 2026-10-12 (prepared; publication requires consent)

- Shorten and align the Link question labels and choices across all six Clears/Chart layouts. Compact the Link Bonus PP header, completion labels and replay multiplication suffix; preserve all separate values.
- Repair the independent mission-condition name substitution routine. Translate the default protagonist's nickname, first name, surname and full name before display; preserve custom names, name order, save bytes and script lookup keys.
- Shorten the Library's shared Full Name caption to Name while retaining complete official names.
- Align the colored SR Point subject with the black earned sentence. Move the bonus-funds/Z-Chip prefix before the unchanged highlighted amount, removing duplicate literal numbers.
- Translate the world-map domination caption to New Earth Empire Control. Preserve the complete digit row, decimal/percent symbols, bar and all animation records.
- Retain prior translations and fixes; update the retro-trans title-screen footer to v0.5.19. Full regression suite: 252 passed, two optional checks skipped (full texture recompression and Capstone execution). Local archive/ISO and Retro Trans patch validation is recorded in the release evidence; in-game visual confirmation remains pending.
- Verify all 82 files through both ISO directory trees, all 34 bound captions and 15 mission-name execution cases. Both original and public 0.5.18 upgrade patches passed complete ISO round trips; Retro Trans 0.5.4 validated all five local assets. Record readiness in `work/ui/local_release_0.5.19.json`. No GitHub release or draft has been created; explicit consent remains required.

## 0.5.18 - 2026-10-11

- Replace the two enemy Spirit bands' leftover Japanese slash with an allocated English slash cell. Preserve all five bands' slot order, flag state, native pitch and geometry; the enemy sequence is Fy / Di An.
- Carry forward the native fallback repair that prevents blank captions drawing stray kanji over map names, and verify Daimon Police, Genion and the blank overlay through the installed centered renderer in both font modes.
- Publish a public release containing the accumulated 0.5.3–0.5.17 translation and layout fixes. The user always tests public releases; local testing images alone did not update the copy they were using.
- Retain full dialogue, narration, stage, terrain, target and library translation work, Focus/Foc terminology and matching outlined fonts. Update the retro-trans title footer to v0.5.18.
- Run 251 regression tests: 250 passed, one optional skip. Verify all 82 files through both ISO directory trees; ISO size 5,284,429,824 bytes, SHA-256 `1139b7c2dbe8d7ce0de50e73f5480e2f2f19aff06b053a6855281e3772e34db4`.
- Publish original and public 0.5.2 upgrade patches after complete ISO round trips. Download and verify all five hosted assets with Retro Trans 0.5.4; refresh the public catalog through the official workflow.
- Verify actual original and public 0.5.2 ISO recognition and one-step Automatic Latest routes to 0.5.18. Record public release evidence in `work/ui/public_release_0.5.18.json`; runtime visual confirmation remains pending.

## 0.5.17 - 2026-10-11

- Translate complete ordinary episode headings using the actual stage number/title table: 104 variants across 126 records, including route branches. Add default Hibiki display-name bindings for all 19 relevant compiled mission conditions.
- Translate all 83 terrain names across 128 map attribute members / 1,105 named records. Retain map parameters and source records; cover digit conversion in Industrial 7 and all 16 movement-flag combinations.
- Translate the assembled Spirit target category, including One Ally, All Allies, One Foe and Own Team; preserve each enum's scope and fit every defensive combination into the native target field.
- Use readable normal stat labels, shorten Training to Train and remove training colons that intruded into live values. Increase terrain badge cap height from 11 to 16 pixels while retaining native cell advance and rating positions. Bind all 23 Ki widgets to Foc and retain outlined Lv/SP-style masks and the native fallback repair.
- Carry forward complete narration, library and dialogue work and the Retro Trans Tools-compatible pipeline. Update the retro-trans title footer to v0.5.17 and prepare a separate testing ISO. In-game appearance remains pending user testing.
- Run 251 regression tests: 250 passed and one optional check skipped.
- Verify all 82 ISO files through both directory trees. Testing image size: 5,284,429,824 bytes; SHA-256: `ee3b1069d4e3196e9126821238d44c9426b13c98320e5bf50c70c1b83bde5840`.
- Final cumulative verification passed, including all 137 category lookups, 865 episode-heading bindings, 23 Foc widgets, stat widths and preserved native value positions. Save evidence in `work/ui/category_ui_verified_0.5.17.json`.

## 0.5.16 - 2026-10-11

- Replace the individual narration offset lists with a complete, fingerprint-bound catalogue of all 34 narration members, including later story introductions. All 197 timed records / 189 unique captions now have reviewed English; add 154 missing unique translations.
- Translate the reported Sidereal introduction, invasion, occupation and Leyline cards. Preserve full meaning, deliberate continuations, page order and timing. Measure every English line and retain all original narration members byte-for-byte.
- Add complete-corpus regression coverage and final executable checks for all narration bindings, plus native centering checks for the four reported cards.
- Carry forward previous fixes, supplementary glossary research and the Retro Trans Tools-compatible build pipeline. Update the retro-trans title footer to v0.5.16. Prepare a separate testing ISO; live appearance remains pending in-game testing.
- Run 246 regression tests: 245 passed and one optional check skipped.
- Verify all 82 ISO files through both directory trees. Testing image size: 5,284,167,680 bytes; SHA-256: `e38ea9bc3bc45f16f0373eda67aaec55dc4f83ef2a00fd55bfc6542ce9bde5fd`.

## 0.5.15 - 2026-10-11

- Repair the centered drawer's native fallback source pointer. Blank captions and native settings no longer draw executable bytes as stray kanji. Verify the installed fallback through the original renderer entry in eight caption/style cases.
- Use CQB on level-up and enlarge DEF/SKL/EVD/HIT with normal outlined glyphs. Preserve numeric positions, row spacing and display state; verify the final Focus skill labels.
- Translate both concluding narration rows, preserving the new battle / battle without end continuation, original archive member and timing.
- Separate Ep and Clear in the intermission footer, correct Rengoku Link's doubled centering offset, shorten settings captions and add explicit ON/OFF bindings. Correct two Focus terms adjoining color controls.
- Carry forward earlier fixes and update the retro-trans title footer to v0.5.15. Run 244 tests: 243 passed and one optional check skipped. Prepare a separate local testing image; in-game appearance remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,167,680 bytes; SHA-256 is `4f65bed87b05ba45d5e0d9e8d068a9c847fc46dc7d329bd8138b07e368a0e900`.

## 0.5.14 - 2026-10-11

- Follow Z3's Focus terminology for the Ki stat: use Foc in compact labels and Focus in descriptions. Update 358 English UI fields, the source-bound Will label overrides and the weapon requirement caption. Preserve the separate Focus Spirit command and ordinary English will.
- Restore native G8B8 font masks: separate the black outline coverage from the letter fill, matching the native Lv/SP treatment. Keep the Z3 Rodin Bold letter shapes, advances and all original font cells unchanged.
- Shorten the crowded Spirit Effect caption to Eff. Preserve numeric positions, native widget geometry and gameplay values. Carry forward all earlier fixes and update the retro-trans title footer to v0.5.14.
- Run 241 tests: 240 passed and one optional check skipped. Prepare a separate local testing image; in-game appearance remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,167,680 bytes; SHA-256 is `08a8c897991644aba1755f0e19e816a6d74944e26d1b06baab186b3c78961a5c`.

## 0.5.13 - 2026-10-11

- Translate the two missing enemy-fleet narration rows: the fleet breaches absolute defense lines on all fronts and descends toward Earth. Preserve the sentence continuation, original timing and complete meaning.
- Bind both draw-time replacements to the fingerprinted AIDDATAPACK member 27. Keep the original archive member byte-identical; reuse the Z3 Rodin font and existing condensed alphabet for the first row.
- Carry forward all earlier fixes and update the retro-trans title footer to v0.5.13. Prepare a separate local testing image; runtime confirmation remains pending user navigation.
- Run 238 tests: 237 passed and one optional check skipped. Execute both translated captions from the final executable, check their widths and confirm the source narration member remains unchanged.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,167,680 bytes; SHA-256 is `030050b0a79abfd6319982dee999f0fd567a9889db4efad5d8c09047bfbe935a`.

## 0.5.12 - 2026-10-11

- Translate all three missing military briefing lines, preserving the 34.8% remaining-strength figure, its comparison with the Earth Federation's founding, the disrupted command structure and the unknown Sidereal information.
- Bind the briefing to AIDDATAPACK member 26; exact draw-time replacements retain the original fixed rows and timing. Use the existing condensed Z3 Rodin alphabet where needed, including two additional digit cells.
- Verify the full-screen date through the actual native centered drawer and installed VWF helper. Both style modes center the complete English caption at x=640, with the original date geometry intact; the earlier centering fix is retained.
- Compact the missing reversed DEF/SKL pair on level-up and remove the shared Score Units suffix. Preserve native label order, numeric fields, font pitch and gameplay values.
- Update the title footer to v0.5.12 with the existing retro-trans credit. Run 237 tests: 236 passed, one optional check skipped. Prepare a separate local testing ISO with all cumulative fixes; runtime confirmation remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,167,680 bytes; SHA-256 is `6aa696d9652603fa8f69c641acff92bf2ad536b8b80ac95f272cf370a64aba32`.

## 0.5.11 - 2026-10-11

- Center intermission buttons and shorten crowded captions to Training, Upgrades, Team Setup and D-Trader. Keep both selection states, native counters and control IDs; use compact Ep / Clear / turns and Ships footer labels, removing separate score and deployment unit suffixes.
- Consolidate the fragmented Rengoku-hen / Link Bonus caption into Rengoku Link. Hide its old suffix widgets and center Options, Network and Library captions. Remove quotation marks from all six Library caption states, preserving their special renderer mode.
- Connect all 143 native keyword descriptors and both description variants to the complete English Library prose. Preserve original lookup names, series, flags and stable IDs. Execute a guarded conversion path for owned prose instead of overflowing the native UTF-16 stack buffer; retain the original converter for other text and wrapped line copies.
- Audit all 1,013 Library records, 5,838 rendered display fields, 2,026 description variants and 500 executable Library display occurrences: no untranslated display fields found. Verify all 286 native keyword description pointers, 572 consumer executions, a substring and fallback cases.
- Translate four native scenario-chart header states and both chapter backgrounds. Add exact spaced prologue headings, quoted stage-title and episode-number bindings. Preserve animation records, atlas descriptors and pixels outside the declared lettering rectangles.
- Update the title footer to v0.5.11 with the existing retro-trans credit and Z3 font. Run 234 tests: 233 passed, one optional check skipped. Save the five reported screenshots and final artifact evidence; in-game confirmation remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,167,680 bytes; SHA-256 is `91496c15987e8c24efa5b870041f8b7e2e89b05c224e054587eb94fccc383922`.

## 0.5.10 - 2026-10-11

- Translate the title to 3rd Super Robot Wars Z: Heavenly Prison Chapter, following Z3's metallic English wordmark and smaller Chapter subtitle. Retain Tengoku's red subtitle outline and native fiery Z.
- Add the version and github.com/retro-trans credit to the title backgrounds, matching Z3's bottom-right placement, outlined white Rodin Bold lettering and font size. Tie the displayed version to the build version.
- Pack both the whole subtitle and its three animated cells; preserve original UVs, animation records, unused atlas gaps, the prompt and unrelated pixels. Bind all edits to Tengoku member 229 and generated artwork hashes.
- Inset the footer on the background with a native ten-percent zoom, preventing clipping throughout its original keyframes.
- Run 228 tests (227 passed, one optional check skipped). Save artwork provenance, packed texture previews, the reported screenshot and final title/version readback evidence. Prepare a separate 0.5.10 testing image; in-game confirmation remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,102,144 bytes; SHA-256 is `c5dac335998eeb328fb5bf122b81af3d269bb187e8337294f6653e23166f9807`.

## 0.5.9 - 2026-10-11

- Follow Z3's compact battle-preview and map-popup labels: Atk., Ctr., Evd., Def., S.D., Rnd., EN, Will, MV, AT/DF and recovery captions. Fit Support, Action and Anim: ON/OFF in the bottom choices.
- Replace five overflowing Spirit-status strings with eighteen two-letter Rodin Bold cells. Preserve native two-byte indices, the slash, 32-unit pitch and individual status-highlight positions.
- Remove the separate Units suffix from battle-result Score; fit Fast before the quick-battle Cancel icon. Keep the native numeric values, controls and transformation mechanics.
- Translate Debris Field through a source-bound map attribute draw key. Retain the verified 0.5.8 movement tables and compact terrain labels.
- Verify 53 battle widget bindings, eight guarded font-metric changes, eighteen private converter entries and three exact draw keys. The combined build reads back 344 text widgets, the existing numeric-coordinate edit, sixteen layout helpers and 247 font cells/advances on each page.
- Run 223 tests (222 passed, one optional check skipped). Preserve five original screenshots and save final-artifact evidence under `work/ui/`. Prepare a separate 0.5.9 testing image with twelve matched files; in-game confirmation remains pending user navigation.
- Verify all 82 files through both ISO directory trees. Testing image size is 5,284,102,144 bytes; SHA-256 is `6418570e925c94d54d141b49660545ecd2c4eaf95d79c3c556799b7f941634ef`.

## 0.5.8 - 2026-10-11

- Translate and center the separately drawn new-save question and its first line. Center the gray Yes / No row and align its four native selection states.
- Adapt Z3's compact Rodin Bold terrain/stat cells to independently verified Tengoku widgets. Preserve native pitch, terrain grades and numeric values; shorten crowded Unit, Pilot, Mech and Weapon Stats captions.
- Translate two UTF-8 movement tables and three restricted-movement strings through twelve guarded private Unicode mappings. Test every combination of movement flags with the native converter instructions.
- Add display-only spaces to constructed pilot full names without changing native name order or saved names. Shorten weapon requirements, effect/type labels and Name captions; replace the truncated Assi sprite with Asst within its original rectangle.
- Run 219 tests (218 passed, one optional check skipped). Read back 1,622 save/name dictionary keys, six save-centering executions, 295 text-widget edits, all 16 layout helpers, and 228 glyph/advance cells on each matched font page.
- Preserve the six reported screenshots and layout evidence under `work/ui/`. Prepare a separate testing ISO with 12 matched replacement files; in-game confirmation remains pending user navigation. Public release assets and emulator files are unchanged.
- Verify all 82 ISO files through both directory trees. Testing image size is 5,284,102,144 bytes; SHA-256 is `6cbb61840e1200088507e5674b4aca247eec0772114c220625763d9b5e838134`.

## 0.5.7 - 2026-10-11

- Center CP932 and UTF-8 captions using the live font quad in both native font modes. Correct Spirit-list names, Spirit/Skills/Abilities tabs and save-destination choices; preserve unknown/native fallbacks and the existing Yes/No selectors.
- Center each of the six map-menu captions independently, preserving blank lines, font size, pitch and selection flags. Add three transparent spacing cells while retaining SRW Z3's Rodin Bold glyph profile.
- Shorten all eight settings-tab states to Settings 1 / Settings 2 and both Spirit-screen ability tabs to Abilities. Use Teams Defeated for the cumulative team statistic and move the live team count 64 pixels left into its background, allowing three digits.
- Bind the translated prologue heading at the native formatter return before the Tactical Situation widget draws it; retain native format fragments, buffer and stage identities.
- Guard target executable spans and widget fingerprints, verify FSSA byte isolation, and add instruction/geometry regression cases. Prepare a separate testing ISO; runtime confirmation remains pending user navigation.
- Move both the separate type-15 team number and its text suffix together; preserve numeric style, values and adjacent kill/loss counters. Verify all 159 text-widget edits and the single numeric-element coordinate without unrelated FSSA changes.
- Run 213 regression tests (212 passed, one optional check skipped), execute 36 caption-centering cases in both font modes and verify six independent map-menu line centers. Read back 214 glyph cells on each font page and all 214 advances; verify 28 opening hooks, 29 name-reader cases and all 16 installed layout helpers.
- Verify all 82 ISO files through both directory trees, with 12 matched replacement files. Final testing ISO SHA-256 is `70b32536eac05b854eb4ae1212a7a5d96d9de5be7906df234ef46c7a29224c64`. Save final evidence in `work/ui/link_layout_0.5.7.json` and `work/ui/startup_0.5.7.json`; public release assets remain unchanged.

## 0.5.6 - 2026-10-10

- Adapt SRW Z3's link geometry fixes to independently verified Tengoku code: use the drawer's actual pen movement for dialogue/backlog link positions and selected backgrounds, and proportional font widths for linked speaker names. Match both scene and glossary identities; preserve link metadata, colors and navigation.
- Translate both assembled prologue headings through exact draw keys, including `Prologue 1: At the End of the Time Prison`, while retaining native title fragments and formatting.
- Fix the reported SR Point explanation overflow: the native splitter has 103-byte slots with only 100 bytes available for text. Preserve the full meaning in three safe lines.
- Center UTF-8 command captions using the live font quad and English advances. Keep the CP932 startup-widget path and its existing anchors. Retain SRW Z3's Rodin Bold font.
- Allocate aligned private link scratch, guard source consumers and verify byte isolation. Prepare a separate local testing build; in-game confirmation remains pending user navigation.
- Run 208 regression tests (207 passed, one optional check skipped). Execute 14 name/command width cases and both assembled prologue keys against the final executable; verify all 15 installed layout helpers and preserve the five reported screenshots with approximate UI bounds in `work/ui/link_layout_0.5.6.json`.
- Verify all 82 ISO files through both directory trees; final font readback checks 211 glyphs on each page and 211 advance bytes, plus 28 opening hooks and 29 name-reader cases. Save matched artifact evidence in `work/ui/startup_0.5.6.json`; testing ISO SHA-256 is `4dbb286f5b89b9416dc0e99202fbc6b86d564be7c70cbef6c57d2cf1e4c023c1`. Other mission text retains a pending byte-limit audit.

## 0.5.5 - 2026-10-10

- Match SRW Z3's Latin font: SCE-PS3-RD-B-LATIN.TTF (Rodin Bold), 22px cap height, baseline 26, 0.5px horizontal stem dilation, four-times supersampling and BOX downsampling. All 95 ASCII coverage cells and advances match the reference raster geometry exactly.
- Rebuild both font pages and the proportional advance table from this shared profile. Keep Tengoku's verified font allocation and executable hooks; add font provenance to the build report.
- Recalculate wrapping and No anchors for the bold advances. Preserve complete wording with 85% condensed glyphs for 27 UI descriptions, five opening narration lines and 15 source-bound dialogue records; the full Sphere list uses 80% width. Other text uses the reference's normal glyph geometry.
- Add reference-font comparison tests and final-artifact atlas/advance readback. Prepare a separate 0.5.5 testing build; previous outputs and public release assets are preserved. In-game appearance remains pending user navigation.
- Verify all 211 allocated glyphs on both built pages and all 211 advance bytes. Run 200 tests (199 passes, one skip), execute 28 opening hooks and 29 name-reader cases, and verify the testing ISO's 82 files through both directory trees. Evidence is saved in `work/ui/startup_0.5.5.json`; the installed RPCS3 font cache still matches 0.5.4 and needs refreshing before testing.

## 0.5.4 - 2026-10-10

- Fix the three startup link-data explanation variants: preserve every word and wrap to five measured VWF lines within the panel. Align the selected No label with its grey background label without changing selector state or input behavior.
- Replace the overlapping naming-screen caption with `Squad:` and move it 16 pixels left, leaving space before the editable name.
- Add all 28 opening narration rows from AIDDATAPACK member 19 to the draw dictionary. Preserve the original six pages, fixed records, timings and backgrounds; reviewed English fits each 900-unit line.
- Translate default Hibiki/Kamishiro names at the verified Tengoku `$n/$f/$l/$F` display getters. Preserve custom names, saved buffers and name order; abbreviate the default surname to `K.` only when a long custom nickname would overflow the 41-byte full-name field.
- Save the five user screenshots, source fingerprints and layout bindings. New tests execute the name-reader instructions, check register/CR preservation and read-only save buffers, guard source drift, and verify layout isolation and complete wrapping. Runtime confirmation of these fixes is pending user navigation; no public release is changed.
- Build and verify all 12 matched files and the testing ISO (82 files in both trees). Run 197 regression tests: 196 passes, one skip. Execute all 28 opening keys and 29 name-reader cases against the final executable; save evidence in `work/ui/startup_0.5.4.json`.

## 0.5.3 - 2026-10-10

- Review the complete 2,499-ID UI expansion catalogue (4,197 source occurrences): menus, tutorial/settings text, skills, parts, native system dialogs, generated messages and the visible Lua team name. Preserve functional input grids and flag one malformed prototype row.
- Add 2,309 source-aware draw keys and context-bind 139 split-label widgets plus two sortie-count fragments. Preserve RPW description pointers and original FSSA strings; verify relocated UI sections and untouched members.
- Wrap 541 descriptions using measured VWF advances and conservative reference panel budgets; revise all 50 overflowing rows without losing effects, conditions or DLC flags. Match Shinka/Erosion terminology to target names.
- Preserve tutorial color controls; allow the full Sphere explanation as relocated output while retaining the 4,096-byte source-key cap. Add guarded native UTF-8 and CP932 formatter patches with payload readback/isolation checks.
- Build and verify all 12 local game files and a 0.5.3 testing ISO (82 files verified through both directory trees); 169 tests run with one skip and no failures. Runtime remains unverified; 23 generated-text occurrences still require assembly consumer bindings. Published 0.5.2 assets remain unchanged.

## 2026-10-10 - Audit remaining UI against current Jigoku

- Compare 82 current canonical reference groups with verified 0.5.2 EBOOT, RPW and UI archive outputs; save source fingerprints, occurrence locators and English reuse candidates without Japanese script dumps.
- Confirm 463 member-0 dictionary gaps, 97/479 gaps in the independently parsed SB2T/UB2T tables, 151 skill and 391 part description gaps, 40 skipped format/fragment strings, one oversized Sphere explanation and 99 distinct excluded OS-dialog candidates. Counts overlap by rendering path.
- Add a read-only audit tool and prioritized UI plan. Game inputs, published patch, build version and emulator state are unchanged.

## 2026-10-10 - Enable Retro Trans Automatic discovery

- Publish v0.5.2 as a regular public GitHub release at the user's request; retain playtest limitations in the notes.
- Refresh Retro Trans's scoped catalog successfully and add Tengoku-hen's verified original-to-0.5.2 route. Update installation instructions; patch bytes and game build are unchanged.

## 2026-10-10 - Public repository

- Make SRW-Z3-2 public at the user's request and update release download instructions. Version 0.5.2 remains an RPCS3 playtest prerelease; game artifacts are unchanged.

## 0.5.2 - 2026-10-10

- Promote all 63,553 fresh dialogue records across 857 slices, preserving the previous active inputs in a local backup and recording exact file hashes.
- Merge six shared route-choice filenames by record ID into 851 active files; reject duplicate or incomplete build coverage.
- Fit five source-bound long records with a separate 85% horizontal VWF alphabet, retaining every word and all eleven Sphere names.
- Match glyph cells, advances, wrapping and encoding; reject rendered speech blocks longer than three lines.
- Publish the first private Tengoku release, v0.5.2, using SRW-Z3's manifest, xdelta, checksums and round-trip validation format. All four hosted assets match the verified local package and pass the Retro Trans 0.5.4 validator and release reader. RPCS3 playtest prerelease; runtime remains unverified.

## 2026-10-09 - Prepare private SRW-Z3-2 repository

- Follow SRW-Z3's source-only approach while retaining this project's layout.
- Add current translation status, source setup, portable configuration and Retro Trans release guidance.
- Preserve voice translations in English-only exports with IDs and fingerprints; keep source-bearing working files local.
- Exclude game data, raw textures, personal configuration and recovery files. Add synthetic fresh-clone checks.
- Repository administration only; no translation promotion, game build, release or version change.

## 2026-10-09 - Complete full fresh dialogue retranslation

- Completed all 63,553 player-facing records across 12 batches; verified exact coverage, source fingerprints, draft hashes and current checks.
- Preserved caption layouts and all five original source-only U+0431 characters; source-glyph tests pass.
- Kept the documented batch5 eleven-Sphere list intact; its four-line layout requires review before build.
- Saved completion evidence and updated handoff. No promotion, build, deployment or release version.

## 2026-10-09 — Complete fresh retranslation batch 12

- Scope: remaining dialogue: ace pilot talks, guidance scenario, and next-episode previews.
- Six GPT-6.1 Sol / medium agents completed 2,369 records in 31 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 16 glossary terms and normalized 1 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 88 rows in all 31 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch12`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 - Late full-name and command corrections; final batch underway

- Corrected three batch4 Element Change rows, including two source-reviewed transfer commands, and normalized both Adnachiel the General occurrences across batches6/11. Exact edits and refreshed hashes retained in audit ledgers. Affected earlier slices pass strict checks.
- Started final batch12: 2,369 ace-talk, guidance and preview rows across31 slices, assigned to six GPT-6.1 Sol / medium translators in concurrency-limited waves. Glossary baseline captured after batch11 closed. No build or deployment.

## 2026-10-09 — Complete fresh retranslation batch 11

- Scope: alternate routes: Crowe and Char stage 43, Macross Quarter stages 52-54, despair stage 57.
- Six GPT-6.1 Sol / medium agents completed 3,019 records in 42 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 18 glossary terms and normalized 15 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 120 rows in all 42 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch11`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 - Carry late Macross terminology into earlier fresh batches

- Updated eight source-reviewed records in batches5,6,9 for Queen of Roses, Fold Wave and Fold Wave System; one Nicola assessment now has the agent-reviewed full subject and verb.
- All six affected slices pass strict checks. Exact before/after edits are in `work/translation/en/late_macross_terms_audit.json`; current manifest hashes refreshed, original snapshots preserved.
- Added a name-normalization guard distinguishing four ordinary lion/machine-shape references from the Macross song Lion.
- Batch11 glossary baseline captured after batch10 completion; researched terms are append-only. No promotion or build.

## 2026-10-09 — Complete fresh retranslation batch 10

- Scope: alternate routes: Neo Zeon stages 36-40 and Amalgam stages 36-40.
- Six GPT-6.1 Sol / medium agents completed 6,085 records in 81 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 34 glossary terms and normalized 7 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 238 rows in all 81 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch10`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 — Begin isolated batch11 drafting

- Started two of the six GPT-6.1 Sol / medium translators on the prepared batch11 source while the last batch10 assignment finishes.
- Batch11 missing terms are queued until batch10 closes and the batch11 glossary baseline is captured. Drafts remain isolated; no promotion or build.

## 2026-10-09 — Consolidate Proto-Ple Twelve alias

- Replaced five previously composed aliases with the exact full glossary token after a six-occurrence source scan. English text and Marida identity are unchanged.
- Saved exact edits in work/translation/en/proto_ple_audit.json and per-run corrections; refreshed hashes and passed strict checks for all five affected slices.

## 2026-10-09 — Consolidate the Skull 1 callsign

- Exact-source scan found five occurrences. Three completed earlier rows now use the full Ozma callsign token; current batch10 and future batch12 owners use the same identity.
- Exact edits and hashes recorded in work/translation/en/skull_one_audit.json and per-run ledgers. All three affected slices pass strict checks.

## 2026-10-09 — Normalize the full Ultimate Coordinator term

- Researched the exact compound and scanned the entire source corpus: three occurrences. Two earlier batch8 rows now use the full glossary token and matching article; the third is in active batch10.
- Exact changes in work/translation/en/ultimate_coordinator_audit.json; both earlier slices pass strict checks. Names remain do-not-touch after this pass.

## 2026-10-09 — Review two earlier settled dialogue subjects

- Source and neighboring-row review confirmed the restored subjects at628:t_1:51 and136:t_102:0. Both Zero references are Lelouch; no identity change.
- Exact corrections are in work/translation/en/final_grammar_repairs_second.json and per-batch ledgers; current hashes refreshed, original snapshots retained. Both affected slices pass strict validation.

## 2026-10-09 — Preserve an original decorative glyph

- Found five source uses of U+0431. Preserve the original code point and CP932 bytes; its appearance has not been verified in-game.
- Added a narrow validator exception requiring the original count, while still rejecting newly introduced or other unsupported Unicode. Five regression tests pass, including the encoder check.
- Restored the one affected completed-batch line (467:t_10:19); its strict check passes. Active and future owners received the remaining four IDs.

## 2026-10-09 — Apply late glossary names to completed batches

- Reviewed and normalized 70 literal name/term references across completed batches 1–8 using the expanded glossary and each row's Japanese source.
- Kept weapon/shout Fire, generic messenger, Mechanical Angel, and Getter Reactor exceptions distinct from unrelated glossary identities.
- Exact changes are recorded in `work/translation/en/final_name_audit.json` and each affected batch's correction ledger. Refreshed current hashes while preserving original snapshots.
- Added a reusable dry-run audit for later glossary additions. No game build or promotion.

## 2026-10-09 — Complete fresh retranslation batch 9

- Scope: alternate routes: Sousuke rescue stages 17-22, Left-Behind Sea stages 26-29, and remaining choice D-Traders.
- Six GPT-6.1 Sol / medium agents completed 5,583 records in 79 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 35 glossary terms and normalized 9 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 219 rows in all 79 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch9`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 — Narrow source review of earlier grammar

- Corrected three previously flagged lines after a translator and coordinator checked their Japanese context: Misato's acknowledgment and two statements about the ancient VOTOMS Overmen.
- Restored complete English clauses and the context-supported plural Overmen identity. Both affected slices pass strict checks.
- Preserved original snapshots; recorded exact edits and refreshed draft hashes. No full second proofread or game build is claimed.

## 2026-10-09 — Prepare remaining route and supplemental batches

- Prepared isolated assignments and preserved 42 prior files for batch 11 (3,019 rows) and 31 for batch 12 (2,369 rows).
- Their glossary baselines will be captured when translation starts, after preceding batch terminology is settled.
- Guarded three earlier weapon/shout uses of Fire from being mistaken for Noin's newly added call sign during name normalization.
- No translation promotion or game build.

## 2026-10-09 — Prepare fresh retranslation batch 10

- Preserved 81 prior slices and prepared six assignments for 6,085 records on the Neo Zeon and Amalgam routes.
- Batch 9 translation and review remain in progress. Batch 10 glossary baseline/additions will follow batch 9 completion; no promotion or build.

## 2026-10-09 — Restore earlier caption layouts

- Audited caption whitespace across completed batches 1-8 and restored 117 captions in batches 1-7 to source field separators and line layout. All 374 completed captions now pass the whitespace audit.
- Retained exact before/after edits in the caption audit and per-batch correction ledgers; refreshed draft hashes. Current strict checks pass apart from the existing batch 5 Sphere-name overflow.

## 2026-10-09 — Research batch 9 terminology

- Added 23 source-checked names and terms after preserving the batch 9 glossary baseline, including Preventer aliases, AS model short forms, arena team names, Brussels, the ELS expansion and ZONE Breaker. Kept VOTOMS Overman distinct from Abnormal Survivor.
- Recorded sources and provisional English decisions in the glossary research file; preserved all existing entries. Coordinator sampling and translator review continue before normalization.
- A cross-batch scan found two earlier VOTOMS references in batches 4/7; normalized them to Overman/Overmen, recorded exact edits and refreshed hashes. Both affected strict checks pass.

## 2026-10-09 — Complete fresh retranslation batch 8

- Scope: alternate routes: Blue Earth stages 4-11, Dragons Hive stages 17-20, and associated choices.
- Six GPT-6.1 Sol / medium agents completed 7,116 records in 98 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 30 glossary terms and normalized 28 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 272 rows in all 98 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch8`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 — Record prior choice-scene coverage gaps

- The batch8 completion audit found 19 fresh source records absent from the preserved prior choice-scene files. The fresh drafts cover them and pass source-bound checks.
- Updated the report generator to count these as newly covered rows and record their exact IDs separately. Prior files and source validation remain unchanged.

## 2026-10-09 — Prepare fresh retranslation batch 9

- Archived 79 prior slices and prepared six assignments for 5,583 dialogue records covering the Sousuke rescue and Left-Behind Sea routes plus remaining choice D-Traders.
- Started the first two GPT-6.1 Sol / medium assignments while batch8 finishes review. Work remains in isolated drafts; no promotion or build.
- Glossary additions for batch9 will begin only after batch8 is finalized and the batch9 glossary baseline is saved.

## 2026-10-09 — Distinguish generic Invaders from the fused boss

- Scanned all fresh and active dialogue references after batch8 identified an ambiguous glossary token. Corrected 39 generic-species references in completed batches2/4/5/6/7; retained boss-specific and nearby ambiguous references for the fused Cowen/Stinger token.
- Visible English is unchanged. Exact edits and refreshed draft hashes are recorded in each affected run and `work/translation/en/invader_identity_audit.json`; original completion counts remain historical.
- Current affected-batch checks pass except the already documented batch5 eleven-Sphere-name layout warning. Active translations, archived prior files and before-normalization backups remain unchanged.

## 2026-10-09 — Start fresh retranslation batch 8

- Prepared 7,116 records in 98 slices for the Blue Earth and Dragon's Hive routes.
- Archived prior drafts and glossary baseline; assigned six GPT-6.1 Sol / medium
  translators in two waves. Fresh translations remain isolated until reviewed.
- Disambiguated Patrick Colasour from Patrick Zala after a corpus scan. Corrected
  three token identities in fresh batches 6/7, preserved visible English and
  archived files, recorded exact corrections and refreshed hashes. Both pass.
- Likewise separated Relena Darlian from her father, correcting three fresh
  references in batches 5/6. Batch 6 passes; batch 5 retains its known Sphere-list
  fit warning. Exact edits are recorded in each run's post-review corrections.

## 2026-10-09 — Complete fresh retranslation batch 7

- Scope: stages 59 through the final stage and all ending scenes (2103-2106d).
- Six GPT-6.1 Sol / medium agents completed 5,515 records in 70 slices;
  all structural/fit checks PASS, zero untranslated rows or unknown tokens.
- Added 18 glossary terms and normalized 31 rows after meaning fixes.
  Preserved prior files and before-normalization drafts; recorded all exact changes.
- Coordinator source sampling covered 207 rows in all 70 slices.
- Saved reports under `work/translation/en/retranslation_2026-10-09_batch7`.
  No promotion/build/release; larger retranslation objective continues.

## 2026-10-09 — Continue fresh retranslation through the end

- Started batch 7: stages 59–final and ending, 5,515 rows in 70 slices,
  with six GPT-6.1 Sol / medium assignments in two waves.
- Preserved the 70 prior drafts and glossary baseline; new drafts stay isolated.
- Added configuration for the remaining alternate-route and bonus-dialogue
  batches 8–12 so the full 63,553-record plan can be freshly retranslated.
- The persistent objective includes all remaining planned dialogue. No promotion,
  build or release version; batch 5's known fit warning remains explicit.

## 2026-10-09 — Complete fresh retranslation of stages 49–58

- Six GPT-6.1 Sol / medium agents freshly translated 6,828 rows in 91 slices,
  continuing route A through Getter 52–54 and hope 57.
- All structural and measured-fit checks pass: no missing source IDs,
  untranslated rows, unknown tokens or overflows in this batch.
- Added 18 researched glossary entries; 0 existing-term corrections.
  Preserved glossary baseline and all 91 prior files with hashes verified.
- Corrected meaning before name normalization; retained fragments, context
  decisions and uncertainties are recorded. Coordinator sampling covered
  262 source/English records across all 91 slices.
- Reviewed normalization changed 82 rows; fresh English differs from the
  prior draft in 5,672 rows. Exact changes, original agent drafts and
  validation are saved under `work/translation/en/retranslation_2026-10-09_batch6/`.
- Added batch 6 source, validation and audit support. No promotion, build,
  deployment or release version. Batch 5's fit warning remains unresolved.

## 2026-10-09 — Complete fresh retranslation of stages 39–48

- Six GPT-6.1 Sol / medium agents freshly translated 7,096 records in 95 slices,
  continuing route A through Japan Defense 39–40, common 41–42, Shinji 43,
  common 44–48 and choices 2240/2241.
- Structural checks pass: zero untranslated rows, missing source IDs,
  unknown tokens or structural errors. 1 measured fit warning remains;
  the strict checker has not been weakened. Preserve all eleven Sphere names
  in 604:t_6:4 and resolve its four-line layout before promotion or build.
- Added 24 researched glossary entries; 0 existing-term corrections.
  Preserved glossary baseline and all 95 prior files, with starting hashes verified.
- Corrected meaning and grammar before name normalization. Saved retained
  omissions, source ambiguities and provisional slang/wordplay judgments.
  Coordinator source sampling covered 270 records across all 95 slices.
- Reviewed name normalization changed 52 rows; fresh English differs from
  the prior draft in 5602 rows. Saved original agent output before normalization,
  exact changes, validation log and review notes under
  `work/translation/en/retranslation_2026-10-09_batch5/`.
- Added batch 5 support to source, validation and audit tools. Drafts remain
  isolated: no promotion, game build, deployment or in-game verification.
  No new release version is issued for this translation-only pass.

## 2026-10-07 — Complete fresh retranslation of stages 29–38

- Six GPT-6.1 Sol / medium agents freshly translated 5,643 records in 75 slices,
  covering route A continent 29, common 30–35, Japan Defense 36–38 and choices.
- Preserved all 75 previous translation files and glossary baseline in
  `work/translation/en/retranslation_2026-10-07_batch4/prior/`. Drafts remain
  isolated. Both active previous files and archived copies match starting hashes.
- All six assignments and final combined checks pass: zero missing/untranslated
  rows, unknown glossary tokens, errors or measured text overflow.
- Added 24 terminology entries and corrected 3 existing name entries: Shizuko
  Myojin full/short and R. Dorothy Wayneright. Research sources and exact old/new
  values are recorded; all other existing glossary entries are unchanged.
- Translators restored missing English subjects/verbs, preserved the direction
  of requests, clarified a death threat and documented wordplay/ambiguities.
  Coordinator source sampling covers 225 records across all 75 slices.
- Final reviewed name normalization changed 53 rows; fresh English differs
  from the previous draft in 4470 rows. Preserved pre-normalization outputs and
  wrote manifest, validation log, review notes and exact row-change audit.
- Added batch 4 support to retranslation/audit helpers. No release version is
  issued: no promotion, build, deployment or in-game verification in this pass.

## 2026-10-07 — Complete fresh retranslation of stages 19–28

- Prepared six GPT-6.1 Sol / medium assignments for 4,609 source-bound records
  in 63 slices. Scope continues route A through Macross Quarter 19–20,
  joined MQ/Hive 21–22, common 23–25 and continent 26–28, including 2220/2221.
- Preserved all 63 previous files and the glossary baseline under
  `work/translation/en/retranslation_2026-10-07_batch3/prior/`; fresh outputs
  are isolated in `drafts/`. Added `--batch 3` to the retranslation helper.
- All six agents finished in two waves: 744 + 810 + 745 + 751 + 750 + 809 =
  4,609 freshly translated rows. Final combined validation passes with zero
  errors, unknown tokens, untranslated rows or measured text-length warnings.
- Added 19 researched glossary entries, including a distinct Feldt Grace
  surname token, Orguss II and full/short Moon Attack forms. Corrected the
  existing proposed Busupea entry to Ugly Duo to preserve the source insult;
  exact before/after values are recorded, and all other old terms are intact.
- Restored omitted English subjects and question auxiliaries in sampled
  complete sentences; kept an unidentified recipient gender-neutral in both
  Shikuu exchanges. Translators documented deliberate fragments, speaker
  variants and wordplay adaptations.
- Reviewed name normalization changed 29 rows (28 term replacements and one
  duplicated article); preserved original agent outputs. Verified all 63 active
  previous files and their archived copies against starting hashes. Fresh
  English differs from the previous draft in 3,660 rows.
- Saved final validation, coordinator edits, research and review notes in the
  batch3 run. No translation promotion, release, build, deployment or in-game
  check; coordinator meaning review was sampled.

## 2026-10-07 — Complete fresh retranslation of stages 9–18

- Continued with six GPT-6.1 Sol / medium assignments, in two waves of three.
  Scope follows route A: Green Earth 9–11, common 12–16, Macross Quarter
  17–18, and 2210/2211 choice scenes: 5,802 records in 78 slices.
- Preserved the 78 prior translation files and their hashes under
  `work/translation/en/retranslation_2026-10-07_batch2/prior/`. New output is
  isolated in `drafts/`; active translation inputs and game builds stay intact.
- Extended `tools/dialogue_retranslate.py` with `--batch 2` for source reading,
  assignments and validation; batch 1 remains the default.
- All six agents completed 953 + 992 + 971 + 971 + 936 + 979 = 5,802 rows.
  Full isolated validation passes with zero errors, unknown glossary tokens,
  untranslated records or measured text-length warnings. The earlier
  3,888-row batch also passes the updated checker.
- Added 20 researched glossary entries without changing existing terms.
  Reviewed name normalization changed 63 rows, including two Valles Marineris
  references; original agent outputs are preserved in `before_name_pass/`.
  Corrected an omitted English subject and excluded Bobby's address to Jeffrey
  at 201:t_033:0 from automatic matching to the character Boss.
- Verified all 78 active prior files and archived copies against their starting
  hashes. Fresh English differs from the prior draft in 4,553 rows. Saved
  final validation, exact coordinator edits and translator review notes in the
  run directory. Meaning review was sampled; in-game layout remains unchecked.
  This is an isolated translation draft, with no release, promotion or build.

## 2026-10-07 — Complete fresh draft of the first ten stages

- User requested six GPT-6.1 Sol agents with medium reasoning. Prepared six
  exclusive assignments covering the existing first-ten play-order scope:
  two prologues, stages 1–8 on Green Earth, and the 2200/2201 choice scenes.
  Exact coverage is 3,888 source-bound records in 54 slices of at most 80 rows.
- Preserved all 54 previous draft files under
  `work/translation/en/retranslation_2026-10-07/prior/`, with SHA-256 recorded
  in the run manifest. Fresh English goes in the sibling `drafts/` directory;
  active translations and game builds remain unchanged during drafting.
- Added `tools/dialogue_retranslate.py` for dry-run assignment preparation,
  source-only reading with neighbouring context, and isolated draft validation
  against exact assigned IDs and fingerprints. It creates no Japanese dumps.
- All six requested GPT-6.1 Sol / medium translators completed their assignments
  in two waves of three: 669 + 625 + 644 + 647 + 648 + 655 = 3,888 rows examined
  and freshly translated. Full isolated validation passes with no errors,
  missing glossary tokens, untranslated records or measured overflow warnings.
  The isolated checker now fails on unknown tokens and text-length warnings.
- Added 13 glossary entries with source evidence and explicit proposed status
  where the English is not settled. Existing glossary entries are unchanged.
  Disambiguated the Sirius faction from the Aquarion pilot; unified the food
  label as Grilled Trident and verified Pinion Halberd against a licensed listing.
- Reviewed name normalization changed 33 fresh-draft rows; preserved agent
  originals in `before_name_pass/` and exact edits in `coordinator_changes.json`.
  All 54 active old files and archived copies still match the starting hashes.
  The run's `REVIEW.md`, `review_notes.json` and `validation.log` record coverage,
  decisions and remaining review points. No promotion, build or release;
  independent full meaning proofreading and in-game layout checks remain future work.

## 2026-10-07 — Unbuilt: two name fixes

- 「ギアスの呪縛」 = "Curse of Geass" (skill, RPW + 2 EBOOT strings). Unleveled skills may use 30 bytes
  (`rpw_text.UNLEVELED_SKILLS`; Jigoku's skill overflow happened at 32 + NUL).
- クエント製センサー = "Quent Sensor" (part, matching glossary クエント = Quent).
- Found while reviewing Jigoku-hen screenshots; the rest of that feedback was for the other project.

## 2026-10-02 — Build 0.5.1: art outside the texture pack, user decisions

- **Test ISO:** `work/output/iso/0.5.1/Tengoku-hen-English-0.5.1.iso` (RPCS3 only, local), sha256
  `cf6bf7f6ae8d12d4c8bba0da28ac73cc2dfb97a3589dda844a1385934872ce3a`. Verified: 82 files through both
  trees, 12 replaced; 179 tests pass (2 skipped). Not booted.
- **New art archives** (`build.json` `extra_art` / `disc_files`; `iso_write` replaces whatever the build lists):
  - **`DATA/ANIME/EFFPS3.CPK`** (`tools/eff_art.py`, `docs/ART_EFFPS3.md`): 95 members.
    - 90 location captions (79 catalog entries).
    - Episode headings "Episode N" / "Final Episode", plus the missing "World Without End" title.
    - Jigoku's berserk banner (byte-identical to its shipped member).
    - The title Library submenu: Robot Library / Character Library / Glossary / Sound Select / Scenario Chart.
    - Members the original stores compressed stay compressed (275 MB).
  - **`DATA/BTLC/CMN.CPK`** (`tools/cmn_art.py`, `docs/ART_CMN.md`):
    - MAXIMUM BREAK lettering: Jigoku's art, with the 9 animation records re-located big-endian in Tengoku.
    - Combo Attack, Counter, Re-Attack, Support Attack, Support Defense. Stored raw.
  - **`DATA/BTLC/OP.CPK`** (`tools/op_art.py`, `docs/ART_OP.md`): 31 opening-demo series captions, named as in
    `rpw_names` series. Stored raw.
  - **`DATA/AIDDATA/AIDDATAPACK.CPK`** (`tools/aid_art.py`, `docs/ART_AIDDATA.md`): 65 member-1 sprite cells.
    - 26 Jigoku cells reused; 35 new ones (Sub Order, Sortie/Locked, Combine, Spirit icons, effect words,
      title/new-game headings).
    - Stored raw.
  - **TPACK map badges:** "Aboard" / "Multi-Action" (`map_badges.json`).
- **User decisions applied:**
  - 尽きぬ水瓶 = "Inexhaustible Water Gourd".
  - 超銀河 = "Super Galaxy" (official): Super Galaxy Gurren Lagann / Dai-Gurren. 28 literal replacements in 16
    files, including voice g134/g165 and the library.
  - 覚醒 stays "Zeal" in menus, with "Awakening" on its title card.
  - `library_text.apply_settled` now needs `user_approved` to change a user-confirmed term.
- **Wording:** "Re-Attack" in the battle label and the weapon-requirement line (was "Attack Again").
- **Pending:** the logo wordmark and 天獄篇 subtitle (new logo art needs approval), Sound Select / Scenario Chart
  header plates, the 作品名 label, the 新地球皇国 支配率 HUD.
- **Runtime checks:**
  - Compressed EFFPS3 / TPACK art: a map intro caption, Episode 1, Episode 10+, the final episode,
    the berserk cut-in, Title > Library.
  - Maximum Break playback (big-endian records).
  - Battle labels.
  - Opening demo captions.
  - D-Trader / effect popups.
- **Install cache:** all outputs differ from 0.5.0. Remove `INSCO/DATA0014.DAT`, `DATA0141.DAT` and `DATA0046.DAT`.

## 2026-10-02 — Build 0.5.0: executable UI text, team names, title cards

- **Test ISO:** `work/output/iso/0.5.0/Tengoku-hen-English-0.5.0.iso` (RPCS3 only, local), sha256
  `1b074c0013d9b5440a779f68227581113353b0cf13a3867b41207b8953ce0fcb`. Verified: 82 files through both
  trees; 123 tests pass (2 skipped). Not booted.
- **Executable UI text** (`tools/eboot_text.py`, `docs/UI_EBOOT.md`):
  - 3,535 distinct strings in English: menus, system and help text, rewards, D-Trader, abilities,
    library, stage titles, BGM titles, date/location cards, default team names, defeat quotes, DLC.
  - Sources: 2,195 reused (project tables first, then Jigoku's exact English); 1,340 from 26 agent briefs.
  - Inventory: `work/tengoku/research/eboot_strings.json`.
- **Draw-time hook** (`tools/ui_hook.py`, `tools/ppc_exec.py`, `docs/UI_HOOK.md`, research
  `work/tengoku/research/eboot_hook.md`):
  - **Site:** a branch at VA 0x141a0, where the cp932 and UTF-8 drawer paths join, to a 93-instruction
    stub after the VWF stub.
  - **Table:** FNV-1a open-addressing table (`UIH1`) at VA 0xF00000, folded into the data LOAD (Jigoku's
    hardware-proven layout). 3,494 entries; 40 format/fragment strings and 1 over-long entry deferred.
  - **UTF-8 keys:** produced by an emulation of the game's converter. It was validated by interpreting
    the real machine code on 4,466 UTF-8 strings (all identical).
  - **Gates:** byte isolation, readback, stub execution in the interpreter, and the SRVC table offset.
  - EBOOT grows to 16.4 MB.
- **Team / squad names** (`tools/squad_text.py`):
  - 296 names, 9,001 literals in 156 stage members, rewritten in place (all within 62 bytes).
  - Research showed they are display-only: teams are identified by number and nothing compares names.
  - Combined rebuild with the mission strings; every literal is read back byte-wise.
- **Textures** (`tools/gtf.py`, `tools/texture_art.py`, `docs/TEXTURES.md`):
  - All 128 Japanese episode title cards re-rendered in English in the original style. The catalog
    `work/translation/en/ui/title_cards.json` takes its English from the stage titles.
  - Jigoku's "AT" support badge reused (pixel-identical source).
  - Art members stored CRILAYLA-compressed (new compressor, round-trip checked); TPACK is 31 MB.
  - `tools/cpk.py` / `cpkpatch.py` / `verify_archives.py` handle archives over 64 MiB.
- **Consistency fixes:**
  - 気力 = "Morale" everywhere (63 reused Jigoku strings and 5 RPW skill names were "Focus"/"Foc").
  - Spirit names as in Tengoku ("Persist", "Wall", "Fighting Spirit"); "ZERO System".
  - Glossary Sphere names; private-use glyphs replaced by ASCII terrain labels.
- **Runtime checks needed:**
  - The hook: boot, menus, help text and UTF-8 labels.
  - Centred and right-aligned labels: they are still measured on the Japanese (phase 2).
  - Formatted messages stay Japanese (phase 3).
  - Compressed title cards and badges: does the game's decompressor accept them?
  - Fit of long help, date and synopsis lines; team names on the map panel.
- **Install cache:** every output differs from 0.4.3 (the font allocation shifted). Remove
  `INSCO/DATA0014.DAT`, `DATA0141.DAT` and `DATA0046.DAT` before testing.

## 2026-10-02 — Build 0.4.3: mission conditions in English

- **Test ISO:** `work/output/iso/0.4.3/Tengoku-hen-English-0.4.3.iso` (RPCS3 only, local), sha256
  `cfcdf589663d40cd9e3e206dcf4babe7d31502aec815e8f4e225eead9ef1cdad`. Verified: 82 files through both
  trees; 78 tests pass (1 skipped). Only STGZ3OF2.SDAT differs from 0.4.2.
- **New `tools/mission_text.py` and `docs/UI_MISSION.md`:**
  - Covers the victory / defeat / SR Point texts in each map script's `OPERATE_TBL` str_tbl: 287 distinct
    strings in 110 stage members, all translated (`work/translation/en/ui/mission.json`).
  - Roles come from `id_tbl` (groups of 8: flag, 3 victory, 3 defeat, SR), never from the wording.
  - Sources: 2 lines from Jigoku's hook, 285 from 5 agent briefs.
- **Runtime placeholders kept verbatim** (EBOOT table at 0x9E1198): 主人公フルネーム, ヒビキＡ,
  ヒビキＮ, カミシロＮ (the protagonist's changeable name, like `$n` in the story) and
  ローカルワーク０-２ (per-map counters). The checker enforces their count.
- **Build:**
  - Tokens are expanded and each paragraph is wrapped to 38 full-width cells.
  - The Lua literal is written byte-wise (`
`, 0x5C doubled).
  - Each member is read back; `id_tbl` and all bytes outside str_tbl stay unchanged.
  - 282 of 287 strings fit in the Japanese line count or fewer; 5 need one or two extra lines.
- **Harmonized wording:** "Turn N begins.", "by turn N's Player Phase", "Defeat all enemies.",
  "X is shot down." (defeat).
- **Not in scope:** team/squad names (TOUROKU / ENEMY_TBL / SC_ calls). They double as IDs; Jigoku
  translated them only at draw time.
- **Runtime untested:** the mission panel width and line count, and placeholder substitution inside
  English text.

## 2026-10-02 — Build 0.4.2: RPW name tables in English

- **Test ISO:** `work/output/iso/0.4.2/Tengoku-hen-English-0.4.2.iso` (RPCS3 only, local, not
  published), sha256 `57e1df433c59b9977a4f80b9aa1de85c1a3061976382aa204fe486f52cc15c92`. Verified:
  82 files through both trees; 74 tests pass (1 skipped).
- **New `tools/rpw_text.py` and `docs/UI_RPW.md`:** a verified pointer schema for the RPW name columns,
  covering:
  - pilot display / family / given names
  - robot short and full names
  - weapon short and full names
  - skill names, part names, series titles and shoot-down quotes
  
  This is 3,041 distinct strings in 11,472 cells; all now have English (`work/translation/en/ui/rpw_names.json`).
  - Reused: the glossary (pilot names split from glossary full names, record by record) and Jigoku's
    weapons/skills/parts/enemy_names/name_pieces tables.
  - New: 13 agent briefs (`work/tengoku/rpw_briefs/`, answers in `work/translation/en/ui/rpw_new/`).
- **Build:** `game_build` appends the English after the j-string pool and repoints only schema cells
  plus the Spirit cells, then reads every pointer back and checks that all other bytes are unchanged.
- **Out of scope:**
  - Skill and part descriptions: in Jigoku, part descriptions corrupted memory at boot.
  - Debug-only labels (パ・/ロ・, p-debug/r-debug).
- **Limits enforced:**
  - Display name 15 characters (Jigoku's 31-byte battle speaker overflow).
  - Skill names 13 characters (32-byte level-up slot).
  - Part names fit within the largest original boost-p record.
  - Robot/weapon short names 15/18 characters.
- **Consistency fixes:** 無限拳 family = "Infinity Punch" (not Jigoku's "Mugen Attack"), イナズマキック
  family = "Lightning Kick", 神来無限掌 = "Divine Infinity Palm", サスマタコレダー = "Sasumata Collider"
  (voice g195 aligned), 拡散構造相転移砲 = "Spread Phase-Shift Cannon" (voice g159 aligned), story
  "Miracle Triple Lightning Kick" (dlg_2099). Angel unit names drop the leading "the".
- **Runtime untested:**
  - Name fit on each screen.
  - Shoot-down quotes up to 143 bytes (original max 71; Jigoku never changed them).
  - Whether any other native buffer limits these names.
- **Before testing:** remove `INSCO/DATA0014.DAT` (RPW) and `DATA0046.DAT` (SRVC) from the RPCS3 install
  cache. The font (`DATA0141`) is unchanged from 0.4.1.

## 2026-10-02 — Build 0.4.1: battle voice in the game

- Test ISO `work/output/iso/0.4.1/Tengoku-hen-English-0.4.1.iso` (RPCS3 only,
  local, not published), sha256 `cb00aa05a1ed240b4aadf7f0006089a154108df2188b7d21ef8014fb1bcc75c6`.
  Verified: 82 files hashed through both trees; 69 tests pass (1 skipped).
- New `tools/voice_build.py`; `game_build` now rebuilds `DATA/BTLC/SRVC.BIN`
  with all 48,143 translated battle-voice strings (283 of 368 blocks edited)
  and rewrites the EBOOT block table after the VWF patch; `iso_write` carries
  SRVC.BIN. Independent readback (`srvc_check`) clean.
- SRVC.BIN 3,499,808 -> 4,946,576 bytes. Blocks 217 (Hibiki), 275 (Rand),
  295 (Ledo), 336 (Sousuke) are larger than any original block (up to 76,048 B
  vs 54,016 B): test those voice sets first in case the game caps block size.
- Every output differs from 0.4.0 (font allocation included), so the RPCS3
  install cache `INSCO/DATA0014.DAT`, `DATA0141.DAT` and `DATA0046.DAT` must be
  removed before testing.

## 2026-10-02 — Battle voice: all lines translated

- New `voice.py export` / `merge` and agent briefs (`work/tengoku/voice_briefs/`,
  302 briefs of up to 80 rows); answers in `work/translation/en/voice_new/`.
  All 302 briefs done and merged: 48,143 / 48,143 battle-voice block strings
  now have English (21,254 fresh, the rest reused from Jigoku). `voice check`
  OK; 69 tests pass (1 skipped).
- Speakers settled for 203 voice sets from the lines themselves; 112 differ
  from Jigoku's guess (e.g. g083 Garrod, g092 Girtar, g103 Clouseau, g106 Crowe,
  g117 Code: Blue, g118 Code: White, g158 Setsuko, g168 Chiko, g213 Heero,
  g179 Traia/AG, g292-g295 Ledo/Chamber). Jigoku's guess kept as `jigoku_token`.
- Reviewer fixes by hand to awkward or mistranslated lines, and project-wide
  consistency passes: 可能性 = "possibility", 強化人間 = "enhanced human",
  アホウドリ = "Dumbatross", Spirit Commands as in the story ('Gain', 'Vigor',
  'Alert', 'Persist', 'Valor'), the four-phrase refrain wording, "Invincible
  Robot(s)", Duo's 死神 = "Death", ZERO System = "ZERO", game title 'SRW Z3:
  Tengoku-hen', no "Lady"/"-chan"/"Senpai" where the story drops them.
- Glossary: Reccoa (レコア, proposed).
- Not yet built into the game. 695 segments exceed 36 characters (mostly long
  cut-in and suspend-screen lines with no break in the Japanese); they wait
  for the in-game width test. 497 Jigoku conflict rows still to review.

## 2026-10-01 — Battle voice: Jigoku English reused

- New `tools/voice.py` (`reuse`, `check`). 26,889 of 48,143 battle-voice block
  strings (56%) now have English from Jigoku-hen's shipped voice translation,
  in `work/translation/en/voice/` (228 voice-set groups); 21,254 remain for
  fresh translation. Same-speaker versions preferred where Jigoku had several;
  497 conflicts flagged for review. Names turned into glossary tokens (3,946)
  and Jigoku-only spellings fixed (Ryoma -> Ryouma, Koji -> Kouji, Shin ->
  Shinn, Zanbanya -> Zabanya). `check` OK. Not yet built into the game.

## 2026-10-01 — Battle voice (SRVC.BIN) phase 1: format, executable table, writer

- No translation, build or deployment; nothing ran in the game. Details and
  evidence: `docs/BATTLE_VOICE.md`.
- `tools/srvc.py prepare --apply` puts the pristine SRVC.BIN (3,499,808 B) and
  the reconstructed program ELF in `work/tengoku/prepared/`. The parser walks
  all 368 blocks as the game's parser (VA 0x1390fc) does: 283 with text,
  78,302 line references, 37,187 distinct strings; a no-op rebuild is
  byte-identical.
- Executable block table found from the code, not by integer matching: one
  TOC slot (r2-0x5b54) loaded once at 0x143574, start read 0x1390a0, partial
  read 0x13c164 (offset tab[id], length tab[id+1]-tab[id]). Table at file
  0x9db0a0 / VA 0x9eb0a0: 369 be32 entries = 368 blocks + end sentinel,
  agreeing block for block with the 368-header scan. No other consumer; the
  HDD install list (`DATA0046.DAT`) has no size. Jigoku's 0x830be0 / 276 are
  not used.
- Binding: every line is reached through exactly one of 74 situation slots
  (labels proposed from content; weapon call-outs in slots 35-52) and one
  rule (condition, weight). Speaker leads per block from Jigoku identity
  transfer (155 blocks with >= 50% shared lines, 121 resolved to glossary
  tokens), weapon names and spoken names; 242 voice-set groups.
- Translation memory vs Jigoku's shipped English: 20,193 of 37,186 distinct
  strings (42,598 of 78,136 references) have an exact Japanese match; 16,993
  distinct strings (35,538 references) need fresh translation; 2,047 matches
  carry conflicting Jigoku English.
- Writer `tools/voice_write.py`: growable pools, same block order/headers,
  rewrites only the table bytes in the executable, then the independent
  `tools/srvc_check.py` readback must pass. Synthetic scratch test: 283
  blocks edited, 254 grown, readback clean. New `tests/test_srvc.py`
  (16 tests); 69 tests pass (1 skipped).
- Open: runtime block-size tolerance (English estimate ~76 KB largest block
  vs 54,016 B original), battle font/encoding path, battle text width
  (unknown), not yet wired into `game_build.py`.

## 2026-10-01 — 0.4.0 playtest ISO: all stage dialogue

- `work/output/builds/0.4.0` + `work/output/iso/0.4.0/Tengoku-hen-English-0.4.0.iso`
  built and verified (82 files through both trees; sha256 de9ac80b…ca56):
  63,553 dialogue records in 281 rebuilt stage members, plus the 0.3.0 Spirit
  UI and library. Runtime not yet verified.
- **Archive fix:** with every stage translated, 54 more STGZ3OF2 members
  outgrew the 16-bit ITOC size columns. Each move to CpkItocH grows the ITOC by
  4 bytes, and the original archive has only 40 bytes before ContentOffset, so
  the first full build stopped ("ITOC would overrun ContentOffset moving id
  207"). `tools/cpkpatch.py` now moves ContentOffset forward (16-aligned, here
  by 176 bytes to 8096) when the ITOC needs the room; ITOC has no FileOffset, so
  readers place members from ContentOffset. `tools/verify_archives.py` accepts
  that move only when the ITOC needs it and the gap is zero-filled. New test
  `test_migration_moves_content_offset_when_padding_is_short` (53 tests pass).
  Independent check: 876 members, 281 replaced read back exactly, 595 untouched
  byte-identical. The stage archive grows from 5.7 MB to 20 MB because
  replacements are stored uncompressed.

## 2026-10-01 — Dialogue batch 12 (ace talks, guidance scenario, previews) translated — all dialogue done

- 2500 ace pilot talks, 2600 guidance scenario and 2700 next-episode / quit
  skits: 2,369 records in 31 slices. All stage dialogue is now translated:
  63,553 / 63,553 records, `check` OK (one known TOO LONG: 604:t_6:4, the
  eleven-Sphere list, which cannot be shortened without dropping names), 52
  tests OK (1 skipped), build dry run OK (281 stage members rebuilt).
- New proposed names: Amano, Rashid, Nene, Ralamia, Gunmarl.
- Settled: game title 『第３次スーパーロボット大戦Ｚ』 = '3rd Super Robot Wars Z'
  ('... Tengoku-hen' / 'Jigoku-hen'); スパロボ = "SRW"; ace-talk opener "Happy
  Ace Pilot! Congratulations, Mr./Miss X!"; preview closer "Next time on '3rd
  Super Robot Wars Z', 'TITLE'"; AG's heart glyph = "~"; Spirit Commands in
  speech use the Jigoku UI names (Valor, Alert, Strike, Gain, Vigor ...).
- Preview titles: The Forbidden Tag Team, The Stolen Earth, The Golden Galaxy,
  Song of the Distant Galaxy, Purgatory!! The Endless Battle!, Save the Earth!
  Young President!, Blast Away the Recession and the Enemies!, Sortie! Tetsujin
  and the Super Robot Army!, Long Live SRW, A Miracle Worth 12,000 Years.
- Consistency passes: 14 repeated lines harmonized, 5 heart/placeholder/title
  fixes, 56 literal names tokenized in 17 files (Aquarion's "Mars"/"Luna"
  Vector halves kept plain).
- Open questions: `work/translation/en/dialogue_proofread_notes.md` (batch 12).

## 2026-10-01 — Dialogue batch 11 (Crowe, Char, Macross Quarter and despair branches) translated

- Crowe route stage 43 (2082a/b), Char route stage 43 (2083), Macross Quarter /
  Vajra route stages 52-54 (2095-2097) and despair route stage 57 (2101a/b):
  3,019 records in 43 slices. Every story stage file is now translated: total
  61,184 records, `check` OK (still one TOO LONG: 604:t_6:4), 52 tests OK
  (1 skipped), build dry run OK (277 stage members rebuilt).
- New proposed names: Howard Glass; generic speaker N.U.N.S. Soldier.
- Settled: 新統合軍 = "N.U.N.S."; 銀河殴り込み艦隊 = "Galactic Raid Fleet";
  Mikage's epithets 若草色の髪の少女 = "girl with the spring-green hair",
  薄紅と金の髪の少女 = "girl with the pale pink and gold hair", 暗黒の翼 = "Wings
  of Darkness" (route-A 2026 rows aligned); 機械天使 = "Mechanical Angel".
- Consistency passes: 43 repeated lines harmonized, 10 Mikage epithet rows
  unified, 115 literal names tokenized in 30 files (Bobby's "Boss" for Jeffrey
  kept plain).
- Open questions: `work/translation/en/dialogue_proofread_notes.md` (batch 11).

## 2026-10-01 — Dialogue batch 10 (Neo Zeon and Amalgam branches) translated

- Neo Zeon route stages 36-40 (2069-2073) and Amalgam route stages 36-40
  (2074-2078): 6,085 records in 80 slices. Total 58,165 records, `check` OK
  (still one TOO LONG: 604:t_6:4), 52 tests OK (1 skipped), build dry run OK
  (261 stage members rebuilt).
- New proposed names: Harute, Katagiri, Trans-Am, Tallgeese, Gwadan, Monad,
  Bani Moraut / Bani, Dmitri Varov / Varov, Shin Getter Robo, Psycho-Field,
  Edward Sachs, Ed Bruiser Sachs; generic speaker Cardinal.
- Settled for these branches: ミネバ様 = "Lady $$ミネバ$$", 姫様 = "Princess";
  Neo Zeon 大佐 = "Colonel", Tessa's 大佐 = "Captain"; ハマーン閣下 = "Your/Her
  Excellency"; Marida's マスター = "Master"; ミスタ・Ａｇ/Ｋ = "Mr. Ag/K";
  法王 = "Pope", マーティアル教団 = "the Martial Church"; Pinion's 親方 for Sachs
  = "Boss" (not "the Boss").
- Consistency passes: 47 repeated lines harmonized, 323 literal names
  tokenized in 67 files. The names pass now skips "Pirate", "Queen" and
  "Someone" (generic tokens) and Dove's "Boss".
- Open questions: `work/translation/en/dialogue_proofread_notes.md` (batch 10).

## 2026-10-01 — Dialogue batch 9 (Sousuke rescue and Left-Behind Sea branches) translated

- Sousuke rescue route stages 17-22 (2041a/b/c-2046) and Left-Behind Sea route
  stages 26-29 (2054a/b-2057, +2222): 5,535 records in 75 slices; the 48
  choice D-Trader rows (2222/2232/2233/2242/2243/2252) were filled from
  identical translated lines. Total 52,080 records, `check` OK (still one TOO
  LONG: 604:t_6:4), 52 tests OK (1 skipped), build dry run OK (241 stage
  members rebuilt).
- New proposed names: Rick, Ogre Family, Melara, San Carlos, Scott SP; generic
  speakers Researcher, Newscaster, Mariemaia Soldier, Defense Force Member, AS
  Pilot, FB Member, AT Pilot, Kugel Fleet Crewman.
- Settled: 了解 = "Understood" (never "Roger"); おキツネ博士 = "Dr. Fox";
  Orb's 首長官邸 = "Orb Union Official Residence"; PLANT 議員 = "Councilwoman";
  クーゲル船団 = "$$クーゲル$$ Fleet"; Parinuri's ラケージ様 = "Lady $$ラケージ$$".
- Consistency passes: 14 repeated lines harmonized, 12 plain Hideauze /
  Left-Behind Sea mentions tokenized, 3 plain "Straus" rows tokenized, literal
  names tokenized in 50 files (Dove's "Boss" for Beck and Lukkage's "Great
  Pirate" title kept as plain text).
- Open questions: `work/translation/en/dialogue_proofread_notes.md` (batch 9).

## 2026-10-01 — Dialogue batch 8 (Blue Earth and Dragon's Hive branches) translated

- First branch batch after route A: Blue Earth route stages 4-11 (2202,
  2014-2025, including its North America / Japan split) and Dragon's Hive route
  stages 17-20 (2212/2213, 2035a/b-2038a/b): 7,116 records in 96 slices; the
  19 D-Trader variant rows were filled from identical translated lines. Total
  46,497 records, `check` OK (still one TOO LONG: 604:t_6:4), 52 tests OK
  (1 skipped), build dry run OK (208 stage members rebuilt).
- New proposed names: Schenberg, Peterson / Peterson Base, Jona, Gihren Zabi,
  Tokiwa, Guren, Nataku, Uzumi Nara Athha, A Baoa Qu, Aprilius City, Siegel
  Clyne, Cosmic Era, Ryuusuke; ZAFT Soldier (speaker).
- Settled: 総帥 = "leader"/"the Leader"; Federation 議員 = "Congressman";
  AG addresses Hibiki as plain "$n"; the Sidereal's ボス = lowercase "the boss";
  Takeru's 兄さん = "Brother"; Rand's 親方 stays "the Boss".
- Consistency passes: 79 repeated lines harmonized within their stage, 195
  literal names tokenized, 5 AG "Mr. $n" rows and 2 Sidereal "Boss" rows fixed.
  Route-A fix: 2013_02 93:t_2:116 (借りを返す) now reads as revenge.
- Open questions: `work/translation/en/dialogue_proofread_notes.md` (batch 8).

## 2026-10-01 — Dialogue batch 7 (stages 59-61 and the finale) translated

- Batch 7 = 2103 (59 邪神降臨), 2104 (60 永遠へ), 2105 (61 黒い太陽) and the
  final stage 2106a-d (果てなき世界, including the ending): 5,515 records in 70
  slices. Route A is now translated end to end: 39,381 records, `check` OK
  (still one TOO LONG: 604:t_6:4), 52 tests OK (1 skipped), build dry run OK
  (167 stage members rebuilt).
- New proposed names: the 12 ネオ・ angel speakers ("Neo Hamaliel" ...) and the
  bare zodiac angels (Malchidael, Asmodel, Muriel, Verchiel, Zuriel, Hanael,
  Cambiel, Barchiel); Jerid, Kimiko, Artesia, Tolle, the Barkoff Squad
  (Barkoff, Godan, Kochack, Zaki), Euphie, Idea, Milliardo, Clyne, Makiko,
  Tanaka; keywords Super Team Gurren, The Big, Megadeus, Rukbat System,
  Akihabara.
- Settled renderings added to `docs/DIALOGUE_STYLE.md` ("Endgame renderings"):
  Messenger of the Sun (Tetsujin exception to "emissary"), infinite power,
  offerings (贄), the Boss (Rand's 親方), Dad/Mom/Sis for Hibiki, Heavenly
  Prison, causal horizon, hyperdimensional world, Cartwheel Galaxy, and others.
- Consistency passes: 148 repeated lines harmonized within their stage, 150
  literal names tokenized, 1 Earth Sphere token. Manual fixes: Insaraum token,
  Book of Genesis, Zechs's sacrificial-stone lines, Advent's "Mere humans have
  no right to deny me!", Class 3-4 naming, speaker tokens in 2106_24.
- Open questions are in `work/translation/en/dialogue_proofread_notes.md`
  (batch 7 sections).

## 2026-10-01 — Dialogue batch 6 (stages 49-58) translated

- Batch 6 = 2089-2091, the 2250/2251 choice (route A = Shin Getter Dragon),
  2092-2094, 2098, 2099 (the hope/despair choice; route A = hope), 2100a/b,
  2102: 6,828 records in 91 slices. Total 33,866 records (all dialogue on
  route A through stage 58), `check` OK (still one TOO LONG: 604:t_6:4),
  52 tests OK (1 skipped), build dry run OK (155 stage members rebuilt).
- 23 new proposed names, among them Wing Zero, Quantum System, the Heavenly
  Pillar, Ambriel the Overriser, Verchiel the Heat, Zuriel the Unbreakable,
  Chaos Leo, Chaos Anguis, the Dimensional Generals Dhritara and Virupaksha,
  Adnachiel (Advent's name for Vildark), bare Hamaliel and Sol.
- Settled renderings added to `docs/DIALOGUE_STYLE.md`: psychic waves, the
  Heart of Space, the force that seeks to exist/vanish, emissary / emissary of
  God, great collapse, the void, degeneracy reactor, Spiral Man, Galactic Raid
  Fleet, the new Buster Machine No. 3, Shin Shine Spark, god-killing power,
  machine fusion, forerunner (先駆者), the Exalted Ones and "Salus" for the
  True Disciples (provisional), "Lord Advent" in their mouths vs White's
  "Captain Advent", The Edel's light "nya~".
- Consistency passes: 522 repeated lines harmonized to their first rendering
  within the same stage (mostly repeated scene variants in 2094/2099), 205
  literal names tokenized, 3 Earth Sphere tokens; 8 White "Lord Advent" rows
  set back to "Captain", 4 "pioneer" rows set to "forerunner".
- Open questions for proofreading are appended to
  `work/translation/en/dialogue_proofread_notes.md` (stages 56-58 sections).

## 2026-10-01 — Dialogue batch 5 (stages 39-48) translated

- Stage map extended past 38 (`docs/STAGE_ORDER.md`): Japan route runs 36-40
  (2064-2068), routes merge at 41 (2079); 2240/2241 choice after 42 (route A =
  Shinji, 2081); merge again at 44 (2084). Batch 5 = 2067, 2068a/b, 2079, 2080,
  2240/2241, 2081, 2084-2087, 2088a/b: 7,096 records in 95 slices. Total
  27,038 records, `check` OK (one TOO LONG: the eleven-Sphere list,
  604:t_6:4), 52 tests OK, build dry run OK (130 stage members).
- About 35 new proposed names (Dankuuken, Dancouga, Paradigm City, Yamsk,
  Melissa, Kashim, Irina, Marilyn, Buster Machine No. 2, Takaya, Ryu, Vist
  family, Ricardo, Super Singularity, Esper, ...); unverified spellings flagged
  (Nikero, Kurefushin, Chaos Kapel, Eliphas, Count Purin).
- New passes: `harmonize` (same Japanese inside one scene group -> the first
  English in play order; 261 branch-duplicate rows aligned), Earth Sphere
  tokenizing, name pass (`Princess` now skipped). Settled renderings added:
  Chrono Conservatives, Rainbow Wave, Kalinin's "Ikinasai", Senpai, psychic
  waves, the four-phrase refrain, "I mustn't run away", event control, FMP and
  Unicorn terms. Open items in `dialogue_proofread_notes.md` (様 handling,
  Carlos/Axion, Sardias "shot", D.O.M.E. pronoun).

## 2026-09-30 — Dialogue batch 4 (stages 29-38) translated

- Route A stages 29-38 translated: 2053 (continent 29), 2058-2063 (common
  30-35), 2230/2231 (Japan / Neo Zeon / Amalgam choice), 2064-2066 (Japan
  36-38); 5,643 records in 75 slices. Total 19,942 records, `check` OK, 52
  tests OK; build dry run OK (103 stage members, 465 blank cells left).
- About 20 more names/terms added as "proposed": Mazinger, Burnstraus, Soreil,
  Turn A, Lancerow Dahell / Lancerow, Earth Empire Space Force, Pierre, Planet
  Gabar, Sigma, Trider, Takeo, Michitaro Takeo, Great Knot Punisher, Rika,
  Kurogane Five, Q-chan, Olympus, Science Fortress Research Institute.
- New conventions in `docs/DIALOGUE_STYLE.md`: Megumi's "Mommy"/"Mom",
  `$f`/`$F` kept, Quarreling Twins always tokenized, D.O.M.E. `#pilot` (being)
  vs `#keyword` (facility), Black History, the three route-choice team names,
  Demon God of Light, Lord Hades, Photon Power, Getter Reactor, the Great Void.
- Fixes: literal "feuding twins" (also dlg_2012_02), bare Trider, Topless,
  Getter furnace, institute name tokenized; name pass tokenized 15 literals.
  Open items appended to `work/translation/en/dialogue_proofread_notes.md`.

## 2026-09-30 — Dialogue batch 3 (stages 19-28) translated

- Route A stages 19-28 translated: 2033, 2034a/b (Macross Quarter route
  19-20), 2039, 2040a/b (MQ+Hive 21-22), 2047-2049 (common 23-25), 2220/2221
  (continent / Left-Behind Sea choice), 2050-2052 (Central Continent 26-28);
  4,609 records in 63 slices. Total 14,299 records, `check` OK; build dry run
  OK (81 stage members, 465 blank cells left).
- About 45 more dialogue names/terms added as "proposed" (Links, Seiei,
  Zabi, Noriega, Kinryu, Katsuragi/Nagare, Lelouch vi Britannia, Zeta,
  Destiny, Zambot, Daitarn, Qan[T], V-Con, AS Member...). Several flagged
  unverified (Emilio, Eddie, Physica, Fee, Daita, Kyusaku, Axio Scott SP,
  Infinity Prison).
- Passes: 21 six-dot 「………」 rows -> nine dots, "Dark Legion" -> "army of
  darkness", name pass tokenized 272 literals. New conventions (the quiet
  type, Four-Eyes, Lilin, X-beauty, True War...) in `docs/DIALOGUE_STYLE.md`.

## 2026-09-30 — Dialogue batch 2 (stages 9-18) and batch 3 started

- Story order researched (akurasu flowchart + SRW Wiki, matched to files by
  cast and the choice texts): `docs/STAGE_ORDER.md`. Route A = first option at
  every choice. Batch 2 = stages 9-18: 2011-2013 (Green), 2026-2030 (common),
  2210/2211 (spacequake split), 2031-2032 (Macross Quarter route); 5,802
  records in 78 slices, all translated, `check` OK (9,690 records total).
- Briefs now show Tengoku English already written for identical Japanese.
  `chapter()` groups any 22x0 choice scene with its D-Trader variant.
- Glossary: about 40 dialogue names/terms added as "proposed" (Haran, Amerria,
  Quarter, Danaan, Mars, Top Squad, Neo Lux, O'Connor, Shinka, generic
  speakers...). Name pass tokenized 171 more literals; fixes for Amerria,
  Haran, Mars, Ranka-chan, Shinka applied. New conventions in
  `docs/DIALOGUE_STYLE.md`; open items in `dialogue_proofread_notes.md`.
- Batch 3 planned: stages 19-28 (2033, 2034a/b, 2039, 2040a/b, 2047-2049,
  2220/2221, 2050-2052), 4,609 records in 63 slices.

## 2026-09-30 — 0.3.0 playtest ISO: stage dialogue 1-10

- All 54 slices of stages 1-10 translated (3,888 records, route A), `check`
  OK. `work/output/builds/0.3.0` + `work/output/iso/0.3.0/Tengoku-hen-English-0.3.0.iso`
  built and verified (29 stage members; SDAT v2 round trip; 82 files in both
  trees; sha256 b2bdfd24…e1c230). Runtime not yet verified.
- New `python -m tools.dialogue names [--apply]`: literal English names in
  speech become tokens where the record's Japanese has the term (104 + 8
  applied); `NAME_SKIP` keeps generic "Gundam" and Bobby's "Boss" (= Jeffrey).
- Consistency passes: Tessa's 大佐殿 = "Captain" (Jigoku), "Miss $$スズネ$$",
  "Puppy", Lambda Driver / Double X tokens; Ledo's accented speech
  hyphen-split (69 rows). `tests/test_dialogue_build.py` added (52 pass).

## 2026-09-30 — Dialogue builder and stages 1-8 (toward 0.3.0)

- `tools/dialogue_build.py` writes translated records into the stage Lua
  members, rebuilds STGZ3OF2 and re-encrypts it (make_npdata v2); the build
  decrypts it back and compares. `game_build` (VERSION 0.3.0) includes it, and
  `iso_write` replaces `STGZ3OF2.SDAT` when the build has one. Trial build
  `work/output/builds/0.3.0-trial1` verified (9 members at the time).
- **Encoding fix:** font cells whose trail byte is 0x5B or 0x5D (`[` / `]`) are
  no longer allocated. Letter K had 0x825D: a record ending in K would have
  closed the Lua `[[...]]` string early. The builder now also refuses any
  block containing `[[`/`]]` or ending in `]`.
- Records with several separate 「」 blocks (route-branch lines) keep one
  block per line; checker and builder both handle it.
- Dialogue names settled into the glossary as "proposed" (surname/given-name
  forms such as Chidori, Sagara, Ikari, Ayanami, Katsuragi; call signs Skull,
  Pixie; Z-Chip, Lambda Driver, Third Impact, Central Dogma, Double X...).
  Shared renderings are listed in `docs/DIALOGUE_STYLE.md`; proofreading items
  collect in `work/translation/en/dialogue_proofread_notes.md`.

## 2026-09-30 — 0.2.1 ISO and dialogue stages 1-10 started

- Library voice-actor credits (ACTR) romanized: 199 credits in
  `work/glossary/library_voice_actors.json` (Jigoku's 140 plus 45 researched
  with sources); the builder fails closed on an unknown credit. Robot pilot
  names (PLTN) now come from the glossary (誰か = Someone); the 316 dash and
  developer-note placeholders stay untouched. `・` joins one katakana name and
  is never split (fixed after the dry run caught リディ・マーセナス).
- `work/output/iso/0.2.1/Tengoku-hen-English-0.2.1.iso` built and verified
  (82 files, both trees; sha256 da0215fa…c171f). 47 tests pass.
- New `tools/dialogue.py` (`map`, `export`, `check`) and `docs/DIALOGUE_STYLE.md`.
  Stages 1-10 in story order, route A after the 2200 choice: 2001, 2002,
  2003a/b, 2004, 2005, 2200/2201, 2006, 2007, 2008a/b, 2009, 2010a/b; 3,888
  records in 54 slices of up to 80 rows (never crossing a chapter). Records
  keyed by (member, event, ordinal) as in Jigoku's luarec; 265 rows show
  identical-source Jigoku English. Dialogue box measured at 30 fullwidth cells
  (the game's longest Japanese line), 3 speech lines; `check` wraps with real
  glyph advances (`work/ui/latin_advances.json`) and reports TOO LONG rows.
  Generic speakers added to the glossary (Imperial Soldier, Pirate, Citizen...).
- Translation running at most 6 agents at a time. Not yet built: the Lua
  writer, dialogue encoding in the font, keyword-link rendering and SDAT
  re-encryption (make_npdata -e, as Jigoku).

## 2026-09-30 — Build 0.2.0 and the first test ISO

- New `tools/library_build.py`, `tools/game_build.py`, `tools/iso_write.py`
  (dry run by default; see `docs/BUILD_ISO.md`) and 5 builder tests (45 pass).
- 0.2.0 = ui-0.1.1-vwf Spirit UI + all 1,013 translated library entries. One
  font allocation of 102 cells (82 characters, 20 badges) of 469 free; VWF
  width table and hook as in ui-0.1.1. Library text wrapped to 1216 units
  (38 fullwidth cells, measured from the Japanese); longest line exactly 1216.
  Every library record decoded back and compared; untouched fields and
  members byte-identical; RPW and font archives compared.
- `work/output/iso/0.2.0/Tengoku-hen-English-0.2.0.iso` (4,935,057,408 bytes,
  sha256 cee8c65e…aa03e18): original layout kept, six files appended and
  repointed in both trees, UDF zeroed, one plaintext region, BLJS-10299. All 82
  files verified by hash through the Joliet and primary trees. The first
  verification failed only because it compared primary-tree names to Joliet
  names (the primary tree shortens them); trees are now paired by extent.
- Not tested in game. RPCS3 only (plain ELF). The RPCS3 install cache still
  holds ui-0.1.1-vwf RPW/font copies and must be updated or cleared first.

## 2026-09-30 — Settle library names and character profiles

- 22 research groups (by franchise) settled names with cited sources and wrote
  BASE_RULES profiles (gender with evidence, nickname, position, personality)
  for all 539 pilot entries: `work/glossary/research/*.json`, merged into
  `work/glossary/library_characters.json`. The first run was lost to a usage
  limit (nothing saved); the rerun saved progress incrementally.
- Glossary now 2,415 terms; all 1,463 names used by the library have English
  (official with a source, or proposed where no source exists).
- Precedence fixed in `docs/NAME_RESEARCH.md`: user-confirmed, akurasu Z3.2,
  other akurasu, official English, then Jigoku glossary and shipped text.
- 16 challenges to official names approved in `library_settled.json` with the
  reason (e.g. Gundam Zabanya, Benkei Kuruma, Supreme God Z, Celestial Being
  mothership, quantum brainwaves); akurasu Z3.2 spellings kept where they are
  the source (Heero Yui, Zechs Marquise, Space Galaxy, Waynewright).
- Split same-name terms: ドロシー (per entry), ムウ#orguss, 地球連邦#00/#awgx,
  国連 vs ＵＮ, 黒い太陽#sol/#aquarion, 早乙女#macross, キッカ, 千葉, 水星,
  モニカ, アリシア#alisia. `retoken` applied 81 prose re-pointings from
  `work/glossary/library_retoken.json` (dry run reviewed first).
- Tool: `research`, `retoken`, `proofread`, `proofread-apply` commands; seeding
  keeps user-confirmed terms, blocks unapproved official changes, and gives
  researched variants their own tokens. `check` passes, all 40 tests pass.
- Meaning proofreading (27 batches, `docs/LIBRARY_PROOFREAD.md`): every entry
  compared with the Japanese; 288 field fixes applied by `proofread-apply`
  (hash-checked against the brief, 0 rejected). Categories: mistranslation and
  reversed direction/referent, omissions, additions carried over from Jigoku,
  restored subjects (pro-drop rule), pronouns from the researched genders.
- Per the user, at most 6 subagents run at once; 11 over-limit agents were
  stopped and rerun (they had saved nothing).
- Name script (`name-script`, dry run reviewed on 25 whole sentences first):
  1,124 literal English names in 468 fields turned into tokens, only where the
  entry's Japanese contains the name; also 'Earth $$スフィア$$' -> 地球圏 and the
  doubled article before 'the ...' tokens. Idempotent (second run: 0 changes).
- Added 四天王 = Four Supreme Generals (franchise English, correcting the old
  precedence) and 地球圏 = Earth Sphere. `seed` no longer resets reuse files.
- Open: 御使い English (user), one rank table for 少尉/准尉/曹長/二尉 and the
  like, remaining misspelled literals with no glossary variant (e.g.
  'Ruunamaria'), then the library builder and in-game checks.

## 2026-09-29 — Start the library translation

- Added `tools/library_text.py` (`seed`, `export`, `check`, `names`; dry run by
  default) and `docs/LIBRARY_STYLE.md`. Names are glossary terms bound to
  Tengoku library fields; prose refers to them as `$$token$$`, as in Jigoku.
- `work/glossary/library_terms.json`: 1,734 terms seeded from Jigoku's glossary
  (bound by the pairing report), the akurasu Z3.2 mech and series lists, and
  `work/glossary/library_settled.json` (researched decisions with sources).
  User-confirmed Jigoku terms are never overridden.
- Refreshed the Jigoku glossary reference to 1,176 terms to pick up the user's
  2026-09-28/29 corrections; the 2026-09-11 snapshot is kept alongside. Saved the
  akurasu Z3.2 pilot/mech/series pages and the SRW glossary page as sources.
- Reused Jigoku's English for 293 entries whose Japanese is unchanged
  (`kw_reuse`, `pt_reuse`, `rt_reuse`), remapping Jigoku entry-id tokens and
  keeping Jigoku's meaning where Tengoku made a bare name ambiguous (アイム).
- Trial batch kw_000 (20 keywords) translated by a subagent and reviewed:
  complete, validated, careful with gender; its name proposals showed that
  names must be settled centrally (9 of its Sphere names differed from akurasu).
  Style corrected to American spelling, which the Jigoku corpus actually uses.
- Remaining 22 batches (700 entries) translated by subagents. **Draft coverage:
  143/143 keywords, 539/539 pilots, 331/331 robots.** Every batch file holds
  exactly its brief's entries; every agent reports all entries examined and
  none left untranslated; `check` passes with no errors; all 40 tests pass.
- `kw_113.json` disappeared after its agent reported it written and checked;
  cause unknown. The agent restored it from context (2 of its 78 name
  proposals could not be recovered; no entry text lost). Agents shared one
  scratch folder and overwrote each other's `build.py`: give future agents
  per-batch scratch folders and verify outputs against briefs after every wave.
- Not done yet: 1,108 name proposals await settlement (40 conflict between
  batches) and 648 prose names are not yet glossary terms; proofreading;
  splitting same-English different-person terms (ドロシー, ムウ); a library
  builder, font coverage and in-game verification. The draft is not final.

## 2026-09-29 — Compare Tengoku library entries with Jigoku

- Added `tools/library_compare.py` (dry run by default) and 4 tests. It copies
  Jigoku's original library archives read-only from its ISO into ignored
  `work/jigoku_ref/` with hash checks, pairs entries one-to-one by name, then by
  description, and records the Jigoku English available for each pair.
- Wrote `work/glossary/library_jigoku_match.json` and `docs/LIBRARY_JIGOKU.md`.
  Of 1,013 Tengoku entries, 618 pair with Jigoku: 293 unchanged descriptions,
  83 minor edits, 209 partly rewritten and 33 rewritten; 395 are new.
- Spot checks rejected an automatic partial-name pairing (3 of 4 were wrong);
  those are now review hints only. All 40 tests pass. No game data changed.

## 2026-09-29 — Reorganize the repository to the AGENTS.md layout

- Removed the other project's release rules from `AGENTS.md` (user edit).
- Moved the target glossary, the Jigoku glossary reference and its README to
  `work/glossary/`. Moved the Jigoku UI pack, the Spirit RPW schema and audit to
  `work/ui/`, and the Spirit text to `work/translation/en/ui/`. Transfer
  manifests use folder-relative paths and still match.
- Moved the ui-0.1.0 and ui-0.1.1-vwf builds and the fresh VWF game copy to
  `work/output/`. `work/tengoku/game-ui-0.1.0` stays in place because RPCS3
  registers it. `activation.json` still records the copy's old source paths
  as history; its backups did not move.
- Updated tool paths and default outputs (`ui_spirits`, `inventory`,
  `ui_build`, `ui_vwf_build`, `ui_deploy`, `ui_activate`) and current docs.
  Historical changelog entries keep their original paths.
- `.gitignore` now tracks `work/glossary/`, `work/ui/` and `work/translation/`,
  and ignores the rest of `work/` and the new `incoming/` folder.
- `python -m tools.ui_spirits check` passes; all 36 tests pass. No game,
  cache, emulator or build bytes changed.

## 2026-09-11 — Activate VWF in the registered game and UI cache

- User authorized “Do it.” Verified RPCS3 was closed, the registered Tengoku
  folder was unchanged, and its three patch files plus both installed cache
  files matched the expected previous build.
- Added `tools/ui_activate.py`: dry-run by default, closed-emulator guard,
  source/build/hash validation, verified backups, staged replacements and
  rollback on failure. Reviewed the dry-run's six exact destinations.
- Applied ui-0.1.1-vwf EBOOT, RPW and font to the registered `game-ui-0.1.0`
  folder and matched RPW/font to Tengoku's `DATA0014.DAT` / `DATA0141.DAT` cache.
  Updated the existing game's deployment manifest to the new build version.
  The folder name and RPCS3 registry stay unchanged for the user's usual entry.
- All five binaries and the deployment manifest passed readback; all six
  prior files have verified recoverable backups recorded in
  `work/tengoku/activations/ui-0.1.1-vwf/activation.json`.
- No rendering changes or new runtime tests in this activation; the build's
  earlier 36 tests remain the reported test evidence. VWF boot/layout still
  await user navigation. No save changes, game input or publication.

## 2026-09-11 — Port Z3.1-style VWF to Tengoku

- Read Z3.1's `vwf_stub`, `apply_vwf`, single-letter encoding/raster code and
  badge handling. Implemented a target-specific hook at Tengoku VA 0x147dc,
  with independent allocation in its executable gap and no legacy addresses.
- Added `tools/self_elf.py`, `tools/vwf.py`, `tools/ui_vwf_build.py` and VWF
  encoding support in the scoped RPW writer. The original pair builder remains
  reproducible. The deployer handles the matched three-file VWF build.
- Resolved the former analysis-only ELF limitation by verifying every allocated
  section is covered by an authenticated program LOAD and matching RPCS3's
  program-ELF reconstruction algorithm. The five program HMACs pass; the
  developer ELF digest remains unmatched and runtime validation remains open.
  An isolated RPCS3 decrypt helper did not produce an output and was stopped;
  no independent RPCS3 CLI comparison or emulator boot is claimed.
- Dry-ran and reviewed all 129 intended fields, built ui-0.1.1-vwf, and read back
  its executable and two CPK archives. Allocated 62 letter cells and 20 badges
  from 469 target blank cells; appended 4,696 pool bytes. Inspected the font
  sample and checked clipping bounds for every generated glyph.
- **36 tests passed**, including Capstone-decoded stub execution covering
  proportional widths, unchanged Japanese pitch, table bounds, and register,
  CR and caller-memory preservation. VWF text/badge encoding and full-family
  RPW preservation pass; existing 32 tests still pass.
- Applied the build to `work/tengoku/game-ui-0.1.1-vwf`; all 82 copied disc files
  passed readback. Found and hash-matched the old installed Tengoku RPW/font
  cache files. Asked the user whether the game is stopped before activation.
  Registered game/cached files remain the old build. No game input, installed
  data changes, source changes, save changes or publication were performed.

## 2026-09-11 — User reports reaching the patched game

- User reports being in game. Read-only checks confirm RPCS3 registers BLJS10299
  to `work/tengoku/game-ui-0.1.0` and exposes a running Tengoku window near 60 FPS.
- No input was sent to the emulator. Screen capture returned a different
  foreground app, so translated Spirit names/descriptions/badges and layout
  remain visually unverified. Navigation continues to belong to the user.

## 2026-09-11 — Apply the Spirit UI patch to a game copy

- Added `tools/ui_build.py`: append-only RPW string storage, exact per-field
  repointing, separate name/badge roles, target-derived blank font allocation,
  paired Latin glyphs on both pages, and independent archive/text readback.
- Derived Tengoku's renderer mapping and RPW loader/record stride from its
  own executable. The analysis-only SELF reader verifies program-section
  HMACs; its incomplete whole-file reconstruction is never deployed.
- Built ui-0.1.0: 129 translated fields, three preserved sentinel fields,
  2,476 appended pool bytes and 296 allocated cells from 469 blank/unassigned
  target cells. All 133 unrelated font members and all unrelated RPW bytes
  remain intact. Inspected a generated font contact sheet, not a game screen.
- Added five meaningful writer/encoding regression tests; **32 tests passed**.
  Dry-ran and reviewed the complete English patch plan before building.
- Added and dry-ran `tools/ui_deploy.py`, then applied the verified RPW/font
  archives to `work/tengoku/game-ui-0.1.0`. Rehashed every pristine source and
  read back all 82 copied disc files. Original executable, ISO, stage scripts,
  voice data, reference assets and saves remain unchanged.
- The user took over RPCS3 navigation during Add Games. No registration,
  boot, installed-data update or in-game Spirit fit is claimed. Runtime and
  layout flags stay false; no release was published. See `docs/UI_BUILD.md`.

## 2026-09-11 — First UI translation batch: Spirit commands

- Derived and reviewed the target RPW Spirit table: 44 records of 20 bytes,
  three string fields each. Examined 132/132 fields; authored 129 translations
  and explicitly preserved three empty/no-command sentinel fields.
- Added a partial active target glossary containing only 42 Spirit terms,
  with Tengoku name-field identities, proposed naming status and explicit
  unverified binary integration. No legacy numeric IDs were adopted.
- Added per-occurrence names, descriptions and effect abbreviations in
  `translation/ui/spirit_commands.json`; quoted command names use the same
  glossary tokens as the command names. Plus and unknown variants are retained.
- Corrected/clarified Bonds' healing scope, Fury's abilities/skills and ALL
  attack penalties, final rates for Focus/Focus+, Accel's duration, and healing
  targets. Other valid reference wording remains unchanged.
- Added the target Spirit schema and an active audit separate from the imported
  reference. Font metrics, encoding, layout and draw consumers remain unverified.
- Added source-driven coverage, fingerprint, glossary identity, number, control,
  line-count and unknown-state checks. All 27 tests passed, including intentional
  missing/duplicate entries and same-English/wrong-identity regressions.
- Dry-ran and exported readable/structured text under `work/tengoku/ui/`. A
  bounded scan of 120,363 indexed candidates reverified 299 matching original
  spans; eight source strings are already bound and 291 need classification.
  This includes dialogue/design notes and is not UI coverage or missing totals.
- Recorded the inherited naming basis, a limited Tengoku wiki effect cross-check,
  an embedded target UI layout hint, and remaining work in `docs/UI_SPIRITS.md`.
  Updated glossary guidance, the handoff, UI checklist, pipeline guide and README.
- Documented why the inherited plus-variant/SP-cost-only note is not a Tengoku
  assumption. Final checks confirmed the export equals the validated authoring
  data and all 68 imported assets plus BASE_RULES remain unchanged.
- No dialogue/voice translation, game binary edit, font patch, deployment,
  emulator/installed-data/save change or release occurred.

## 2026-09-11 — First Tengoku source/archive pipeline

- Recorded the user's work allocation: primary agent owns ROM hacking,
  pipeline engineering and UI translation; dialogue/voice translation belongs
  to other agents after scoped source bindings and briefs are ready.
- Added generated-data exclusions, Tengoku-specific local configuration and
  dry-run-first source commands. No Git repository was initialized.
- Ported/reworked the ISO reader with Joliet names, bounds/path checks and
  streamed multi-extent aggregation. Extracted and hash-verified all 82 logical
  files, including the correctly joined 1,580,686,480-byte WP.CPK.
- Rechecked original PARAM.SFO (BLJS10299), recorded the whole ISO SHA-256 and
  later reverified the original ISO and every extracted file.
- Decrypted the combined stage SDAT offline, recording tool/input/output hashes.
  Indexed 876 members, 716 text members, 66,919 long literals and 283 source-comment
  scene hints without parse failures. These are not verified dialogue bindings.
- Added strict read-only RPW/library parsers: 24 chunks, 5,535 string slots,
  143 keyword, 539 pilot and 331 robot records. Generated 1,883 unreviewed glossary
  candidates without adopting legacy IDs or creating an active target glossary.
- Added initial UI/artwork discovery: 120,363 mixed-source candidates, 4,192
  exact-reference matches and 135 artwork member fingerprints. No UI family,
  actual consumer, display width or translation was marked verified.
- Hardened the ITOC writer and added an independent metadata verifier. Eight
  archives (2,088 members) rebuilt byte-identically. A 70,052-byte synthetic stage
  member migrated from DataL to DataH and preserved all other 875 payloads.
- Fixed cumulative ItocSize updates during multiple DataH moves. All 14 unit
  tests passed, including multi-extent and malformed ISO fixtures, Lua lexical
  boundaries, no-op preservation, multiple growth migrations and shrinking.
  Existing actual archive outputs also passed the final independent verifier.
- The archive CLI now performs independent readback after writing; its stage
  no-op smoke check preserved all 876 members. Final reference checks confirmed
  all 68 manifested assets and the original BASE_RULES remain unchanged.
- Updated the README, handoff and UI checklist; added `docs/PIPELINE.md` with
  commands, provenance, evidence and remaining work. Imported reference assets
  and BASE_RULES remain unchanged; generated source/game bytes stay under work/.
- No dialogue/voice/UI translations, executable/font patches, SDAT re-encryption,
  ISO packaging, game launch, deployment, save/cache changes or release performed.

## 2026-09-11 — Repository readiness review

- Read the required project guidance and inspected the starter workspace.
- Verified all 68 manifested reference assets against their SHA-256 hashes,
  including recorded UI file sizes; all 34 JSON files parsed successfully.
  Confirmed `BASE_RULES.md` remains byte-identical to the source project's copy.
- Recounted 1,141 glossary entries, 2,542 stored UI rows, 17 multiple-English
  groups, 27 translation files, 29 code reading references and 15 repair families.
  The empty target audit still has 41 unstarted categories with unknown totals.
- Confirmed the documented ISO exists with its recorded size and that candidate
  source tools, the SDAT utility and earlier probe reports are available.
- Updated the handoff with this evidence and the absence of Git metadata and
  generated-data ignore rules. No tools or active target inputs were added.
- Reference integrity and prerequisite checks only: no extraction, binary
  round trip, build or runtime test; no game, emulator, saves or release changed.

## 2026-09-11 — UI reference and discovery checklist

- Imported 27 unchanged Jigoku translation JSON files; indexed 2,542 stored
  rows and 2,469 distinct Japanese keys, preserving metadata and duplicates.
- Flagged 17 multiple-English Japanese-key groups for contextual review.
- Added 29 non-executable implementation reading references, five historical
  repair notes and a 15-family repair map, including artwork/layout examples.
- Added a source-driven Tengoku UI checklist and empty target audit template.
  Updated agent instructions and handoff so future UI work uses these guides.
- Recorded hashes for 65 reference assets. These counts are reference inventory,
  not target coverage. No Tengoku UI search, replacement or runtime test yet.
- No game, emulator, saves, runnable build tools or releases changed.

## 2026-09-11 — Imported glossary reference

- Copied the 1,141-entry Jigoku glossary unchanged, preserving English names,
  Japanese keys, series, source references, aliases, notes and statuses.
- Copied its existing pilot/mech source reference files and recorded SHA-256
  hashes in `analysis/reference/import_manifest.json`.
- Marked all numeric identities as Jigoku-only reference data. An active
  Tengoku glossary is not created until target records are matched/reviewed.
- Updated agent instructions and handoff to make the reference discoverable.
- No tools, game files, saves, emulator configuration or builds changed.

## 2026-09-11 — Translation rules and technical handoff

- Imported `BASE_RULES.md` unchanged from the Jigoku-hen project.
- Added `docs/Z3_LESSONS.md`, covering identity, terminology, message-family
  coverage, mission roles, placeholders, layout, storage safety, validation,
  release provenance and installed-cache consistency.
- Preserved the source project's detailed conventions as a historical
  reference, explicitly warning against reusing numeric IDs and stale claims.
- Imported the Tengoku source-format assessment and added discoverable
  project instructions and this starter handoff.
- Documentation only: no game, saves, emulator, builds or release changed.
