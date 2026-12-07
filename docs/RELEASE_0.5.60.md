# PS3 0.5.60 / Vita 0.1.4 — English translation

English translation update for **Super Robot Taisen Z3: Tengoku-hen**, Japanese
**BLJS10299**, targeting **RPCS3**. This cumulative release includes the fixes
prepared after public PS3 0.5.51. No intermediate build is required.

## Download and apply

Use [Retro Trans Tools](https://github.com/retro-trans/retro-trans-tools)
**Refresh catalog**, then **Automatic**. Select your exact Japanese original or public English 0.5.51
ISO, scan it, choose **0.5.60** (or **Latest available**) and write a new output
ISO. Keep verification enabled and preserve your input. The shared online
catalog supplies the matching patch. **Apply xdelta** remains available for
the direct downloads below.

| Your exact source ISO | Download | Size |
| --- | --- | --- |
| Original Japanese BLJS10299 | `SRW-Z3-2-PS3-English-0.5.60-from-original.xdelta` | 205.1 MB |
| Public English 0.5.51 | `SRW-Z3-2-PS3-English-0.5.60-from-0.5.51.xdelta` | 22.2 MB |

Both patches produce the same **5,290,917,888-byte** ISO:

`6d528c1d795add32d1413a59b79578a5d0d2edb8e4531729310e46f1ddf83afa`

See [installation and exact input hashes](https://github.com/retro-trans/SRW-Z3-2/blob/codex/vita-release-0.1.4/docs/PS3_INSTALL_0.5.60.md).
`BUILD-MANIFEST.json`, `VALIDATION.json` and `SHA256SUMS.txt` accompany the
patches. Use the named xdelta download; GitHub's source-code ZIP is project
source, not an installable game patch.

The **0.5.44 → 0.5.60** upgrade was removed at the user's request. Start
from the original ISO or public 0.5.51 for this update. Historical releases
remain available.

## Vita / Vita3K 0.1.4 included

This release also includes the existing **Vita 0.1.4** files, with their
original verified bytes. The new PS3 fixes above do not constitute a new
Vita build.

| Target | Included download |
| --- | --- |
| Vita3K translated PKG | `SRW-Z3-Tengoku-Vita-PKG-0.1.4.zip` |
| Physical Vita rePatch | `SRW-Z3-Tengoku-Vita-rePatch-0.1.4.zip` |

For **Automatic**, select the original Japanese **PCSG00494** PKG and supply
its matching local `work.bin` / `.rif`. The Tools identify Vita **0.1.4**
through its existing registered [0.1.4 release](https://github.com/retro-trans/SRW-Z3-2/releases/tag/v0.1.4).
For physical Vita, choose the hardware rePatch output in the Vita workflow.
For a local ZIP override, select the corresponding included ZIP in the Vita
tab; its embedded profile is unchanged. Licenses and game packages are not
included.

External Vita profiles, validation and instructions have **0.1.4** in their
filenames to distinguish them from the PS3 0.5.60 manifest. `SHA256SUMS.txt`
covers every delivery file. See [Vita installation](https://github.com/retro-trans/SRW-Z3-2/blob/codex/vita-release-0.1.4/docs/VITA_INSTALL.md).

## Changes since public PS3 0.5.51

- Translate **all 220 Scenario Chart entries** across Jigoku-hen and Tengoku-hen,
  including route choices. Preserve the original stage/branch bindings and
  fit the complete English within the summary panel.
- Translate assembled operation headings from **all 375 native stage records**,
  including final episodes, prologues, epilogues, branches, DLC and special
  stages. The reported final heading reads **Final Episode: World Without End**.
- Prevent long battle captions from overflowing into name-encoding and speaker
  state. This covers the reported **“traito” / “beas…” cutoffs**, Monica's broken
  name display and the stale-portrait cases. Keep complete text and voice cues.
- Wrap Doctrine's flames/Baal caption and correct Riddhe's challenge to the
  approaching Banagher: **“So you're coming at me, Banagher!”**
- Correct Roger's attack shout to **“Hyaah!”** and preserve the actual speaker,
  timing and audio cue.
- Carry the reported Z-Crystal, upgrade, part-name, NT-D, microwave countdown,
  Sub Order, Team Setup, mini-card and reward-label layout corrections.
- Translate consumable descriptions, including Insaraum's Treasure, and repair
  clickable-term wrapping and Rand's missing letter.
- Use **Absolute Defense System**, **Psycho-Frame** and unqualified **Rei Ayanami**.
  Preserve explicitly qualified Rei names and the separate **Psyco Waves** term.
- Keep the established font shapes and advances; the Scenario Chart summary
  call has its own fitted size and line spacing.

## Retesting and compatibility

Close RPCS3 and back up installed game data and saves before updating. An older
`dev_hdd0/game/BLJS10299_DATA` installation can hide disc changes. Move that
game's installation-data folder to a backup outside `dev_hdd0/game` and let
the new ISO reinstall its assets. Preserve savedata, trophies, DLC licenses
and other games. Fresh-boot the ISO, use an in-game save and confirm **0.5.60**
on the title screen.

This package targets **RPCS3**. The separate physical-PS3/CFW test builds are not
included. Separate DLC packages are not bundled. **Vita / Vita3K remains at
0.1.4**; its included archives and original release files are unchanged.

## Validation

- 50 focused regression tests passed.
- 750 native heading cases, 128 old/fixed caption cases and 47 inherited
  runtime lookup cases passed, with independent packaged-text readback.
- The stage passed a full SDAT decrypt round trip.
- All 82 ISO files passed verification through both directory trees.
- Official Retro Trans 0.5.4 applied both retained patches and reproduced the exact
  target hash, preserving the source images.

These file/native-code checks include modeled game/audio boundaries. Live
0.5.60 portrait rendering and a full gameplay playthrough remain pending.
Please report the version, stage, actions, screenshot and spoken speaker in
the [issue tracker](https://github.com/retro-trans/SRW-Z3-2/issues).

Build-source commit: `d29b1260e6196ce64f3300c5145499abfe585230`.

Patches and metadata only; supply your own original game image.
