This English update for **Super Robot Taisen Z3 Tengoku-hen** includes PS3/RPCS3 0.5.62, translations for 32 PS3 DLC packs and the unchanged Vita and Vita3K 0.1.4 patches.

## Apply

In [Retro Trans Tools 0.5.30](https://github.com/retro-trans/retro-trans-tools/releases/tag/v0.5.30), refresh the catalog. Open **Automatic**, select the Japanese PS3 ISO or exact English 0.5.60 ISO and choose **0.5.62**. Save to a new file. Version 0.5.51 can update through 0.5.60. There is no upgrade from 0.5.44.

**Install the base first.** Back up saves and game installation data. For RPCS3, move any old `dev_hdd0/game/BLJS10299_DATA` outside the game directory and let the game reinstall. Keep savedata, trophies, licenses and DLC. Boot fresh and check the title screen for 0.5.62.

**PS3 DLC** — In **Automatic → Folder**, select your installed `NPJB00692` folder or its `USRDIR/DLC` folder. On **PS3 DLC**, select the English 0.5.62 ISO or extracted game and choose a new output folder. Leave Local patch blank for discovery. Only supported packs you own are processed. Close the game, back up your originals and follow the generated INSTALL.txt to copy the translated EDATs.

**Vita** — If you already use 0.1.4, no update is needed. For Vita3K, choose your original Japanese PKG in Automatic and provide its matching local work.bin or RIF. For physical Vita use **Vita → Hardware rePatch**. Follow README-VITA-0.1.4.txt using the equivalent ZIP names below. Vita DLC is outside this release.

For manual installation, choose **Apply xdelta** for the base or select the intact ZIP in the corresponding **Local patch** field.

| Platform | Edition or DLC | Required input | Patch |
|---|---|---|---|
| PS3 | BLJS10299 full | Original Japanese ISO | `SRW-Z3-2-PS3-English-0.5.62-from-original.xdelta` |
| PS3 | BLJS10299 upgrade | Public 0.5.60 ISO | `SRW-Z3-2-PS3-English-0.5.62-from-0.5.60.xdelta` |
| PS3 | NPJB00692 DLC | Original installed EDATs and English 0.5.62 base | `SRW-Z3-2-v0.5.62-PS3-DLC-patches.zip` |
| Vita | PCSG00494 rePatch | Japanese 01.00 PKG and license | `SRW-Z3-Tengoku-Vita-rePatch-0.1.4.zip` |
| Vita3K | PCSG00494 PKG | Japanese 01.00 PKG and license | `SRW-Z3-Tengoku-Vita-PKG-0.1.4.zip` |

Check downloads against SHA256SUMS.txt and ISO identities against BUILD-MANIFEST.json. Example with xdelta3 and a clean Japanese ISO

```
xdelta3 -d -s original.iso SRW-Z3-2-PS3-English-0.5.62-from-original.xdelta Tengoku-English.iso
```

## What changed since v0.5.60

- Added English patches for 24 bonus scenarios and eight gifts, including 4,666 dialogue and narration entries, titles, conditions and team names.
- Translated the requirements and effects for all five Combat Record emblems, including the rules for stacking Silver and Gold effects.
- Fixed overlapping Replay Bonuses and Power Parts carry-over text, name-entry labels and separator, sound settings and Maximum Break music choices.

## Validation and testing status

Both PS3 patch routes reproduce the same 5,290,917,888-byte ISO. All 32 DLC patches passed round-trip checks. Tests covered partial collections, already translated packs and incorrect base rejection. Vita 0.1.4 passed native Vita3K installation and 141 file checks. A physical Vita tester confirmed the first-battle fix.

Live checks of the new PS3 menus, DLC gameplay and a full playthrough remain pending. The PS3 release targets RPCS3. The separate 0.5.54 hardware diagnostic is excluded.

## Translation and acknowledgements

Retro Trans uses AI-assisted drafts, glossary checks, editing and playtester feedback. Thanks to the players who supplied screenshots and hardware reports. This release contains patches and metadata only. Supply your own game and DLC.

Please share feedback in the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP) or [report an issue](https://github.com/retro-trans/SRW-Z3-2/issues) with your platform, build, stage and screenshot.
