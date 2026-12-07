# PS3 0.5.60 — RPCS3 installation

Download from [0.5.60](https://github.com/retro-trans/SRW-Z3-2/releases/tag/v0.5.60).
This delivery targets RPCS3 and Japanese BLJS10299. The physical-console CFW
test builds are separate. Unchanged Vita / Vita3K **0.1.4** files are also
included; use the [Vita instructions](VITA_INSTALL.md) for that platform.

## Automatic mode

In [Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools), click
**Refresh catalog**, then open **Automatic**. Select the original Japanese BLJS10299 ISO or public English
0.5.51 ISO and scan it. Choose **0.5.60** or **Latest available**, then write
a new output ISO. The online catalog supplies the matching verified patch.
The direct **0.5.44 → 0.5.60** route was removed at the user's request; use
the original or 0.5.51 for this update. Preserve your input and saved games.

## Manual download fallback

| Exact source ISO | Patch | Size |
| --- | --- | --- |
| Original Japanese BLJS10299 | `SRW-Z3-2-PS3-English-0.5.60-from-original.xdelta` | 205,107,893 bytes |
| Public English 0.5.51 | `SRW-Z3-2-PS3-English-0.5.60-from-0.5.51.xdelta` | 22,232,942 bytes |

Download one patch. In [Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools),
open **Apply xdelta**, select the matching source ISO and patch, and write a
new output ISO. Keep checksum verification enabled and preserve the source.
Intermediate unpublished builds are not needed. Repacked ISOs and folder dumps
do not match these complete-image patches. GitHub's automatic source-code ZIP
contains project sources, not an installable game patch.

## Exact image identities

| Image | Bytes | SHA-256 |
| --- | --- | --- |
| Japanese original | 4,888,199,168 | `803df496be059d43a6045bd06e31a7def0d96f721ef8147e0d6efff81d125b99` |
| Public 0.5.51 | 5,289,738,240 | `ece8ec2f3ba945329d13bbf8170703f55b9896622990a04a99437698765fb0f9` |
| Output 0.5.60 | 5,290,917,888 | `6d528c1d795add32d1413a59b79578a5d0d2edb8e4531729310e46f1ddf83afa` |

`BUILD-MANIFEST.json` records both patch identities and the build-source
commit. `VALIDATION.json` records successful complete-image round trips.
`SHA256SUMS.txt` verifies the downloads. Both routes produce the same ISO.

## Launch in RPCS3

1. Close RPCS3 and back up installed game data and saves.
2. If `dev_hdd0/game/BLJS10299_DATA` exists, move that game's installation-data
   folder to a backup outside `dev_hdd0/game` so the game can reinstall the
   updated assets. Preserve savedata, trophies, DLC licenses and other games.
   The stage cache is a decoded CPK; the disc SDAT is not a direct replacement.
3. Fresh-boot the generated ISO and load an in-game save. An emulator state
   can retain old code, text or corrupted speaker state.
4. Confirm **0.5.60** on the title screen. Report the version, stage, actions,
   screenshot and whether the spoken voice matches the displayed speaker.

The base-game patch does not include separate DLC packages. Earlier translated
PS3 DLC remains a separate installation. The native cache map and focused
retest list are in [the screenshot-fix notes](SCREENSHOT_FIXES_0.5.60.md).

## Changes and verification

This is a cumulative update from public PS3 0.5.51, including all prepared
0.5.55–0.5.60 translation and interface fixes. It translates all 220 Scenario
Chart entries and every assembled operation heading from 375 stage records.
Oversized battle captions use safe relocated text, preserving full endings,
name encoding and speaker-selection state. It also carries the reported menu,
counter, name and consumable-description corrections.

The sealed build passes 50 focused regression tests, 750 native heading cases,
128 old/fixed caption cases, 47 inherited lookup checks, packaged text readback,
the stage SDAT decrypt round trip and all 82 ISO files through both trees.
Official Retro Trans 0.5.4 verifies all three patch round trips and unchanged
inputs. Native tests model some game/audio boundaries. Live 0.5.60 gameplay,
portrait appearance and a full playthrough still need confirmation.

Patches and metadata only; supply your own game image.
