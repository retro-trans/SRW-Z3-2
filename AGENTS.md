** Organize folder like this **
work - work folder
    output - contains the file for testing (iso, zip, etc...)
    glossary - contains the one or many json files for glossary
    ui - contains screenshot of actual UI element ingame with label on screenshot if possible, contains files (json,py,...) describe the coordinate, width and height, id and other attributes
    translation/<language code> - contains the target translation of ui element or dialogues or anything that need translation
docs - documents
tools - any tools help with translation
incoming - outside files that need agent to look into

** SOME RULES **
- Avoid contains extensive Japanese scripts (UI elements is fine)
- Identified each build with version 0.x.y (start at 0.1.0)
- Always write change log
- If user told you to remember anything write it down here, make sure to ask user if the new one conflict with old one
- Consider using https://github.com/nationalsecurityagency/ghidra if applicable

** REMEMBER **
- Canonical ability names requested on 2026-12-02: 絶対守護領域 is Absolute Defense System; サイコ・フレーム / サイコフレーム is Psycho-Frame. Preserve the separate established term Psyco Waves unchanged.
- Canonical Rei naming requested on 2026-11-27: unqualified アヤナミレイ is Rei Ayanami in speaker labels and speech. Do not add (Tentative Name); retain that qualifier only for the explicitly qualified full name アヤナミレイ（仮称）. Preserve this distinction during proofreading.
- Canonical character spellings requested on 2026-10-17: Lowen (not Leben), Schlan (not Schran), including full names and linked dialogue/Library references. Preserve these spellings during proofreading.
- Canonical faction terminology requested on 2026-10-17: 御使い is Herald (singular), Heralds (plural). Preserve Evangelion Angels, Aquarion Shadow Angels / 天翅, the pilot Angel and Tenshi as distinct terms.
- Canonical mech spelling requested on 2026-10-16: Chaos Caper, not Chaos Kapel. Preserve it in dialogue and during proofreading.
- Canonical capitalization requested on 2026-10-15: Colony Laser, including scene headings and running speech. Preserve both capitals during proofreading.
- Canonical term requested on 2026-10-15: Psyco Waves (exact spelling and capitalization), including both glossary aliases. Preserve it in running speech and proofreading.
- Font preference confirmed on 2026-10-15: keep the current letter shapes and spacing for dialogue, narration and ordinary text, but remove their added outline. Selected yellow UI labels use a separate alphabet copied from the original font, retaining its thinner native border; never apply that border globally.
- Every new release must work with [Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools).
- Public delivery must support Retro Trans Tools Automatic mode through its registered game library and verified catalog. Preserve separate PS3 and Vita build identities in combined releases.
- The user always tests the public release. Prepare fixes and validated Retro Trans patches for public delivery; a separate local testing ISO does not reach their normal testing workflow. Creating or publishing a GitHub release requires the user's explicit consent for that release. The user accepted 0.5.18 as a one-time exception; this does not authorize future releases.
- Canonical spellings requested on 2026-10-12: Heero Yuy (both pilot and historical leader), Crowe Bluest. Proofreading must preserve these spellings. Yui Ikari remains Yui.
- Additional canonical spellings requested on 2026-10-12: Sacks (not Sachs), Giltar (not Girtar). Apply them throughout active text and preserve them during proofreading.
- Canonical location spelling requested on 2026-10-12: Ameria (not Amerria). Apply it throughout active text and preserve it during proofreading.
- Canonical Godmars name requested on 2026-10-13: Zuul (Emperor Zuul), not Xul or Zul. Apply it throughout active text and preserve it during proofreading.
- Canonical terms requested on 2026-10-14: the Z3 Spirit command 直撃 is Break, and 闘志 is Fury. Use Inazuma Kick, not Lightning Kick, throughout active weapon names and references. Preserve these choices during proofreading.
- Canonical location capitalization requested on 2026-10-14: Earth Sphere. Preserve this proper location name during proofreading; generic uses of sphere remain lowercase.
