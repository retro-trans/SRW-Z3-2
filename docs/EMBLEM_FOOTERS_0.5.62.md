# 0.5.62 — Combat Record emblem requirements and effects

The reported Silver and Gold Emblem footers display Japanese because the
native menu joins the requirement and effect with a newline before drawing
them. Existing translations cover the separate fields. The obtained-emblem
combination consequently falls through the exact translation lookup.

0.5.62 supplies the complete native combinations for **all five emblems**,
covering obtained and unobtained states and both drawer input encodings.

| Emblem | Requirement | Effect |
| --- | --- | --- |
| Iron | Raise 15 Ace Pilots | Battle EXP x2; stacks with Gain |
| Bronze | A pilot passes 120 kills | Main pilot recovers 15 SP every turn |
| Silver | A pilot passes 2,000 total PP | PP from kills x2; does not stack with other Power Parts |
| Gold | Total funds pass 18,000,000 | Funds from kills x2; stacks with Luck |
| Platinum | Earn at least 55 SR Points | Own team's actions per turn +1 |

The existing project translations supply the wording and command names.
For this footer, “kills” replaces “shooting down enemies” in the two longer
effects so their complete meanings fit the original single effect row.
Silver's negative stacking condition and Gold's positive Luck stacking
condition are preserved. Other descriptions retain their existing wording.
The original font, 28px glyph size, line spacing, Need/Effect captions and
two-line panel geometry are retained. The longest effect measures 798px
against an 860px conservative body budget.

The native constructor at `0x31e200` and both original five-entry tables are
unchanged. Native execution covers all five selectors in both ownership
states. The resulting display strings resolve through the actual lookup
stub for both input encodings: **20 cases**. Selectors 5 and 65535 still
return blank. The previous 0.5.61 drawer reproduces the untranslated
obtained-emblem combinations. Ownership and libc helpers are fixture
boundaries; this is not a live RPCS3 capture.

All **25 focused tests**, 47 inherited UI lookups and 750 native stage-heading
cases pass. The entire 0.5.61 UI archive is carried byte-for-byte, preserving
its 4,803-widget fresh-source verification and all four earlier panel fixes.
Stage data, voice data, thresholds, ownership rules and font archives are
unchanged. The actual-font five-emblem projection and source screenshots
are recorded in `work/ui/review62_verified_0.5.62.json`.

0.5.62 is a cumulative PS3/RPCS3 candidate. It carries the prepared 0.5.61
fixes and is being prepared for registered Retro Trans Automatic delivery.
Vita remains at 0.1.4 with its existing separate build identity. Public
release creation and publication require explicit approval for 0.5.62.
