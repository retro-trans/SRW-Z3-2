# Names and scene heading — 0.5.58

The five reported issues are addressed in this RPCS3 candidate. It carries the
unpublished 0.5.55–0.5.57 fixes. No GitHub release, emulator installation or
live gameplay confirmation is included in preparation.

Clouseau's line at 189:t_000:2 is accurate. Review of 80/80 surrounding source
rows confirms that he describes the approaching Shikuu's exposed killing
intent and bottomless darkness, with consciousness seemingly drawn away.
The generic “your” and trailing descriptive fragments match that context.
The English remains unchanged.

The Merida Island heading at 206:t_1:3 now uses one blank row followed by:

```text
～Merida Island
Mithril Western Pacific Fleet HQ / Office～
```

Review of 80/80 source rows confirms every location/faction/fleet/office detail;
HQ abbreviates Headquarters. Both lines fit the 700-unit portrait-safe profile
(246 and 662 units). The shipped native centering helper is executed at 28px
and 32px, yielding left edges 350.375 and 309, clear of the portrait's x=270 edge.

The ability names are Absolute Defense System and Psycho-Frame. The longer
ability caption occupies 314.0625px at the existing 25px quad in its 320px
column. Psycho-Frame is synchronized in the glossary, UI, 17 story records,
Library prose and three battle captions. The distinct Psyco Waves term stays.

Unqualified アヤナミレイ is Rei Ayanami. Compile the previously authored correction
into 36 story records, the pilot display, Library short-name field, executable
speaker lookup and all four numbered states of the affected mission condition.
The explicitly qualified full name and given-name fields retain their qualifier.
Shared name-pool strings are preserved; only the unqualified pilot pointer is
repointed to an appended payload. Actor identities and cue selection stay intact.

All 4,803 fresh-source widgets match; 47 native lookups, 54 compiled story
records, 19 Library records and three battle-caption strings pass packaged
readback. Independent verification checks all 368 voice banks and preserves
cue/rule arrays. The stage passes a full SDAT decrypt round trip. All 57 focused
tests pass. The native-font constructed preview is evidence of measured layout,
not a gameplay screenshot. Font pages and advances are unchanged.

Use the official Retro Trans whole-image route matching the exact original
Japanese ISO, public 0.5.44 or public 0.5.51. Earlier unpublished candidates are
not required inputs. Complete ISO and patch checks are recorded in
`work/ui/local_release_0.5.58.json` when delivery validation finishes.

For a future RPCS3 retest, close the game and back up installed game data before
requesting a reinstall. Check `work/ui/review58_cache_files.json` against cached
files: Library KW/PT/RT are DATA0011/0012/0013.DAT, pilot data DATA0014.DAT,
UI DATA0020.DAT, title DATA0030.DAT, battle captions DATA0046.DAT and stage
DATA0150.DAT. The stage cache is the **decoded CPK**, not the encrypted disc
SDAT. Preserve saves, trophies and DLC. No installed data is changed here.

Retest the Merida Island scene heading, Shinkiro/Nu Gundam ability labels,
Rei's unqualified speaker/pilot names and the mission condition. The explicitly
qualified full name remains a separate valid field.

The complete 5,289,738,240-byte ISO passes all 82 files through both directory
trees. SHA-256:
`2b0ad1cfdf01a6bf25c56a2757cab0a4d693e745a513b2ea756a1c8fc587e165`.
The patch source commit is `efe35a20e899b75489f3e6bd102f5ddec9c91a15`.

Official Retro Trans 0.5.4 passes all three complete-image round trips and
confirms that all inputs remain unchanged. The sealed artifact folder is
`work/output/releases/0.5.58/artifacts`. Patch sizes are 204,214,973 bytes from
the original Japanese ISO, 21,415,266 bytes from 0.5.44 and 21,056,443 bytes
from 0.5.51. BUILD-MANIFEST.json, VALIDATION.json and SHA256SUMS.txt accompany
the patches. Publication requires fresh explicit consent for 0.5.58.
