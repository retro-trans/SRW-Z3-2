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
