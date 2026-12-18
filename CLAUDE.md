# Faith Baptist Church — KJV Bible App

## The vision

**Everything leads back to the Word.**

This app exists so people read the King James Bible, understand it, keep it and share it. Every tool in it (search, doctrines, the dictionary, maps, the timeline, plans, lists, notes, studies, slides, verse cards, Sword Drill) is there to serve the reading of Scripture, never to compete with it.

**Every kind of use is worth the same care.** The app must feel complete and rewarding to:

- someone who only opens it to read a chapter and the Verse of the Day;
- someone working through a reading plan, keeping a streak;
- someone memorizing verses in Sword Drill and earning badges;
- a teacher or pastor building lessons and sermons, saving verse lists, presenting slides, making verse cards to share.

None of these is the "real" use with the others as extras. A reader who never touches a tool should never feel they are missing something; someone who uses every tool should find each one makes the others richer.

**The features form one circle.** A verse read in the morning can be highlighted, saved to a list, drilled in Sword Drill, dropped into a study, presented on a Sunday, shared as a card, and every one of those places has a reference you can tap to land back in the chapter. Search leads to doctrines, doctrines to verses, verses to maps and the timeline, maps to journeys, journeys back to verses. Nothing is a dead end.

## The test for every change

Before building a feature, or when changing one, answer these:

1. **Where do you reach it from?** It should be found where people already are: the verse card, the long-press bar, Home, the end of a chapter, the notebook. Not only from a menu.
2. **Where does it lead?** It should hand its result to the other features: save to My Verses, add to a study, ⚔ drill it, 📸 make a card, 🎦 present it.
3. **How does it get you back to Scripture, and back again?** Every verse it shows carries a tappable reference that opens the chapter, and the phone's Back always returns you to exactly where you began, as you left it (the same card, the same journey stop, the same Sword Drill verse, the same page and scroll). No exit may close what you were in and lose it: a card, sheet, map or tool that leads elsewhere steps aside with `stepAside(id, fn, comeBack)` (or `leaveVPopThen`, `wmStepAside`, `leaveMapThen`, `nbStepAside`), never `leavePopoverThen` or a `history.back()` before navigating. Add a Back step for each new exit to the "Back always returns" check in `tools/check-app.js`.
4. **Is it still good for someone who only reads?** It must not crowd or complicate plain reading. Extra power belongs in a fold, a ›, or a long-press, never in the way.
5. **Would someone who doesn't use much tech manage it?** Plain words, large targets, one clear action, nothing destructive without the app's own confirm sheet (`appConfirm`, never `confirm()`), and a first-use hint (`HINTS`) if it isn't obvious.

## How the app is put together

- **One file.** The app is `index.html` (HTML, CSS and JS together); `sw.js` is the service worker. Book text is in `bible/`, reference data in the JSON files at the root, and build scripts in `tools/`.
- **Look and feel.** Use the theme tokens in `:root` (dark), `.light` and `.sepia`, and never one-theme colours. The fonts are IM Fell English (titles), Crimson Pro (Scripture and reading text) and Inter (interface). Home cards share the `.hw` style: an arrow that turns folds a card open; › goes to a page.
- **Keep the user's muscle memory.** Don't reorder buttons people press every day (the verse card, the long-press bar, the bottom tabs) without a reason the user has agreed to.
- **Data.** Data is stored in `localStorage` under `kjv_*` keys and backed up with the restore code (`SYNC_KEYS`). Anything people create (bookmark lists, highlights, notes, studies, plans) belongs in `MERGE_STORES`, so it merges item by item across devices instead of the last device overwriting the others. Never change a stored format in a way an older copy of the app can't read; add a new key and migrate instead.
- **Back button.** Every sheet or pop-over must close on the phone's Back button (`openPopover` / `closePopover`, `POPOVER_IDS`). Leaving one for a verse or another page must keep it: `stepAside` hides it and marks its history step, and when Back lands on that step `stepComeBack` restores the page beneath and the layer itself.
- **Releases.** A feature release raises the major version (`v50` → `v51`) in `sw.js` `CACHE_NAME` and `WHATS_NEW_VERSION`, adds a What's New item (`data-wn`), and adds a CHANGELOG section. A fix or a minor feature is a stealth update: it raises the minor version (`v50.01`) in `sw.js` `CACHE_NAME` only, with a line in the CHANGELOG (under Bug Fixes, or the minor feature's own line), and **no What's New popup** — leave `WHATS_NEW_VERSION` and the `data-wn` items alone. Only a major feature release shows What's New, and keep it short, since people feel overwhelmed by long lists. Stealth updates still keep Tips & Help current, so people can find what changed without a popup. Keep Tips & Help, each tool's `TOOL_TIPS` and the first-use `HINTS` up to date with what changed.
- **Check before pushing.** Run `node tools/check-app.js`: it checks that every inline script parses and the versions agree, then walks the everyday journeys in a phone-sized browser (reading and the streak, the verse card, every study tool and Back, Strong's, first-use hints, the cloud backup against a Firestore stand-in, the backup file). Add a check there for each new feature. `--shots` saves light and dark screenshots to look over; still try the change by hand in both themes.

## Words

Write the way the church speaks: warm, plain and reverent. Use KJV phrasing where it fits naturally ("keep them hidden in thine heart"). Name things by what people recognize (My Verses, Notes, Reading Journal), not by how they are built.

---

# Working in this repo

## Finding your way in index.html
`index.html` is ~18,600 lines and ~1.3 MB. **Never read it whole.** Find a feature by its banner comment and read only that range:

```
grep -n '════' index.html        # major sections (JS)
grep -n '/\* ──' index.html       # sub-sections (CSS and JS)
```

Line numbers drift with every release, so search by banner name, not by number. Rough order of the file:

| Part | Look for |
|---|---|
| CSS | `/* ─── VERSE BLOCKS ─── */` … `/* ── Home, Scripture first` |
| HTML | sheets and overlays, incl. the `appSheet / appConfirm` sheet |
| Core JS | `DATA`, `INIT`, `ROMAN'S ROAD DATA`, `BOOKS`, `VOD`, `HOME WIDGETS`, `SELECT BOOK`, `RENDER READER`, `MULTI-SELECT`, `SINGLE VERSE POPUP` |
| Navigation and Back | `NAV`, `Back-button dismissal`, `Step aside, come back`, `Android / browser back button handler` |
| Fetching text | `FETCH` (`bookFile()`, `BOOK_FIXES`) |
| Search and study tools | `SEARCH`, `NAVE'S TOPICAL BIBLE`, `DID YOU MEAN`, `PEOPLE`, `PLACES`, `TREASURY OF SCRIPTURE KNOWLEDGE`, `BIBLE TIMELINE`, `HYMNS`, `STUDY NOTEBOOK`, `SEARCH HUB`, `WHERE IS THIS?`, `THE TITLES OF THE PSALMS`, `PRESENT MODE`, `VERSE GLOW`, `JOURNEYS`, `CONCORDANCE`, `DICTIONARY`, `STRONG'S HEBREW & GREEK`, `ENGLISH CONCORDANCE`, `HEAR IT`, `BIBLE NAMES` |
| What people keep | `SAVED`, `MY VERSES`, reading plans, `DAYS IN THE WORD` (calendar and badges) |
| Help | `TIPS & ADD TO HOME SCREEN`, `TIPS FOR EACH TOOL` (`TOOL_TIPS`), `HELPFUL HINTS & THE WELCOME TOUR` (`HINTS`) |
| Offline, audio, alerts | `OFFLINE CACHE`, `SWORD DRILL CERTIFICATE`, `SCOURBY AUDIO PLAYER`, `CHAPTER PLAYER`, `NOTIFICATION BANNER` |
| Accounts and settings | `ONBOARDING`, `FIREBASE SYNC` (`MERGE_STORES`, `SYNC_KEYS`, `WHATS_NEW_VERSION`), `SETTINGS` |

Key constants: `POPOVER_IDS`, `HINTS`, `TOOL_TIPS`, `WHATS_NEW_VERSION`, `MERGE_STORES`, `SYNC_KEYS`, `VOD`, `BOOK_FIXES`, `SCOURBY_TS`, `SCOURBY_R2`, `FB_CONFIG`.

## Editing
- In Claude Code, edit `index.html` in place with small targeted edits. Don't rewrite or re-emit the whole file.
- Keep all inline scripts parseable. `tools/check-app.js` checks every one.
- External scripts are only Firebase (compat 10.12.0, Firestore) and OneSignal v16. Add no other libraries or frameworks.

## The repository
| Path | What it is |
|---|---|
| `index.html` | The whole app |
| `sw.js` | Service worker: **network-first**; refreshes the cached shell on page loads and precaches the maps, backgrounds, `concordance.json` and `bible-names.json`. Leaves `kjv/` pages out of the cache |
| `manifest.json`, icons | PWA install |
| `OneSignalSDKWorker.js`, `OneSignalSDKUpdaterWorker.js` | Must stay at the root for push to work |
| `bible/<Book>.json` | The KJV text, 66 files. Names drop spaces (`2Timothy.json`, see `bookFile()`). Psalms also carries `title` and Psalm 119's `heads` |
| `kjv/` | ~1,250 generated plain chapter pages for search engines. Built, never hand-edited |
| `sitemap.xml` | Generated with the chapter pages |
| Root `*.json` | Reference data: concordance, naves, people, places, bible-lands, bible-names, journeys, timeline, hymns, hymn-index, verse-index, pronounce |
| `dictionary/`, `strongs/`, `treasury/` | Split reference data loaded on demand (Webster 1828 + KJV notes, Strong's, Treasury) |
| `maps/`, `backgrounds/` | Atlas plates and verse-card scenes |
| `tools/` | Build scripts and their sources (below) |
| `CHANGELOG.md` | Release history, newest first. Every release gets an entry |

## Generated files: rebuild, don't hand-edit
Each of these is written by a script in `tools/`. Change the source or the script, then rebuild:

- `build-chapters.js` → `kjv/` and `sitemap.xml`
- `build-concordance.js`, `build-naves.js`, `build-people.js`, `build-places.js`, `build-bible-lands.js`, `build-bible-names.js`, `build-timeline.js`, `build-treasury.js`, `build-strongs.js`, `build-webster.js`, `build-verse-index.js`, `build-pronounce.js` → the matching data files
- `build-hymns.js` → `hymns.json` and `hymn-index.json` (source: `tools/hymns/list.js`, `texts.json`)
- `build-hymn-recordings.js` → `tools/hymns/recordings.json`. It reads a **Hymns checkout beside this one** (`../Hymns/index.html`)
- `build-psalm-titles.js` → writes titles into `bible/Psalms.json` without touching any verse (it checks)
- `tools/journeys/*.py` → `journeys.json`
- `tools/scourby/*.py` → the `SCOURBY_TS` table pasted into `index.html` (see `tools/scourby/README.md`)

Sources in `tools/` (BibleData, OpenBible, Hitchcock, Nave's, Webster 1828) keep their licenses. `tools/geo/*.geojson` and `tools/check-shots/` are git-ignored.

## Automations (`.github/workflows/`)
- `daily-verse.yml` sends the Verse of the Day push at 10:00 UTC through OneSignal. **It contains its own copy of the `VOD` list** as BOOKS/CHAPTERS/VERSES arrays and reads verse text from `bible/<Book>.json` on GitHub. **Any change to `VOD` in index.html must be made in this workflow too**, in the same order, or the push and the app disagree.
- `plan-nudge.yml` sends reading-plan reminders to devices tagged `plan_nudge` and `next_reading`. If you change those tags in the app, change the workflow.
- The OneSignal API key lives only in GitHub Secrets (`ONESIGNAL_API_KEY`). The app ID and Firebase web config are public by design.

## Things that break quietly
- **Book text changes**: if a fix changes text in `bible/<Book>.json`, phones that saved that book keep the old copy until `BOOK_FIXES` says otherwise. Raise `BOOK_FIXES.v` and set that book's number, then rebuild `kjv/` so the chapter pages match.
- **Never change a verse's text, number or position** to fit a feature. Highlights, notes, My Verses, Sword Drill, links and shared `#Book+ch:v` URLs all point at verses.
- **Hymn numbers are permanent**: notes and shared links open a hymn by number. Add new hymns at the end.
- **Shared links** (`#John+3:16`, `#John+3:3-5,8`, `#Ephesians+2`) and the Hymns app's `?psalm=` and `?song=` links are public. Keep them working.
- **Cloud backup**: each restore-code record is one Firestore document (`users/<code>`) with a **1 MB limit**. New stored data must be merged item by item (`MERGE_STORES`) and must not push the record over the limit. `check-app.js` tests against a Firestore stand-in, never the live project.
- **Scourby audio**: book-length MP3s on R2 (`SCOURBY_R2`). `SCOURBY_TS` gives each chapter's start and end. 1 Kings runs into 2 Kings and 1 Thessalonians into 2 Thessalonians, so their last chapters stop early on purpose. Don't "fix" those.
- **Listening counts as reading** only for time really heard (at least half the chapter). Don't let skips or seeks count.
- **Versions must agree**: `CACHE_NAME` in `sw.js` and `WHATS_NEW_VERSION` in index.html (major releases) are checked by `check-app.js`, and Settings shows the number from the cache name.

## Before every push
1. `node tools/check-app.js` (needs Playwright + Chromium). All ✓.
2. `--shots` for anything visual; look at light, dark and sepia.
3. Version bumped per the release rules above, and a CHANGELOG entry.
4. Tips & Help, `TOOL_TIPS` and `HINTS` updated if behavior changed.
5. If `VOD`, OneSignal tags, or a book's text changed: the workflow or `BOOK_FIXES` updated too.

## Chris's standing rules
1. **Never make me splice code.** In Claude Code, edit the files in place yourself. When I have to paste code somewhere by hand (the Apps Script editor, a chat answer), give me the complete updated file. No snippets, no "find X and replace with Y". Hand-splicing causes syntax errors.
2. **HTML lessons and decks are delivered as a single downloadable `.html` file**, not a hosted link.
3. **KJV only.** Scripture text is always the King James Version, verbatim. Never paraphrase it, modernize it, or substitute another translation, and never "correct" its spelling or archaic forms.
4. **No paid services or subscriptions** unless I ask for them. Prefer free tiers: GitHub Pages, Firebase free tier, Cloudflare R2, Google Apps Script.
5. **Ask before anything destructive or public**: force pushes, deleting files or branches, overwriting a Firebase database, or changing a live domain.
6. **Smallest change that fully solves it.** Don't refactor, rename, or restyle code I didn't ask about.
7. **Never commit secrets.** API keys, service-account JSON, and tokens go in local, untracked config.
8. **Ask before installing any skill or plugin.** When find-skills (or anything else) turns up a skill, show me its source, install count, and what its SKILL.md and any scripts do, then wait for my yes. Never install with `-y` on your own.
