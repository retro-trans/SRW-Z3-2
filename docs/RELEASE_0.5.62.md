# PS3 0.5.62 / Vita 0.1.4 — English translation

Prepared release notes; publication is pending explicit approval.

This cumulative **PS3/RPCS3 BLJS10299** update translates the complete
Combat Record emblem footer category: **Iron, Bronze, Silver, Gold and
Platinum**, including requirements and effects. It covers obtained and
unobtained states, preserves Silver's non-stacking rule and Gold's Luck
stacking rule, and fits the original two-line panel at the existing font size.

The update also includes the prepared 0.5.61 corrections:

- Replay Bonuses explanations, percentage labels and duplicate highlights.
- Power Parts carry-over headings, counters, category label and long names.
- Name/Nickname field overlaps and the missing separator glyph.
- Sound-settings bullet boxes and Maximum Break BGM choice overlaps.

All public 0.5.60 fixes are retained. Font shapes/advances, stage and voice
data, gameplay thresholds and ownership rules are preserved. Live confirmation
of these new UI paths remains pending. This continues the RPCS3 public line;
the 0.5.54 physical-console diagnostic remains a separate test build.

## Delivery

After publication, click **Refresh catalog** in
[Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools), open
**Automatic**, select the original Japanese ISO or exact public 0.5.60 ISO,
and choose **0.5.62** / **Latest available**. Write a new output image.
Public 0.5.51 can follow its existing route through 0.5.60. There is no direct
0.5.44 upgrade.

For manual **Apply xdelta**, use the matching file:

- `SRW-Z3-2-PS3-English-0.5.62-from-original.xdelta`
- `SRW-Z3-2-PS3-English-0.5.62-from-0.5.60.xdelta`

The 5,290,917,888-byte output ISO has SHA-256
`dd4ed255043b0d4be49047f1bd29394bf1fcf0c4a9a30f71f3696b45bc214208`.
The manifest, validation report and SHA256SUMS accompany the patches.

Back up RPCS3 game installation data and saves before updating. An older
`dev_hdd0/game/BLJS10299_DATA` installation can hide disc changes. Move that
game's installation-data folder to a backup outside `dev_hdd0/game` and let
the updated game reinstall its assets. Preserve savedata, trophies, licenses
and other games. Fresh-boot the new ISO and confirm **0.5.62** on the title
screen; an emulator state can retain older code and text.

## Vita 0.1.4 included

The unchanged `SRW-Z3-Tengoku-Vita-PKG-0.1.4.zip` and
`SRW-Z3-Tengoku-Vita-rePatch-0.1.4.zip` are included with versioned profiles,
instructions and validation. Vita remains at **0.1.4**; these new PS3 fixes
are not a new Vita build. Automatic retains the existing 0.1.4 entry.

Supply the original Japanese PCSG00494 PKG and its matching local work.bin /
RIF. Use the Vita tab for hardware rePatch or a local ZIP override. Game
images, licenses and separate DLC packages are not included.

## Checks

All 25 focused tests pass, including reproduction of the previous untranslated
emblem combinations. Native execution covers 20 emblem construction/draw
cases and two invalid selectors, plus 47 inherited UI lookups and 750 native
stage-heading cases. The inherited UI archive is byte-identical to the
verified 0.5.61 archive, preserving its 4,803-widget fresh-source comparison.
All 82 ISO files pass verification through both filesystem trees.

Both official Retro Trans patches reconstruct that exact ISO: the original
patch is 205,099,219 bytes and the public 0.5.60 update is 22,569 bytes.
Registered-package publication checks and local candidate catalog import
pass, including Automatic plans from original, 0.5.60 and 0.5.51 through
0.5.60. All eleven delivery files are sealed; the public catalog and release
remain unchanged pending approval.
