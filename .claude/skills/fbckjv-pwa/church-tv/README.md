# The church TV (Google TV welcome screen)

A screen for the church's Google TV that runs by itself. Chris approved the preview's look on Dec 30, 2026 ("That's great").

## Where it stands
- **Done:** the preview, one HTML file with sample events. Rebuild it with `build.sh <work folder>`. Edit `template.html`, never the built file.
- **Next:** connect the Prayer app's calendar, then the shared Drive folder, then the Google TV app.
- **Paused Dec 30, 2026** at Chris's word, with the preview done. Pick up at Next.
- **Nothing is live.** The Prayer app and its Firebase rules have not been changed.

## What it shows
Welcome with the logo and what's next, the Verse of the Day (same pick as the Bible app), Coming up (next five, today's highlighted), verse cards over full-screen pictures, photos and short silent videos, and a church message. A separate countdown screen for before a service. Left, Right and OK on the TV remote move and pause.

## Look
- 1920x1080 stage scaled to fit. Night blue `#0E2238`, logo blue `#53A9F1`, cream `#F7F1E3`, gold `#F0C36B`.
- IM Fell English for titles, Crimson Pro for Scripture, Inter for small text. Verse references use Crimson Pro with lining numerals: Fell's old-style 1 reads as an I from across a room.
- Words sit in the picture's empty side, over a soft shade. Text shrinks to fit; Scripture is never cut or shortened.
- Tall phone photos show whole, over a blurred copy.
- `logo.png` is the church logo cut out clean. The Prayer app's "FBC Logo transparent.png" has a checkerboard baked in.

## Where the data comes from
- **Events and messages: the Prayer app** (`FBCKJV/Prayer`, Firestore), not a second calendar. Collections `events` (title, date `YYYY-MM-DD`, time, location, notes, repeat weekly/biweekly/monthly/monthly_nth, until) and `announcements`. All access goes through `js/store.js`. The preview only handles weekly repeats, so reuse the Prayer app's repeat code.
- **Birthdays and anniversaries** (Chris wants these): `lists/celebrations`, `entries: [{id, name, kind, md: 'MM-DD'}]`, kept by the leaders. Members can also enter their own on their `users` record, but those records hold email addresses, so the TV must not read them. The Prayer app joins the two lists on screen (`allCelebrations()` in `js/app.js`) but does not copy profile dates into `lists/celebrations`. Its Cloudflare Worker, when its morning job is set up, posts the day's birthdays from both lists as an announcement (`announcements/celebrate-YYYY-MM-DD`), so those reach the TV on the day. To show profile birthdays ahead of time as well, have the Worker copy name, kind and month-day to a document the TV may read. The preview has no birthday slide yet.
- **Verses:** `bible/*.json` and `VOD` in the Bible app.
- **Photos and videos:** a shared Google Drive folder that only a few trusted people can add to. The TV keeps its own copies so it plays without internet.

## Privacy
- **Chris's rule (Dec 30, 2026): pull only from the announcements and the calendar page, never from member profiles.** The finished screen is for the church's own TV only. Don't publish it or its data on a public page.
- **Never show prayer requests or the Weekly Prayer List.** Chris agreed on Dec 30, 2026: "just events and birthdays and stuff". They were shared with an invite-only group, and the TV is public.
- Leave out event notes. **Every announcement may show** (Chris, Dec 30, 2026: posting it in the app already means it's approved). No marking switch is needed.
- The TV gets its own **display-only login**. `firestore.rules` must let it read `events`, `lists/celebrations` and announcements and nothing else. (Proposed; Chris has not started this yet.) Never sign it in as a member, since members can read every prayer request.
- Chris publishes the rules and creates the login by hand in the Firebase console. Give the complete rules file.
- Get permission before showing photos of children.

## Still to ask Chris
- The Google TV's model, and where it will hang (decides whether the app can open by itself when the TV turns on).
- The real service times. The preview's times are made up.
