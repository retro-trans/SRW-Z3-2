# Compact Sub Order and Team Setup panels — 0.5.57

Prepared for the three supplied RPCS3 screenshots. Publication and live gameplay
confirmation remain pending. This candidate carries all sealed 0.5.56 fixes.

Sub Order uses `Slots` for total capacity and `Left` for remaining capacity.
Only the capacity number's right endpoint moves, from 206 to 193.5 native
pixels. Actual values, digit limits, numeric styles and row pitch are preserved.
Native instruction execution checks 0, 9, 24 and each field's maximum digit
range; labels retain at least 8 pixels of conservative clearance.

The small Team Setup pilot cards use the existing one-cell SKL/DEF/EVD/HIT
alphabet, matching CQB/RNG. Larger training cards already use that alphabet and
are preserved. Mini mech cards use Arm./Mob./Hit and an Upgrades heading.
The full Mech/Wpn Upg wording fits its context-menu button at a 25px quad.
Small movement caps and both footer templates use MV. Changes are bound to
specific FSSA widget fingerprints; ordinary status screens retain their labels.
Four exact runtime card-text keys return the same compact text as the widgets.

Only EBOOT.BIN, AIDDATAPACK.CPK member 0 and the EFFPS3.CPK version title
change from sealed 0.5.56. Story, fonts, glyph advances, voice data, cue selection,
RPW data and decoded/encrypted stage files are carried byte-for-byte.
The constructed preview uses the actual font page, retaining native thin borders
only on the selected native UI alphabet. It is not a gameplay screenshot.

Validation includes all 4,803 fresh-source widget comparisons, the changed
numeric element, 40 native text lookup executions, 12 native counter cases,
eight inherited Gold formatter cases, archive isolation and the focused
regression suite. Complete-image and Retro Trans results are recorded in
`work/ui/local_release_0.5.57.json` once delivery validation finishes.

Use the official Retro Trans Tools whole-image route for the original Japanese
ISO, public 0.5.44 or public 0.5.51. The unpublished 0.5.55/0.5.56 builds are
not required inputs. The source hash must match the selected route.

For a future RPCS3 retest, close the game and back up the title's installed
game data before asking the game to reinstall it. Check the exact target hashes
in `work/ui/review57_cache_files.json`: DATA0020.DAT is AIDDATAPACK.CPK,
DATA0030.DAT is EFFPS3.CPK. The other listed targets carry earlier public fixes.
DATA0150.DAT is the **decoded CPK**, not the encrypted disc SDAT. Preserve saves,
trophies and DLC. This preparation does not alter the local RPCS3 installation.

Retest Sub Order's counters; both pilots' compact stat cards; both mech cards;
the complete upgrade command; movement caps and single/double footer variants.
The screenshot's single-letter E in the mini EN bar is native shorthand.

Both ISO directory trees pass all 82 file checks. The complete image is
5,289,738,240 bytes, SHA-256
`9b66525ed2c7190bc980540e19cd2f8f35fcd7b493ed81601d07e91f30e768c2`.
The focused suite ran 52 checks: 51 passed and one optional check skipped.

Official Retro Trans 0.5.4 passed all three full-image round trips and confirmed
every source/target input remained unchanged. The sealed artifact folder is
`work/output/releases/0.5.57/artifacts`. Patch sizes are 204,215,197 bytes from
the Japanese original, 21,414,084 bytes from 0.5.44 and 21,054,130 bytes from
0.5.51. It includes BUILD-MANIFEST.json, VALIDATION.json and SHA256SUMS.txt.
The code source commit is `f0a09d69ce7a9e10947ea6d6de18e42b9fa63953`.
Publication still requires the user's explicit consent for 0.5.57.
