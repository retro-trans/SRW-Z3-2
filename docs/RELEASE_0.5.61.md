# PS3 0.5.61 / Vita 0.1.4 — English translation

Prepared release notes; publication is pending explicit approval.

This cumulative **PS3/RPCS3 BLJS10299** update fixes the four reported screens:

- Replay Bonuses: complete explanations fit the panel, percentages have
  separate labels, and colored text no longer duplicates whole phrases.
- Power Parts carry-over: title, counts, column headings, category label and
  long item names fit their fields.
- Name entry: Name/Nickname labels are separated from editable text; the
  missing separator glyph is removed.
- Sound settings: missing bullet boxes and Maximum Break BGM overlaps are
  corrected, preserving settings, help and row spacing.

All fixes from 0.5.60 are retained. Ordinary font shapes/advances, stage and
voice data, gameplay values and saved games are unchanged. Live confirmation
of these new layouts remains pending. The physical-PS3 0.5.54 diagnostic is
separate; this update continues the public RPCS3 line.

## Delivery

After publication, click **Refresh catalog** in
[Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools), then
use **Automatic** with the original Japanese ISO or exact public 0.5.60 ISO.
Choose **0.5.61** / **Latest available** and write a new output image.
Public 0.5.51 can follow its existing route through 0.5.60. There is no
direct 0.5.44 upgrade.

Manual **Apply xdelta** downloads:

| Exact input | Patch | Bytes |
| --- | --- | --- |
| Japanese original BLJS10299 | `SRW-Z3-2-PS3-English-0.5.61-from-original.xdelta` | 205,098,616 |
| Public English 0.5.60 | `SRW-Z3-2-PS3-English-0.5.61-from-0.5.60.xdelta` | 22,054 |

Both create the same 5,290,917,888-byte ISO, SHA-256:
`23c2e2d148b1a14fcb3455b83bfc58cffe009c1e9ce1f9e5d4fdbce6710373b7`.
The manifest, validation report and SHA256SUMS accompany the patches.

Back up RPCS3 game installation data and saves before updating. An older
`dev_hdd0/game/BLJS10299_DATA` installation can hide disc changes. Move that
game's installation-data folder to a backup outside `dev_hdd0/game` and let
the updated game reinstall its assets. Preserve savedata, trophies, licenses
and other games. Fresh-boot the new ISO rather than an emulator state, and
confirm 0.5.61 on the title screen.

## Vita 0.1.4 included

The unchanged `SRW-Z3-Tengoku-Vita-PKG-0.1.4.zip` and
`SRW-Z3-Tengoku-Vita-rePatch-0.1.4.zip` are included with their versioned
profiles, instructions and validation. Vita3K / physical Vita remains at
**0.1.4**; these new PS3 UI fixes are not a new Vita build.

Automatic continues to discover Vita through its existing 0.1.4 release.
Supply the original Japanese PCSG00494 PKG and matching local work.bin / RIF.
Use the Vita tab for hardware rePatch or a local ZIP override. Game images,
licenses and separate DLC packages are not included.

## Checks

21 focused tests, all 4,803 packed/fresh widget comparisons, 47 inherited UI
lookups and 750 stage-heading cases pass. All 82 ISO files pass both-tree
verification, and both official Retro Trans patch round trips reproduce the
exact target hash. The 11 delivery files pass release integrity and registered
package-ID checks; candidate Automatic plans are validated.
