# ✝ Faith Baptist Church — KJV Bible App
### Version 2.0 — May 2026
### Changelog since v1.0

---

## New Features

### 🔍 Large Print (v65)
- **For readers who need very large text**, often on a tablet: ⚙ Settings → Display → **Large print**. Text goes up to 48px (A+ steps by 2), where the normal range stops at 24. Large print and its size belong to **that device only**: they are not carried by the restore code, so a big size on a tablet never reaches the same person's phone (kjv_lp, kjv_lp_fs)
- **Two columns on a tablet held sideways** (a screen at least 900px wide in landscape): the chapter is set a screenful at a time in two balanced columns, as in a printed Bible: down the left column, then the right, then scroll to the next screenful. No verse is split between columns (one taller than the screen may run on). The reading width opens out to use the screen. In portrait, on a phone, or with a panel open beside the chapter, it stays one column
- **📖 Go to** on the right edge of a chapter (with Large print on): choose a book (Old and New Testament), a chapter and a verse, all with large buttons; *Read from the beginning* opens the chapter at verse 1. ‹ steps back a level, ✕ or Back closes it, and after choosing, one Back returns to the chapter you were reading
- At the top of the normal text size, A+ points to Large print. A first-use hint, Tips & Help and What's New mention it; tools/check-app.js checks the size, the columns (every verse in a column, none split, pages no taller than the screen), Go to and Back

### ✨ Verse Glow & Phone Wallpapers (v64)
- **✨ Verse Glow**: verses fade in one after another, large and full screen, for a lobby or captioning monitor before and after the service, a tablet in the kitchen or a phone on the nightstand. The screen is kept awake while it shows (Screen Wake Lock), and ⛶ fills the screen
- **Which verses** (📚): every Verse of the Day verse, or a theme gathered from the Sword Drill categories with more verses added (Salvation, Comfort & Trust, Strength & Courage, Praise & Thanksgiving, the Lord Jesus Christ, the Word & Prayer, His Coming & Our Hope); or one of your **My Verses** lists, your **Sword Drill** verses, the study you have open, or the chapter you were reading. Chosen verses play in a fresh order each time round; your own play in your order
- **The pace** (⏱ 15, 30, 45, 60 or 90 seconds): a long verse stays longer (about two words a second), and a verse too long to read across a room at 5.5% of the screen's short side runs over two screens, as Present's Classroom does. **Backgrounds** (🖼): Plain, High contrast (black, bold white and gold), or the verse card scenes, using the wide pictures on a wide screen. **A− / A+** change the size
- **Safe on a public screen**: the buttons fade after four seconds, and the first tap only brings them back. Then a tap on the right or left, a swipe, ‹ › or the arrow keys move on or back; ⏸ (or the space bar) keeps one verse up
- **Back to Scripture**: tap the reference (or 📖 Read) to open the verse in its chapter, and Back returns to Glow at the same verse; **📱 Wallpaper** opens the verse in the card maker as a phone wallpaper, and Back returns to Glow
- **Where to find it**: Home → Search & Study Tools and the Search page (✨ Verse Glow), **✨ Glow** on every My Verses list, and **✨ Glow** in Present's buttons (Back returns to the slide). Settings travel with the restore code (kjv_glow)
- **📱 Phone wallpaper** in the verse card maker (beside ▬ and ▮): a 1080 × 2340 picture that fills the screen of most phones, iPhone and Android alike. The top 40% is left clear for the lock screen's clock and date, the verse and its reference sit in the band beneath, clear of the fingerprint and shortcut buttons, and the app's address is small at the foot. Every scene works (in its tall picture), and a photo of your own can be moved and zoomed, with the verse at the top, middle or bottom of the band. A note under the card says how to set it as the lock screen
- Tips & Help, the tips for each tool, a first-use note in Glow and What's New mention them; tools/check-app.js walks Glow (choosing verses, stepping, a list, Back from the chapter and from the wallpaper, and from Present) and the wallpaper's size

### 📜 The Titles of the Psalms (v63)
- **116 Psalms open with their title**, as in a printed King James Bible: *“To the chief Musician, Maschil, A Psalm of David, when Doeg the Edomite came and told Saul, and said unto him, David is come to the house of Ahimelech.”* The title is part of the inspired text; it sits above verse 1 in the reading type, in italics. **Psalm 119 has its Hebrew letters** over each of its 22 parts (א ALEPH. … ת TAU.)
- **Not a numbered verse**: every verse keeps its number and its text, so highlights, notes, lists, Sword Drill and links are untouched. Select All, Copy and Share of a whole Psalm start at verse 1 as before, and Present and the audio Bible are unchanged; the title can still be selected and copied by hand like any text on the page
- **📜 When it was written**: where a title tells the occasion (Psalms 3, 18, 34, 51, 52, 54, 56, 57, 59, 60, 63 and 142), a fold under it, shut until opened (and remembered per device), lists the passages that tell the story, each opening its chapter, and the people in it. For Psalm 52: 1 Samuel 21:1–9 (David at Nob; Doeg is there), 22:6–10 (Doeg tells Saul at Gibeah), 22:11–19 (the priests of Nob slain), 22:20–23 (Abiathar escapes to David), and Saul, Ahimelech, Doeg and Abiathar. Only what the title says: where it could be either of two times or places (which cave in 57 and 142; which flight in 63), both passages are given; a title with no occasion (Psalm 7's Cush, Psalm 30's dedication, Psalm 90's Moses) has no fold
- **The chapter's buttons follow that history**: 📅 opens the Timeline at the event (Psalm 52: *David flees from Saul*, about 1062 B.C.), 🧭 the journey at its stop (*David fleeing Saul* at Nob), and 📍 Where maps the places of the title and the history (Nob and Gibeah)
- **The Timeline** shows, under an event, the Psalms written then (*David flees from Saul*: 📜 34, 52, 54, 56, 57, 59, 142). Two events are added: *David's wars; Edom subdued* (2 Samuel 8–10, 1040 B.C., Psalm 60) and *Absalom's rebellion* (2 Samuel 15–18, 1023 B.C., Psalm 3). **A journey's stop** shows its Psalms under *In the Psalms* (Nob: Psalm 52; Gath: 34 and 56; Adullam and En-gedi: 57 and 142)
- **Search finds the titles**: *Doeg* lists **Psalm 52 · the title** with 1 Samuel 21:7 and 22:9, 18, 22, and tapping it opens the Psalm at its title; it has 📝＋ Add to Study like a verse. The Hebrew letters of Psalm 119 are found too (*aleph*). The Concordance still counts verses only
- **People and places point to the titles**: Doeg's, Ahimelech's and Saul's pages list *Psalm 52 · the title* beside their verses in Samuel; Nob, Gath (34, 56), Ziph (54), Zobah, Aram-naharaim and Edom (60) do the same. OpenBible's data counted the titles of Psalms 56 and 60 as their verse 1 (as the Hebrew does), so those places were tied to verses that do not name them; they now belong to the titles. Cush the Benjamite reads *the title of Psalm 7*, not *Psalm 7:0*
- **The chapter pages** (kjv/psalms-52.html …) show the titles and the letters of Psalm 119 too; rebuilding them also carried in the small text fixes of earlier releases (Ecclesiastes 7, Isaiah 2, Joshua 7, Leviticus 25, Mark 10, Revelation 19)
- New source **tools/psalms/titles.json** (from eBible.org's KJV, public domain, checked against the 1769 text; the translators' italic words in [brackets]) and build script **tools/build-psalm-titles.js**, which writes each title into bible/Psalms.json as the chapter's `title` and Psalm 119's letters as `heads`, leaving the verses exactly as they were (it checks), so an older copy of the app simply ignores them. Phones that saved Psalms before fetch it again once, quietly (BOOK_FIXES v2, now per book); tools/check-app.js checks the file is up to date and walks the titles from the reader, search, the people and places, the Timeline and a journey
- Tips & Help, the reader's first-use hint, the Journeys, Timeline and Names tips and What's New mention it

### 🎵 Hymns on the Verse (v62)
- **On the verse card**: when a hymn stands on the verse you tapped, a fold, **🎵 A hymn on this verse** (or *2 hymns*), appears above the Hebrew & Greek fold. It stays shut until opened (and stays open or shut as you left it, per device); a verse no hymn is built on shows nothing, so a plain reader never sees it. Tap a hymn to read every stanza; the 📖 buttons on the hymn, or Back, return to the chapter
- A range such as *Psalm 104:1–5* covers each verse in it. Today 259 verses are tied to a hymn (each hymn lists the one to three verses it stands on); more can be added to tools/hymns/list.js
- New file **hymn-index.json** (~17 KB), written by tools/build-hymns.js beside hymns.json: each hymn's title, author and year, and the verses it stands on, so the card never has to load the whole hymnal
- Tips & Help, the verse hint and What's New mention it

### 🎵 224 Hymns of the Faith (v61)
- **Search → Hymns grows from 98 to 224 hymns**: more of the old gospel hymns (*Hiding in Thee*, *Be Not Dismayed Whate'er Betide*, *Beulah Land*, *In the Garden*, *Brighten the Corner Where You Are*), the great hymns of the church (*A Mighty Fortress Is Our God*, *Abide with Me*, *The Church's One Foundation*, *Immortal, Invisible*, *And Can It Be?*, *How Firm a Foundation*) and the Christmas carols (*Silent Night*, *O Come, All Ye Faithful*, *The First Noel*, *What Child Is This?*, *We Three Kings*), each with every stanza, its refrain and the Scriptures behind it (every reference checked against the KJV text)
- **Only public-domain words**: every new hymn's words were published before 1928. Modern worship songs and anything still under copyright were left out on purpose, as were Marian hymns and the Coptic saints' songs found in the same collections. Christmas carols of older Catholic origin are included, since their words are about the Lord's birth
- **The hymns you already know have not moved**: a hymn is opened by its number in notes and shared links, so the 98 keep theirs and the new ones follow. The list gathers them under the same nine sections
- Sources (all open): h1rdr3v2/open-hymnal-json, josmithua/song-data (Believers Hymn Book, Sacred Songs for Singing Saints), pathawks/Christmas-Songs (CC0) and michaelfarah27/HymnsXMLFiles, each hymn's source noted in tools/hymns/texts.json. Authors and years were set by hand (the open files have few); the words are lightly cleaned of typing slips and are worth a proofreading beside a hymnal
- Tips & Help, the Hymns tool's tip and What's New say 224

### 🧭 Any Pace, Listening Counts, Share a Link (v60)
- **🧭 Make your own plan: any pace**. Under the 1–5 buttons, **More chapters a day, or finish in so many days** takes any number of chapters a day (the New Testament at 9 a day), or a number of days to finish in, and the chapters are spread evenly over them (the whole Bible in 182 days is 6–7 a day; the Old Testament in 31 days is 29–30). The plan stores its days as custom.days beside per, so an older copy of the app still reads it (at per a day)
- **Listening counts as reading**: a chapter heard through on the Scourby audio Bible, in Chapter Play (auto-play included) or Book Play, counts just as one read to its end: the calendar, the 🔥 streak, the book in the Reading Journey and every plan it is in, whether or not the page was scrolled. Only time really listened counts: skips and drags along the bar are jumps, and at least half the chapter must be heard (unless Chapter Play took up where it left off)
- **Share a link to a chapter or verses**: **Share** on the verse card now sends the verse with a link that opens the app on it. Several verses chosen together are shared with a link that opens on them all lit up (#John+3:3-5,8); with every verse selected (Select All) it links to the whole chapter (#Ephesians+2). Someone opening the app for the first time from a link sees the verses first: the welcome waits until they leave the chapter, and a note says to read on with Next
- **Home at the top of a chapter**: the button beside the book's name read as “← Ephesians” but went Home; it now says **⌂ Home**
- Tips & Help, the reader's and the plans' first-use hints, and What's New mention them

### 🎧 Hear Every Psalm Sung (v59)
- **🎧 Sung on a Psalm**: under the chapter title of any Psalm, **🎧 Sung** opens the FBC Hymns app (fbckjv.app/Hymns/?psalm=23) on that Psalm, sung word for word from the King James Bible with the verses to follow. A long Psalm that is recorded in parts (119) opens at the first part with the others listed beneath. Other books show nothing new
- Tips & Help and the reader's tips mention it

### 🎧 Hear the Hymns Sung (v58)
- **🎧 Listen on a hymn**: in Search → Hymns, 39 of the 98 hymns have a recording in the FBC Hymns app (fbckjv.app/Hymns/) — marked 🎧 in the list. **🎧 Listen** on the hymn's page opens it there, playing, with the words to follow
- **The Hymns app leads back to the Word**: it now reads this app's hymn words and Scriptures, so its lyrics show **📖** buttons that open the verses behind each hymn here, and every Sung Psalm shows its verses from this app's KJV text
- New build script **tools/build-hymn-recordings.js** reads the Hymns app's song list (a Hymns checkout beside this one) and writes tools/hymns/recordings.json (hymnal title → song); **build-hymns.js** adds the song as an 8th field in hymns.json, which older copies of the app simply ignore. Congregational recordings are preferred, then piano, then specials

### 💾 A Backup File of Your Own (v57)
- **⚙ Settings → 💾 Save a backup file**: everything the restore code backs up — studies, My Verses lists, highlights and their colour names, notes, plans, the reading log, badges, the streak, Sword Drill and settings — in one file named for the day (FBC-KJV-backup-2026-10-07). On a phone the share sheet opens, so it can go to Google Drive, iCloud Drive, Files or an email; on a computer it downloads. (Chrome on Android shares it as .txt, the same content.) No account or sign-in
- **📂 Restore from a file**: says what the file holds (“12 studies, 4 lists, 230 highlights…”) and asks first; it is merged in item by item like a sync, so nothing on the phone is removed and anything changed there since is kept. Then it is backed up and the app reloads
- Settings shows when this phone last saved a file. When the backup nears or passes its size limit, the card offers **Save a file**
- Tips & Help: a row for the backup file, and the Important note suggests saving one now and then

### 🔤 Hebrew & Greek — Strong's (v56)
- **Every word of the KJV tied to its Hebrew or Greek word** by James Strong's numbers (1890): 8,674 Hebrew and 5,523 Greek words, and 94% of the words in the text (the rest are mostly the translators' italic words, which have no original behind them)
- **On the verse card**: a fold at the bottom, **🔤 Hebrew words · Strong's** (Greek in the New Testament), lists the verse's words — *In the beginning* H7225, *God* H430, *created* H1254 … Tap one for the original word, how to say it, its meaning and how the KJV renders it, then **Full entry · every verse ›**. The fold stays open or closed as you left it (per device), so a reader who never opens it never sees more than one quiet line
- **A word's page**: the Hebrew or Greek in large type, the transliteration and how to say it, Strong's definition, the word it comes from (each number a link to its own page), Strong's list of KJV renderings, and **every verse** it is in with its English in bold — 30 at a time, each tapping through to the chapter. **First in** names its first mention. The renderings counted in the text (*mercy 135 · kindness 38 · lovingkindness 25*) are chips: tap one to see only the verses where the translators chose that word. **📝＋ Add to Study**, **📤 Share** (with a link that opens the page) and **📖 … in Webster's 1828**
- **Search → Hebrew & Greek**: search by English word (the words the KJV renders by it, most used first), by the Hebrew or Greek word itself (*chesed*, *agape*), or by number (*H2617*, *G26*); Both / Hebrew · OT / Greek · NT; with nothing typed, 26 words worth knowing. Recent searches are kept like the other tools
- **Search**: typing a number (*G26*) gives a row that opens it, and a single word (*mercy*) adds **Hebrew & Greek — “mercy”** to *In the study tools*. A Dictionary word has **🔤 The Hebrew & Greek behind “grace” ›**
- New build script **tools/build-strongs.js**: lines the CrossWire KJV's tags up with the app's own text (word by word by their letters; the ~180 verses spelled differently, such as *Adonizedec* / *Adoni–zedek*, matched word by word) and writes strongs/v/ (each book's verses), strongs/H.json and G.json (the word lists) and strongs/H0.json … (the entries, 500 to a file). Each loads on first use and is kept on the device. Sources in tools/strongs/ (public domain)

### 🎤 Say It Aloud (v55)
- **🎤 in Sword Drill**: in First Letters and Full Recall, tap 🎤 beside the box and say the verse — the phone's speech recognition keeps listening (it restarts itself when it pauses), and each word you say that matches the next word fills in. It is forgiving: the recognizer's modern English counts (“has” for hath, “you” for ye, “in treat” for Intreat, a word a letter or two off, numbers), a small word it drops is filled in, and a word it mishears is passed over — never a mistake. It stops at the end, on 🎤, Back, or when the app is put away. Works where the browser supports speech (Chrome on Android; Safari on iPhone with dictation on)
- **No more false mistakes from the space bar** in Full Recall: a phone keyboard that hands back the word just accepted when you press space (or its space alone) is ignored; a real wrong word followed by space still counts
- **Finishing a book is celebrated**: when the last unread chapter of a book is read to the end, a “Ruth — read through! · 12 of 66 books” card and confetti, and it is ticked off in your Reading Journey (the first time only); any badge earned with it follows after
- **✓ on chapters you have read** in each book's chapter list, with “3 of 4 chapters read”
- **✓ Mark chapters I read before**: for reading done before the app counted it (or in a printed Bible) — tap the chapters to mark them. They count toward books, the Reading Journey and badges, but not the calendar's days; finishing a book this way is celebrated too

### 🧭 Make Your Own Plan (v54)
- **🧭 Make your own plan** (Plans page, under Add a plan): choose what to read — The Gospels, Psalms, Proverbs, Paul's letters, The Law, The Prophets, the New or Old Testament, the whole Bible, or any books one by one — and 1 to 5 chapters a day. It shows the size as you choose (“89 chapters · 45 days at 2 a day”), names itself (or give it your own name), and then works like every plan: your own pace, chapters count when read to the end, Mark read, the end-of-chapter bar, Home, the reminder, Start over, Read again. It syncs with the plan it belongs to. Finishing one earns the **🧭 Your Own Plan** badge
- **🖍 Highlight several verses at once**: on the long-press bar (Select All · Screenshot · Copy All · Share / Save · Highlight · Sword Drill · Study), pick a colour by its name — or take highlights off — with Undo
- **⚔️ Sword Drill one verse at a time from a list**: each verse or passage in a My Verses list has **⚔️ Drill** (beside **📸 Card**); the whole-list Drill button is gone. A verse over 50 words asks first (“Esther 8:9 is a long one — 90 words. Memorize it anyway?”) — selected verses too
- **Undo**: removing a highlight, a note, a verse from a list, a whole list or a study shows “Removed … · Undo” for a few seconds
- **Badges keep their real dates**: badges earned before v54 now show the day they were really reached (from your reading days, or the day a plan was finished), not the day they were first counted
- A list's verses show their buttons in a row under the verse (↑ ↓ · 📸 Card · ⚔️ Drill · ✕)

### 🖍 Colours with Meaning & a Daily Reminder (v53)
- **Name your highlight colours**: ✏️ beside the colours in the verse card opens a sheet to give each a meaning — your own words, or a tap on an idea (Promises · Commands · Salvation · Prayer, or Father · Christ · Spirit · Grace). The names show under the colours, a highlight in a named colour says so (“Psalms 23:1 · Promises”), and the names travel with the restore code
- **Notes → Highlights by colour**: a chip for each colour with its name and count — pick one to see only those verses, each card showing its colour's name. **🔖 Save Promises as a list** puts that colour's verses into My Verses (in Bible order), ready to share, present, drill or put in a study. **✏️ Name / Rename colours** is there too
- **🔔 A daily reading reminder — only if you ask for it.** Starting a plan offers it once (“Would you like a reminder?” · Morning 7 am · Midday noon · Evening 7 pm · No thanks); after that it is on the Plans page under your plans (“🔔 Remind me to read each day” / “Daily reminder: Evening · 7 pm”), where it can be changed or turned off. The note names your next reading (“Next in your reading plan: Proverbs 5 · Matthew 23”) and opens the Plans page. It is per device, uses the same notifications as the Verse of the Day (on iPhone, the app must be added to the Home Screen), and keeps up as you read
- New workflow **plan-nudge.yml** sends the reminders each day through OneSignal to just the devices that chose a time, delivered at that hour in each person's own timezone

### 🏅 Days in the Word (v52)
- **A calendar of the days you read** in the 🔥 streak panel: each day is shaded by how many chapters you read (one, two or three, four or more), today is ringed, ‹ › step through the months, and a month's total is underneath. **Tap a day** to see the chapters you read and tap one to open it
- **Every chapter counts** once you have read to the end of it (at least 20 seconds on it) — the rule the plans use — whether or not it is in a plan. ✓ Mark read on a plan counts its chapters too. Your plans' dated progress fills in the calendar's past
- **16 badges**: First Chapter, 10 / 50 / 100 / 500 chapters, A Whole Book, The Four Gospels, Paul's Epistles, the New Testament, the Whole Bible, 30 / 100 / 365 days in the Word, and one for each plan finished. Each shows its progress (“36 / 50”) or the date it was earned, and a new one is celebrated when you earn it. Badges already reached by past reading are awarded quietly
- **A book you read right through is ticked off in your Reading Journey** for you (books already read through are ticked when you update)
- The streak panel shows **chapters read** beside current, longest and books; the Plans page opens it with **🔥 Your reading calendar & badges**
- The reading log and badges sync between devices, day by day
- **The Verse of the Day is clean again**: the Save / Drill / Card buttons from v51 are removed — tap the verse to open it, where every tool is

### 🔁 Everything Leads Somewhere (v51)
- **Selected verses → ⚔️ Sword Drill**: long-press, pick verses, tap **Sword Drill** — they go into Custom Verses (verses side by side as one passage, up to 6 verses) and Sword Drill opens
- **The long-press bar is back in its old order**: Select All · Screenshot · **Copy All** · Share across the top, then Save · Sword Drill · **Study** (moved to the end)
- **A My Verses list → ⚔️ Drill** puts its verses in Custom Verses (a passage longer than 6 verses is left out, and the toast says so), and **📸** on each verse or passage opens the verse card designer with it
- **✍️ Reading Journal**: at the end of every chapter, “Write about Proverbs 5 in your Reading Journal” opens a study called Reading Journal with today's date and the chapter (tap it to read it again), the cursor ready for your thoughts. Present it, share it or print it like any study
- **CLAUDE.md**: the app's vision — everything leads back to the Word, and every way of using it (reading, plans, Sword Drill, studies and sermons) gets the same care — and the test every new feature must pass

### 💡 Help as You Go (v50)
- **Hints the first time you reach a feature** — one short, friendly card in large, plain type, shown once and never again: Home, reading a chapter (tap a verse; press and hold to pick several), the verse card (highlight, 🔖 Save to a list, Note), Reading Plans, Notes, the Study Notebook, Search and Sword Drill. **👉 Show me** dims the screen and rings the button it means; **Got it**, or a tap anywhere, puts it away (and the tap still does what you tapped)
- Never in the way: one hint at a time, at least a few seconds apart, and never over the welcome screen, What's New, the tour or a question. Seeing a hint also counts as opening that tool's **?**, so its gold dot goes
- **A welcome tour for new people** — four swipeable cards straight after the welcome screen (Read God's Word · Look things up · Read every day · Keep what you find), with **Skip** always there. Anyone updating sees What's New instead, then the hints
- **⚙ Settings → Help as you go**: Helpful hints **On / Off**, **Show the welcome tour**, **Show all hints again** — handy when helping someone set up their phone. **Tips & Help** opens with **Take the welcome tour**. Hints seen and the on/off choice travel with the restore code

### 🔖 My Verses (v49)
- **Bookmarks become lists you name.** Tap a verse, then **🔖 Save** (it was Bookmark): a sheet lists your lists with a tick by each one the verse is in; tap to add or take it out, or type a name for a new list. A verse can be in any number of lists, and the button shows how many (“In 2 lists”)
- **Passages**: long-press to select verses, then **Save** — verses next to each other are kept as one passage (John 10:27–29) with each verse's number
- **Notes → My Verses** (the first list, where Bookmarks was): every list with its count and first references, ＋ New list, and search across names and verses. Open a list to read its verses in full; **↑ ↓** put them in your order, **⇅ Bible order** sorts them; **✏️** renames; **📤 Share** sends the list as text; **🎦 Present** shows it as slides (its name, then each verse); **📝＋ Study** adds it to the open study; **🗑 Delete this list**. Back returns to the lists
- **In the 📝 Study Notebook: 🔖 Insert from My Verses** (first button in the toolbar): pick a list, then tap a verse or passage and it goes into the study right after the paragraph your cursor is in — or **Insert all** for the whole list under its name. Each one is a verse slide when you present. So a verse goes from your reading, to a list, to a study, to the screen, and a tap on its reference brings you back to it in your Bible
- **From a doctrine page**: **🔖 Save to My Verses** saves its verses as a list with the doctrine's name, ready for your own verses to be added
- Your **bookmarks move into a list called “Bookmarks”** — nothing is lost. Lists sync between devices like the other notes, and Home's Notes card counts them
- **Highlights now show their verse.** The Highlights list showed “…” for a verse that was not also bookmarked; it now looks the verse up
- Sword Drill's own list of verses to memorize is renamed **Custom Verses** (it was My Verses), so the two are not confused

### 🏠 A Tidier Home & a Notes Tab (v48)
- **One card style on Home**: Continue Reading, Verse of the Day, the Romans Road, the Old and New Testament, and the new cards below them all match. An arrow that turns folds a card open; **›** goes to its page. The Old and New Testament are one lean line each (the name and the number of books) that fold open to the books, as before
- **Search & Study Tools on Home**: the search box is always showing — type and search without leaving Home. Open the card for all eight tools (Doctrines, Topics, Dictionary, Concordance, Names, Timeline, Maps, Hymns), each one tap away, and **Open Search ›**
- **Reading Plans on Home**: folded, it shows what is next in each running plan (“Next: Proverbs 5 · Matthew 23”); open, each plan with its progress ring, its next reading and **Read**. With no plan running it is one line that goes to Plans. (It replaces the “Your Reading” card from v47 and now sits below the search card)
- **Notes on Home**: folded, your latest study; open, how many bookmarks, highlights, notes and studies you have (each goes straight to that list) and your two most recent studies
- **Sword Drill** keeps its card at the bottom, now with the ⚔ name, and its count of verses due stays current
- **The Saved tab is now Notes**, with a fourth list, **Studies**: every study from the 📝 notebook, newest first, with its date and how many verses it quotes — tap to open it, ＋ New study, ✕ to delete. The search box looks through studies too
- Home remembers which of its cards you left open (on this device)

### 📅 Reading Plans, Your Way (v47)
- **More than one plan at a time** — run Proverbs in a Month, the New Testament in 30 Days and Bible in a Year side by side, each keeping its own place. Each running plan is a card with a progress ring, its next reading (“Day 4 — Proverbs 4”), **📖 Read** for the next chapter and **✓ Mark read** for a day read from a printed Bible or listened to. **All days** opens a grid of the plan's days (read days filled, part-read days half filled, the next one ringed); tap a day for its reading, the date it was read, Read and Mark read
- **A chapter counts when it has been read** — opening a chapter (or tapping past it) no longer checks it off; it counts once you have reached the end of it, after at least 20 seconds on it. Reading straight on into the next day's chapters counts too, but dipping into a chapter far ahead (Proverbs 20 on day 4) does not. A day that was read ahead now checks off as soon as its last chapter is read
- **The end of each plan chapter** shows the plan, whether the chapter (or the day) is read, and a button for the next chapter — “Next: Matthew 2 ›” or “Day 5: Proverbs 5 ›”
- **Your reading on Home** — under Continue Reading, a card with each running plan's ring and next reading; tap to read it
- **⋯ on each plan**: **Pause** (keeps your place, off Home until you resume), **Start over** and **Remove**, asked in the app's own sheet instead of the browser's “fbckjv.app says” box. “Change Plan”, which threw your progress away to choose another, is gone — add a plan instead
- **Finished plans** are kept under Finished with the dates read and how many days it took, with **Read again**. The plan you had running carries over with its progress
- **The app's own question sheet** also replaces the browser box for deleting a study, clearing the Reading Journey and removing the downloaded Bible
- Plans sync item by item like the bookmarks: progress made on two devices is added together

### 🎞️ Teach From Your Study (v46)
- **🎦 Present a study as slides** (new button in the Study Notebook's top bar): the study's name is the title slide; each heading starts a slide, with its points, lists and quote boxes beneath it (a long run continues on the next slide); every verse added with 📝＋ gets its own large verse slide with its reference. Step with the space bar, arrows, a tap, a swipe or a clicker; all the Present settings apply (A− / A+, Classroom, the four themes, Clicker only)
- **✂ Slide break** in the notebook toolbar starts a new slide wherever you put it (shown as a dashed "new slide" line in the study)
- **Pasting a lesson** (for example from a web page or another app) now keeps its headings, lists, quote boxes, bold and italic — any heading level becomes a study heading; colours, fonts, tables, images and scripts are left out
- **🔎 Go to a verse** while presenting (or press /): type "Rom 8:28" or "Psalm 23" and it jumps there; when you came from a study, **↩ Lesson** returns to the slide you were on
- **🎦 Present a journey**: from a journey's stop card — the map fills the top of the screen with the route, and the stop, what happened and its verse fill the bottom in large type; space / arrows / clicker step through the stops, Esc or ✕ Exit returns

### 🗂️ Two-Column Search on Big Screens (v45)
- **List and page side by side** (1100px and wider): in **Topics, Names (people and places), the Dictionary and Hymns**, the list stays on the left (scrolling on its own) and a topic, person, place, word or hymn opens on the right; before one is chosen the right side says what to tap. Back steps through pages as before; turning a tablet to portrait goes back to one column
- **Search page**: tool tiles in a row of four; **search results** in two columns of verse cards
- **Map explorer**: the place card ("What happened here") beside the map instead of below it; **journeys** listed three across
- **Timeline** in two columns; **concordance** words in columns (a word's verses open full width beneath it)
- **Saved** bookmarks, highlights and notes in two columns; **Plans** kept to a readable width
- Phones are unchanged

### 📽 Classroom Present & Resizable Panels (v44)
- **📽 Classroom preset** in Present mode: one verse at a time, never smaller than a back row can read (6.5% of the screen height); a verse too long for that runs onto a second screen ("Esther 8:9 (1 of 2)") instead of shrinking — the arrows and clicker step through the screens, and going back lands on a long verse's last screen
- **Projector themes**: the ◐ button now cycles Dark, Light, **High contrast** (white on black, heavier type, yellow reference) and **High contrast light** (black on white)
- **🖱 Clicker only**: hides the buttons entirely — step with a clicker, keyboard or tap; touch or move near the bottom edge to bring them back
- **Present settings travel with the restore code** (text size, verses per screen, theme, Classroom, Clicker only — `kjv_pres` is now synced)
- **Resizable panels on wide screens**: drag the edge of the verse card, Study Notebook, Where map or a journey's stop column to make it wider or narrower; double-tap the edge to reset. The chapter always keeps at least 480px. Widths are remembered per device (`kjv_panes`, deliberately not synced — a width for a big monitor would not suit a tablet)
- Phones are unchanged

### 🖥️ Tablets and Big Screens (v43)
- **Side by side on wide screens** (1100px and wider — an iPad in landscape, a laptop, a classroom panel): the **verse card** opens as a panel on the right with the chapter still readable on the left (tap another verse and the card changes); **📍 Where** maps open on the right half; the **Study Notebook** opens on the right with the chapter beside it — and a verse card then rises over the chapter, so the notebook stays in view
- **Journeys**: the map on the left, the stop card in a column on the right
- **Map explorer**: a taller map
- **Larger touch targets** on big touch screens (chapter buttons, verse-card buttons, chips, journey buttons, map zoom)
- **Back closes the newest card first** when several are open side by side
- Phones are unchanged

### 🎦 Present Mode (v42)
- **Scripture on the big screen** for a projector, TV or classroom panel: opens full screen from **🎦 Present** under a chapter title (from verse 1, or the first selected verse) or in the verse card (from that verse)
- **As large as the screen allows**: the text is sized to fill the screen; **A− / A+** adjust it; **1 / 2 / 3 verses** at a time with verse numbers
- **Step on** with the ‹ › buttons, a tap on the right or left of the screen, a swipe, the keyboard (→ ← space, Enter) or a presentation clicker (Page Up / Page Down) — on through chapters and into the next book
- **◐ light page** for bright rooms (black on white); the controls fade after a few seconds and return on any touch; ⛶ full screen; ✕, Esc or Back closes. Text size, verses per screen and light/dark are remembered

### 🧭 Bible Journeys (v41)
- **Eighteen journeys** (`journeys.json`, built by `tools/journeys/build.py` from the approved stop list in `tools/journeys/draft.py`): Abraham; Jacob; Joseph sold into Egypt; the Exodus & the wilderness; David fleeing Saul; Elijah; Jonah; carried away to Babylon; the return from captivity; the birth and childhood of Jesus; Jesus' ministry; the last week & the resurrection; Saul's conversion; Philip and Peter; Paul's first, second and third journeys; Paul's voyage to Rome — 196 stops
- **Every stop is a verse that names the place**, checked against the places data when built. Conventional sites throughout (the southern Exodus route, Mount Sinai at Jebel Musa, mount Hor at Jebel Harun, the crossing at the head of the Gulf of Suez); uncertain sites and the lines to them are dashed. The sermon on the mount is shown at the traditional Mount of Beatitudes (dashed); the transfiguration's "high mountain apart" shows both suggested sites, Hermon and Tabor, as dotted references. Routes follow the Euphrates and the coasts where travellers went (under Cyprus and Crete on the voyage to Rome); a dotted arrow points from Joppa "toward Tarshish"
- **The journey player**: the route on the parchment map with numbered stops (tap one to go there); a card with the stop, what happened, the verse itself, **‹ Back**, **Read ›** and **Next stop ›** — the route draws on as you go
- **Text, timeline and map lead to one another**: under a chapter title, **🧭 Paul's second journey** opens the journey at that chapter's stop (📍 Where also lists it); each stop's **📅 About A.D. 52 ›** opens the timeline at its event (dates come from the timeline, so they always agree); on the timeline, events a journey belongs to have **🧭**, and every event has **📍** to show its places on the map
- **Search → Maps**: a 🧭 Journeys list (Old and New Testament) between the map explorer and the classic maps; a place's card and its place page list the journeys passing through it ("Bethel — Abraham's journey · stop 4")
- **Timeline**: new event "David flees from Saul" (1062 B.C., 1 Samuel 19–27)

### 🗺️ What Happened Here? (v40)
- **Search → Maps is now a map explorer**: the parchment map of the Bible lands with every place that has a suggested site, opening on the land of Israel. Zoomed out, the most-named places show; zoom in and more appear, with names wherever they fit (Jerusalem, Samaria, Tyre… in bold first; regions are hollow rings, since the atlas names already label them)
- **Find a place**: type in the box ("beth") for the best matches — exact names first, then the most-named (Bethel, Bethlehem, Bethany…)
- **What happened here**: tap a place for its card — today's name, kind, how sure the site is, verse count — and its chapters grouped by part of the Bible (Creation & the patriarchs, The Exodus & the wilderness, The conquest & the judges, The kings, Exile & return, Poetry & wisdom, The prophets, The Gospels, The early church, The letters & Revelation). Open a group for the verses themselves (ten at a time, "Show all"); **Place page ›** opens the full place page, and Back returns to the map as you left it
- **Classic maps** — the ten 19th-century atlas plates — now sit below the explorer as "📜 Classic maps"
- **Reader**: the 📍 Where button takes the place of the classic-map button; when a classic plate covers the chapter, the live map shows "📜 Classic map: … ›" under its title. Chapters with a plate but no mapped places still show the plate's button
- Map labels no longer pile up: atlas names step aside for pins, and town names avoid both

### 📍 Where Is This Taking Place? (v39)
- **A map of the Bible lands, drawn in the app**: a parchment-style map from Rome to Persia (coastlines, the Sea of Galilee, the Dead Sea, the Nile, Jordan, Euphrates and Tigris) built from Natural Earth's public-domain outlines (`bible-lands.json`, made by `tools/build-bible-lands.js`). No map service and no internet needed once it has loaded
- **Pins**: a gold pin for each place, labelled with the Bible name and today's name ("Bethel · today Beitin"); a dashed ring where the site is uncertain; places sharing one suggested site become one pin ("Baal-zephon & Pi-hahiroth"). Labels move left, right, above or below so they don't overlap
- **Zoom and pan**: pinch, scroll or + / − to zoom from the whole region down to a few miles; drag to move; ⌖ returns to the places. Old-atlas names (EGYPT, ASSYRIA, CANAAN, JUDAEA, GALILEE, The Great Sea…) appear at the zoom where they fit; zoomed in, the other Bible places nearby show as small dots. Tap a pin or dot for its name, kind and certainty, and **Open ›** for its place page
- **Three places to find it**: **📍 Where · N places** under the chapter title (all the places named in the chapter, with a chip for each to fly to it); **🗺️ Show on map** under "Places in this verse" in the verse card; and a map on every place page under "Where it was" (⤢ for full screen). The "Open in a map ↗" link stays

### ⚔️ Sword Drill, Rebuilt (v38)
- **Fixed:** the game screen's styles were lost in a June 24 upload — since then it showed default browser buttons and unstyled text. The game screen is restyled to match the app: the verse in large Crimson Pro, gold blank lines sized to each word, the current word highlighted, a slim progress bar
- **Four ways to practice**, each harder than the last: **📖 Learn** (read it, hide a quarter of the words at a time, tap a blank to peek), **🔤 First Letters** (type the first letter of each word), **🧩 Word Order** (tap the next word from six choices — no keyboard, good for children), **⚔ Full Recall** (type every word; finishing masters the verse as Challenge did). The last mode used is remembered
- **One input bar** stays above the keyboard; a word is accepted the moment it's right — no Enter, no keyboard closing and reopening between words. The game resizes to sit above the on-screen keyboard
- **💡 Hints** (Full Recall: one more letter of the word; First Letters: the word; Word Order: the right chip glows) and **mistakes** are counted; finishing gives **1–3 stars** with the time and best time; a wrong guess shakes gently (and buzzes on phones)
- **After a verse**: "Try Word Order ›" / "Try Full Recall ›" steps up a level; Full Recall shows the review date as before
- **Verse list**: a **▶ Practice next** card at the top (a review that's due, a verse started but not mastered, or the next new one); labels read new / practiced 2× / mastered
- Progress, mastery, badges, streaks and the review schedule are saved exactly as before (First Letters and Word Order count as Guided, Full Recall as Challenge)
- "Roman's Road" corrected to **Romans Road** (memory pack, badge and home card)

### ✦ Clearer Cross-References (v37)
- **Verse card**: the "Compare Scripture" chips are replaced by a plain **Cross-references** list — a "✦ Quoted in" / "✦ Quotes" row for the New Testament quotations, then up to four key words from the Treasury, each with its first three references as chips ("Rom 8:36", "Ps 79:2–3") and "+N"
- **Tap a reference to read it in the card** (tap again to close), with "Read in context ↗", "🔗 Its references" and "📝＋"; tap a word ("“killed” ›"), "+N" or **See all N ›** for the Compare page
- **✦ gems fixed**: each quoted verse now shows one gem (returning to the reader no longer added another each time), placed under the verse number so the verse text isn't pushed over, with a larger tap target so it opens the quotation instead of the verse card; chapters reached with Prev/Next now get their gems too, and the quoted books load in the background so the pop-up opens at once

### 🧭 A New Search Page (v36)
- **Search is now a hub**: under the search box, eight tiles open each study tool — Doctrines, Topics, Dictionary, Concordance, Names, Timeline, Maps, Hymns (the swipeable tab row is gone). The tiles hide while search results are showing and return when the box is cleared
- **Inside a tool**, a "‹ Search" bar with the tool's name leads back to the hub
- **Back works step by step**: from a result, back through each page you opened (a related topic, a person, a place…), then the tool's list, then the Search hub, then Home. Before, a plain Search entry re-showed the last tool, so Back seemed to skip straight to Home
- **Coming back to Search** from the bottom bar starts at the hub, with a "↩ Continue where you were" card (e.g. *Names › Abel*, *Doctrines › Eternal Security*, *Results for “grace”*); tapping Search while already in Search returns to the hub
- **Fixed:** topics that are only a "See …" pointer (*Abarim → See Nebo*) no longer show a stray "·" before "Nave's Topical Bible"

### 📝 Sermon & Study Notebook (v35)
- **📝 in the top bar** opens the active study over whatever screen you're on (Back or ✕ closes it and leaves you where you were)
- **Simple editing in one fixed font**: heading, bold, italic, bullet list, numbered outline with indent/outdent levels (Tab / Shift+Tab on a keyboard), quote box, plain text, undo/redo. Pasted text comes in as plain text so every study stays in the note font
- **📝＋ everywhere** adds to the end of the active study, with a toast to confirm:
  - the verse card ("📝 Add to Study") and **selected verses** as one passage ("Hebrews 9:12–14", verse numbers kept)
  - every verse card in Search — search results, topics, doctrines, Compare Scripture, Concordance, people and places
  - timeline events (date, title and key verse), hymns (title, author, first stanza and refrain), dictionary words (church note + Webster's first sense), people, places, Nave's topics, doctrines, the Compare Scripture verse, and maps
- **Verse quotes keep a tappable reference** — tap it to read the verse in the reader
- **☰ Studies**: keep many studies; switch, start a new one, delete (with confirmation); **share as text** (outline numbers, bullets and quotes kept, with references), **copy**, or **print / save as PDF** on a clean page with the church name and date
- Studies save on the device as you type and are included in the backup/sync (`kjv_studies`); everything is cleaned to the allowed formatting on save
- On narrow phones the reader's Select and All buttons show as icons so the header fits
- Tips sheet explains the notebook

### 🎵 The Hymnal, ⭐ First Mention, 🔗 Follow the Thread (v34)
- **Hymnal** — a new **Search → Hymns** tab with 98 hymns whose words are public domain (written before 1928), in nine sections from *Praise and Worship* to *Christmas and Easter*. Each hymn page shows the author and year, the Scriptures behind it (tappable), every stanza numbered, and the refrain
- Find a hymn by title, author, or any line of the words ("sinking sand" → *The Solid Rock*)
- Chosen from the hymns sung in Independent Baptist churches. Left out on purpose: texts still under copyright (*How Great Thou Art*, *Victory in Jesus*), Catholic-origin texts (*Silent Night*, *O Come All Ye Faithful*, *Faith of Our Fathers*), Unitarian authors, and sinless-perfection texts (*Love Divine*); *Standing on the Promises* omits the "perfect, present cleansing" stanza, as Baptist hymnals do
- Words gathered from open collections (marvinjude/gospel-hymns, josmithua/song-data, pathawks/Christmas-Songs) and proofread against standard hymnals — typos fixed, garbled and missing stanzas restored. The words live in `tools/hymns/texts.json`, the list in `tools/hymns/list.js`; `tools/build-hymns.js` checks every Scripture reference against the KJV text
- **First mention** — the Concordance marks the first verse a word appears in ("⭐ First mention"), and Dictionary word pages show "First mention in Scripture: Genesis 6:8 · used in 159 verses"
- **Follow the thread** — verse cards on a Compare Scripture page have a "🔗 Compare" button that opens that verse's own references (Back steps back through the thread); a verse the Treasury doesn't cover says so
- **Search tabs** sit in one swipeable row (nine tabs no longer wrap into three rows), and the chosen tab scrolls into view
- The filter boxes on the Dictionary, Topics, Concordance, Names and Hymns tabs now share the main search box's style

### 🔗 Compare Scripture, 📅 Bible Timeline, 📜 Concordance Verses (v33)
- **Treasury of Scripture Knowledge** (1830s, public domain) — **305,906 cross-references** in 63,663 phrase groups, each tied to the KJV words it explains, from the CrossReferences.org KJV export (CC BY 4.0). Every reference was checked against the app's KJV text by `tools/build-treasury.js`; one file per book in `treasury/`, loaded and saved on the device on first use
- **Verse card**: "Compare Scripture · N references" lists the verse's phrases ("the beginning", "the Word"); tapping one opens a **Compare Scripture** page with the verse (phrases marked) and each phrase's passages as cards (Back returns to the reader)
- The hand-typed ✦ markers for New Testament quotations of the Old stay in the reader
- **Bible Timeline** — a new **Search → Timeline** tab: 95 events in nine eras from the Creation to the Revelation, each with its key verse quoted from the app's own KJV text. Dates follow Archbishop Ussher's chronology (1650), as in the margins of older KJV reference Bibles, and are marked approximate. Edit `tools/timeline/events.js` and run `tools/build-timeline.js`
- **Reader**: a chapter with a timeline event shows a "📅 About 1491 B.C." button beside the map button; it opens the timeline at that event (Back returns to the chapter)
- **Concordance verses** — tapping a word opens its verses in place, grouped by book with the word marked (40 at first, then 80 more at a time), with "Open in Search ↗"; Back from a verse reopens the word. The verse count matches the concordance figure exactly
- The verse card now scrolls when it's taller than the screen

### 📍 Bible Places (v32)
- **~1,200 places named in the KJV** join **Search → Names**, from the OpenBible.info Bible Geocoding Data (CC BY 4.0) — plain geography drawn from over seventy atlases and reference works, with no commentary. Easton's Bible Dictionary was considered and set aside on doctrinal grounds
- **Place pages**: the modern site (Bethel → Beitin) with how sure scholars are (Confident · Likely · Possible · Uncertain), any other suggested sites, the distance and direction from Jerusalem ("about 10 miles north"), coordinates with a map link, nearby Bible places (Capernaum → Chorazin, Bethsaida, Sea of Galilee), Hitchcock's name meaning, and every verse that names it
- Only verses where the KJV itself names the place are used, and each place shows the KJV's own spelling (Ai, also spelled Hai)
- Names shared by people and places (Abdon: four men and a town) show both on one name page; searching a place's name shows a 📍 card
- **Verse card**: "Places in this verse" — tap one to open it (Back returns to the reader); chips use the verse's own spelling
- Names filter ignores hyphens ("bethel" finds Hitchcock's "Beth-el"), and names show the KJV spelling

### 📖 Webster's 1828 Dictionary (v31)
- **Search → Dictionary** is now Noah Webster's *American Dictionary of the English Language* (1828, public domain) — **62,412 entries** — with the church's **KJV notes** merged in: one entry per word, the note on top as "In the King James Bible", Webster beneath
- Source: the akaitsurugi/webster1828 transcription (CC BY-SA 4.0), plus 21 entries it lacks from DataWar/1828-dictionary (MIT). DataWar's copy wasn't used as the base — ~800 of its entries are scraped website error pages and menu text
- **Scripture references checked and repaired** — the transcription dropped or garbled digits (Hebrews 2:18 printed "Hebrews 2:1", Psalm 139:12 "Psalms 13:1"). All 5,814 references were checked against the KJV: 5,144 correct as printed, **454 repaired** to the exact verse (by matching the quotation, then the headword), 180 too garbled to recover are shown as the **chapter** (never a wrong verse), 35 confirmed by hand (spelling differences, references that illustrate an idea), 1 non-Scripture "reference" unlinked. Every repair is listed in `tools/webster1828/repairs.txt`
- KJV spellings find Webster's (*savour* → savor, *succour* → succor), and words Webster lacks (*shittim*, *ephah*) show the church note alone
- Long entries open to the first senses with "Show the full entry"; references are tappable, and Back returns to the entry
- **Verse card**: a hard word now shows Webster's first definition under the church note, with a link to the full entry
- **Search**: a single KJV word with a church note shows a 📖 dictionary card
- The dictionary loads one letter at a time and is saved on the device

### 👤 Bible People (v30)
- **Search → Names** now covers the ~3,000 named people of the Bible (BibleData, CC BY 4.0) alongside Hitchcock's name meanings
- **Name pages** tell same-named people apart — 24 Zechariahs, 6 Marys — most-mentioned first, each with a one-line description
- **Person pages**: who they were (with tappable references), tribe, other names (*Abram — also called Abraham*; *Saul — also called Paul*), the name in **Hebrew/Greek** with transliteration and meaning, **family & connections** (father, mother, spouses, children, siblings, masters, allies…) as links, and every verse that names them
- Searching a person's name shows a 👤 card for them; "Jesus" points to the topic *Jesus, the Christ*
- Editorial choices in the build: the dataset's entries modelling God as "people" are left out, and "G-d"/"y-h-v-h" are written "God"/"the LORD" as in the KJV

### 🔗 Everything Connected (v30)
- **Verse card**: tap a verse to see the **people named in it** and the **doctrines that cite it** — each a link (Back returns to the reader)
- **Map buttons in the reader** — chapters covered by a Bible map (Exodus 12–40, the kingdoms, the Gospels, Acts 13–28, …) show a 🗺️ button for it
- **Recent searches** under the empty search box (remembered when a result is used; per device; clearable)
- **Concordance word families** — an exact Concordance search offers the word's other forms: "Also include reigned, reigneth, reignest…"
- **Names list** — each name's meaning now sits on its own line

### 📚 Bible Topics — Nave's Topical Bible (v29)
- **~5,300 topics** from Nave's Topical Bible (Orville J. Nave, 1896 — public domain; digitized by BibleData, CC BY 4.0) with over 59,000 references, each checked against the KJV text
- **Topic cards in Search** — search a subject (*forgiveness*, *prayer*, *tithing*, *the holy spirit*) or ask in plain words (*what does the Bible say about anger*) and a card for the topic appears above the verse results. A few modern words are mapped to Nave's terms (*worry* → Care, *gossip* → Talebearer, *generosity* → Liberality)
- **Search → Topics** — browse every topic A–Z or filter by name
- **Topic pages** — Nave's sub-topics as sections with the verse text; neighbouring verses read as one passage. Small topics open fully, big ones (*Jesus, the Christ* has 400+ sub-topics) start collapsed. "See …" links jump to related topics
- **Back works everywhere** — from a verse back to its topic, from one topic back to the last, and from a topic back to your search results, each at the same scroll position
- The topic data is saved on the device on first use, like the Bible books

### ✏️ Did You Mean…? (v29)
- When a search word never appears in the KJV, search suggests the closest real word — *beleive* → believe, *Nebuchadnezer* → Nebuchadnezzar, *thier sins* → their sins — and one tap searches it
- Uses the Concordance's word list, so names and KJV spellings are suggested too; words that name a topic (*worry*) aren't treated as typos

### 🔍 Smarter Search (v28)
- **Whole-word matching** with KJV word forms — *sin* finds sins, sinned, sinneth, sinful and sinner, but no longer "business" or "sing"; *love* finds loved, loveth, lovest and lovely
- If nothing matches as a whole word, search falls back to words that **begin with** what you typed, so a half-typed word still finds verses
- **Exact phrases** in quotes (*"god so loved"*) and **leave words out** with a minus (*love -god*)
- Queries made only of common words (*"it is finished"*) are searched as a phrase instead of being ignored
- Results sort by **Best match** or **Bible order** — the choice is remembered on each device
- Highlighting marks exactly the words that matched
- **Fixed:** page 2 and later now replace the list instead of piling up underneath it; 100 results per page
- **Fixed:** book chips now work on "closest matches" results instead of showing nothing
- Books load in parallel with a progress counter, so the first search is faster
- Switching Old/New Testament keeps Concordance and Names searches in exact-word mode

### 📖 Better Reference Search (v28)
- Understands **Rev. 22:21**, **1John 3:16**, **I John** / **First John**, and ranges across chapters like **John 3:16-4:2**
- Single-chapter books read **Jude 5** as verse 5 — this also restores five Jude verses that were missing from the Doctrines list
- Out-of-range references say so (*"Genesis has only 50 chapters"*) instead of quietly showing a different chapter

### 🏞️ Real Photo Scene Backgrounds (v27)
- Replaced the two weakest procedural scenes (ocean, mountains-gradient) with **real bundled photographs**: a golden-hour wildflower **Meadow** and soft **Misty Mountains** at dawn
- Added a **Calvary** scene (three crosses over Jerusalem) and an **Empty Tomb** scene
- **Calvary** and **Empty Tomb** are *orientation-aware*: portrait cards use a tall image, landscape cards use a wide one
- Final one-tap scene set: **Sunrise, Meadow, Misty Mountains, Calvary, Empty Tomb, Starry night** — plus upload-your-own
- Photos are compressed and precached for offline use, same as the Bible maps

### 🎨 Personalize Photo Verse Cards (v27)
- On cards that use **your own uploaded photo**:
  - **Pinch to zoom / drag to reposition** the image (mouse drag + scroll-wheel on desktop) — the crop always stays filled, no empty edges
  - **Vertical text position** — Top, Middle, or Bottom (portrait cards)
  - **Justification** — Left, Center, or Right
  - **Show/hide the church-logo watermark**
- These controls appear only when a photo is chosen; the gradient styles and bundled scenes are unchanged
- Text-placement and watermark choices are remembered; the crop resets for each new photo

### ↔️ Adjustable Reading Margins (v26)
- New **Margins** control under **Settings → Display** — **Wide**, **Normal**, or **Narrow**
- Adjusts the side spacing around the reading text; **Narrow** brings the text closer to the edges
- Defaults to **Normal** (the existing layout) — nothing changes unless you choose otherwise
- Saved and synced across devices like the other display settings

### 🖼️ Verse Image Cards on a Photo (v25)
- Verse cards can now use a **photo background** instead of only a solid color
- **Bundled scenic backgrounds** drawn in-app — Sunrise, Mountains, Ocean, Meadow, Starry night — no downloads, fully offline
- **📷 Upload your own photo** — the verse is laid over your image with an automatic darkening scrim so the text stays readable
- Works in both **Portrait (9:16, Stories/Reels/TikTok)** and **Landscape**
- Uploaded photos are read on-device only and are never sent anywhere
- Save or Share to socials with the existing card buttons

### 📅 Reading Plans (new tab)
- **Plans** added as a dedicated fourth bottom-navigation tab
- Three plans available: **Proverbs in a Month** (31 days), **New Testament in 30 Days**, **Bible in a Year** (365 days)
- Chapters auto-check off as you read them
- Today's reading card shows individual chapter pills — tap any to open directly
- Day auto-completes when all chapters are read; manual "Mark Day Complete" option also available
- Full scrollable day list with ✅ completed and 📖 today indicators
- Progress bar with percentage complete

### 📚 Reading Journey Checklist
- 66-book checklist at the bottom of the Plans tab
- Two-column grid — Old Testament and New Testament
- Tap any book to toggle ✅ read / ☐ unread
- Progress bar showing books completed
- **Reset button** — clears all 66 with one confirmed tap
- **Share My Reading Progress** — generates a portrait screenshot card of your full checklist for social media

### 🔥 Daily Reading Streak
- 🔥 flame badge in the header tracks consecutive days of reading
- Earns a point when opening a chapter, Romans Road verse, or Doctrine topic
- Tap badge to open streak info card with personal best and milestone display
- Milestone celebrations: 🥉 7 days, 🥈 30 days, 🥇 100 days, 🏆 365 days
- Each milestone celebrated once with a slide-in toast notification

### 🔍 Smart Search Engine (rebuilt)
- **Reference detection** — type `Matthew 24:24`, `Matt 24`, `1 Pet 3:21` to jump directly
- **AND keyword search** — `baptism saves` finds verses containing both words
- **Fuzzy suffix matching** — `saves` also finds `save`, `saveth`, `saved`
- **Stop word filtering** — common words ignored so keywords stay focused
- 150+ book name abbreviations
- Relevance-ranked results — exact phrase matches float to the top

### ⇄ Parallel Passages (chapter level)
- A gold chip strip appears below the chapter title when reading a chapter with known parallels
- Covers all Synoptic Gospel parallels and key OT parallels (Psalm 18/2 Samuel 22, Kings/Isaiah, Isaiah 2/Micah 4, etc.)
- Tap any chip to slide up the full parallel chapter without leaving current reading
- **Open in Reader** button to switch fully

### ✦ Verse Cross-References (OT → NT)
- ~90 curated OT quotation cross-references in the NT
- Small gold **✦** marker appears next to verse numbers where the NT quotes the OT
- Tap to see the OT source verse in a popup card with the verse text
- Multiple sources shown as selectable tabs (e.g. Mark 11:17 → Isaiah 56:7 and Jeremiah 7:11)
- Covers Messianic prophecy, Psalm 22 / Passion, Isaiah 53 / NT, Hebrews citations, Romans theology passages, 1 Peter, and more

### 📖 KJV Dictionary (built-in)
- 164 archaic KJV word definitions
- **Tap any word while reading** — if in the dictionary a definition card slides up instantly
- Covers animals (hart, hind, roe, coney), weights and measures (shekel, cubit, ephah), archaic vocabulary (froward, prevent, quick, let, conversation, charity, peculiar, meat), and theological terms (propitiation, reprobate, concupiscence, impute)
- Fuzzy suffix matching — tapping `holpen` finds `holp`, `waxed` finds `wax`
- Full searchable **Dictionary** tab in the Search screen (third tab)

### 📸 Screenshot Improvements
- **Orientation toggle** — switch between Landscape (wide) and Portrait/TikTok (9:16) formats
- **Portrait redesign** — church name at top, reference bold and prominent, verse text mathematically centred in remaining space, church logo as faded background watermark
- **Church logo** replaces the cross in all canvas backgrounds (verse cards, checklist card)
- **Share button** added to screenshot overlay — uses native share sheet to send image directly to WhatsApp, Messages, Instagram etc.
- Logo loaded asynchronously and used across all three card types (landscape, portrait, checklist)

### 📲 Tips & Help Sheet
- **?** button in the header opens a scrollable Tips sheet
- **Add to Home Screen** guide — detects iOS/Android/Desktop and shows platform-specific step-by-step instructions
- **Tips list** with matching emojis (word tap, ✦ markers, long press, screenshot, streak, reference search, parallel passages, Doctrines, Plans, Reading Journey)
- **⚠️ Cache warning** — clearly explains that clearing browser data deletes streaks, bookmarks, highlights, notes and plan progress
- Shows confirmation if already installed as a home screen app

### 📶 Offline Reading (optional download)
- In the Tips sheet, a **Download All 66 Books** button caches the full Bible text to the device using the Cache API (~3MB)
- Progress bar shows book-by-book download status
- Once cached, chapters open instantly with no internet connection
- `fetchBook` checks the device cache before making any network request
- **Clear cache** button to remove downloaded content
- Does not require a service worker — uses the standard Cache API

### 🏠 Home Screen Watermark
- Church logo sits fixed and centred behind the book grid on the Home screen
- Fades at 7% opacity — visible but never competes with content
- Does not scroll with the page
- Automatically hidden when navigating to other screens

### 🔗 Share Site Button
- **Share Site** button in the header (with icon) opens a QR code popup
- Branded QR code with church logo centred, orange dots, teal corner accents
- **Share Link** button uses native share sheet
- QR code verified scannable before embedding

---

## Improvements & Fixes

### Navigation
- **Cross-book chapter navigation** — Prev/Next buttons now cross book boundaries (last chapter of Ruth → 1 Samuel 1, first chapter shows last chapter of previous book)
- Only disabled at absolute start (Genesis 1) and absolute end (Revelation 22)
- **Floating chapter nav** — Prev/Next redesigned as floating pill buttons at bottom of screen rather than fixed bar at top
- **Back navigation** fully fixed for Doctrines, Dictionary, and parallel passage views — Android hardware back button and in-app back button both work correctly at every level

### Doctrine Browser
- **Repentance** — description corrected: metanoia = change of mind to believe, not turning from sins as a condition of salvation
- **All Have Sinned — Personal Accountability** — replaces "Depravity of Man"; reflects age of accountability, personal sin, Ezekiel 18:20, not inherited Calvinist guilt
- **Biblical Election — Chosen In Christ** — new topic added to Free Will & Election, drawn from Sunday school material; election as purpose/privilege, always "in him", never causation to believe
- **Once Saved, Always Saved — Salvation Cannot Be Lost** — renamed from "Rejecting Arminianism" to state the position positively
- **The Rapture** — Revelation 3:10 removed; Matthew 24:21–31 and Revelation 7:9–14 added as consecutive passage blocks
- **Consecutive verse display** — related verses from same chapter now render as one flowing passage block with superscript verse numbers rather than individual cards
- **Christian Living** category icon corrected (was accidentally set to Star of David ✡, restored to 🕊)
- Back navigation restored so returning from doctrine verse list correctly shows the doctrine category list

### Text & Readability
- **Contrast boost** — dark mode verse text brightened; light mode body text darkened; supporting text (`text-d`, `text-m`) lifted in both themes for improved legibility
- **Font size** — default bumped to 18px; Aa button now scales all text throughout the app (book names, search results, doctrine text, dictionary, saved verses, popups) not just verse text
- **Pinch-to-zoom** enabled on all screens (removed `user-scalable=no` from viewport)
- Streak count font changed from IM Fell English serif (where `1` was indistinguishable from `I`) to Inter sans-serif

### Copy & Share Format
- **New clipboard format** — `Isaiah 40:15\nVerse text` for single verses; `Isaiah 40:15–16\nFlowing text` for multiple verses — no verse numbers, no `(KJV)` tag, reference on first line

### iOS & Branding
- **Apple touch icon** — served as a real file (`apple-touch-icon.png`) rather than data URI; iOS now correctly uses the church logo for web clips instead of screenshotting the page
- **Icon padding** — church logo artwork padded so the teal ring is fully visible within Android's circular crop zone
- **Service worker removed** — eliminated the broken "Install App" Chrome flow; shortcut-based Add to Home Screen now works reliably
- **Header** — updated to show "✝ Faith Baptist Church" on all non-reader screens
- **Bottom nav** — "Books" label changed to "Home"

### Bug Fixes
- **The app goes by its own name (v65.08)** — so any church can hand it to its people, the top of Home, verse cards, plan and progress pictures, Verse Glow, shared lists and messages, the welcome, the QR picture, the backup file and the chapter pages now say *KJVBible App* (with fbckjv.app/KJVBible where there is room) instead of the church's name. A study's title slide and its printed page carry no name but the study's own. The logo stays. Faith Baptist Church is still named as the maker in Settings → About, Privacy and the LICENSE, and on its own doctrine positions and dictionary notes; the license still does not allow the app to be changed or rebranded
- **Share a plan's progress (v65.07)** — 📤 Share progress on a reading plan (and on a finished one, and at the end of the chapter that completes a day) makes a 1080 × 1350 picture for a group chat or a social page: the plan's name, *Day 1 of 30* in a ring, what was just read, a verse about the Word, *Come read along!*, the app's address and the church's name. It opens on the open-Bible scene, with the other styles and scenes to choose from. Made to encourage rather than to boast: no streak or percentage is on it. The shared message carries the link
- **A glow when a plan's day is done (v65.06)** — reaching the end of the last chapter of the day (by reading, by listening, or with ✓ Mark read) brings a brief burst of gold and a card, *Day 1 goal achieved!*, with the plan's name, its ring and the days done. In a chapter it waits for the closing verses to be read, or comes as you leave. It replaces the small text note, goes by itself after about three seconds and never blocks a tap. Finishing a whole plan adds confetti. Book and badge cards wait until it is gone, and with reduced motion only the card shows
- **Chronological Bible in a Year, and a New Year invitation (v65.05)** — a new reading plan on the Plans page follows the church's printed *Bible in One Year, Chronological Reading Plan* day for day: 365 days, every chapter once, in the order it happened. From January 1 to 7, the first time Home is open, *Happy New Year!* names the plans and leads to the Plans page; *Not right now* or Back closes it until next year. It is not shown to someone already on a plan or on a first visit, and it waits for a shared verse, What's New or anything else open. A day's reading now lists its chapters in order and with their gaps (*Psalms 15, 24, 68, 96*). tools/check-app.js checks both, and its pages are now kept from the live Firebase and OneSignal
- **The bars on Home count chapters only (v65.04)** — a book ticked in the Reading Journey showed a full bar even when its chapter list said *2 of 40 chapters read*. The bar and the count now always match the book's chapter list; the Reading Journey keeps its own ticks
- **How much of each book you have read (v65.03)** — on Home, a book you have begun shows a thin gold bar and *12 of 50 ch.*; a finished one shows a full bar and *✓ 50 ch.* It counts the same chapters that carry a ✓ in the book's chapter list, and a book ticked in the Reading Journey shows as finished. A book not begun looks as it always has. Nothing new is stored
- **Download Everything for offline use (v65.02)** — ⚙ Settings → Offline Reading used to save only the 66 books, and said they were ~3 MB (they are about 5 MB). Its button is now **⬇ Download Everything**: it saves the books and every study tool's data as well (Strong's, the dictionary, cross references, topics, people, places, names said aloud, the Bible lands map, journeys, the timeline and hymns, about 35 MB more), so they open with no internet, not only after each has been opened once. When the books are already saved (they still download by themselves, about 5 MB), it reads **⬇ Save the Study Tools Too** and the status shows how much of the tools is saved. The download, and the installed app on opening, ask the browser to keep what is saved even when the device runs short of space (`navigator.storage.persist()`); the box says when it is kept. The audio Bible still needs a connection. Tips & Help, the Maps tips and the offline notes on the map and journeys mention it; tools/check-app.js checks the list of files against the folders, downloads everything, opens Strong's, the dictionary, cross references and a book with the connection off, and checks the browser was asked to keep them
- **The installed app turns with the device (v65.01)** — added to the home screen, the app was held upright (`"orientation": "portrait"` in manifest.json) even with auto-rotate on, so a tablet held sideways stayed in portrait and Large print's two columns could not be reached there. The lock is gone, and the app follows the device's own rotation setting. tools/check-app.js checks that the manifest does not lock it again
- **Easier to read, tap and find your way (v64.04)** — from a design audit of the app on a phone: the tab labels (Home, Search, Plans, Notes) are 12px instead of 9px, and the Verse of the Day heading, Sword Drill's *Verse Memorization*, the Tips & Help headings and the labels in the verse card and select bar are no smaller than 11–12px. Cross-references on the verse card, *See all*, the chapter's Present and Where buttons, the highlight-name ✏️ and Reset in Plans are at least 32px tall, so a finger finds the right one. A gold ring now shows where the keyboard is (useful when presenting from a laptop), and Tab no longer wanders into the screens you can't see. Screen readers find the page's main part and its tabs. The gold "Enable" and "returning" buttons read more clearly, the version line in Tips & Help is no longer faded, and the streak milestone slides in calmly. Four pictures that were written into the page (the home watermark, the share QR code, the verse-card logo and the tab icon) are now files kept for offline use, so each update downloads 168 KB less
- **The KJV text checked verse by verse against five other KJVs; 273 more verses set right (v64.03)** — prepared in October and checked again against the Pure Cambridge Edition, eBible.org’s 1769 KJV and a third text before it went in (the 274th, 2 Kings 8:16, came first in v64.02). The app's text, the first thing added to the project, came from a transcription descended from Project Gutenberg's, which had modernised and mistyped the 1769 text in places. Every one of the 31,102 verses was compared with the Pure Cambridge Edition (Bible Protector), eBible.org's KJV (1769), eBible.org's KJV 2006, thiagobodruk/bible and Project Gutenberg #10. A verse was corrected only where our reading was shared by no source but Gutenberg and the Pure Cambridge reading had at least one other independent witness:
  - **LORD and Lord** (about 120 verses): *Lord* (Adonai) had been printed *LORD* and the reverse — Psalm 2:4 *the Lord shall have them in derision*, Psalm 3:1 *LORD, how are they increased*, *Lord GOD* (Genesis 15:2), and *LORD* in New Testament verses where the KJV has *Lord* (Matthew 1:20, John 20:28, Acts 15:11 *the grace of the Lord Jesus Christ*)
  - **Son of David** capitalised again in Matthew, Mark and Luke (*Hosanna to the Son of David*); *the Spirit of God hath made me* (Job 33:4); *my god* (Daniel 4:8)
  - **Words**: Jeremiah 34:16 *whom ye had set at liberty* (was *he*); 1 John 2:23 *but he that acknowledgeth the Son* (*but* was missing); Joshua 4:5 *ye*; Joshua 19:2 *or Moladah*; Psalm 50:17 *castest*; Nahum 3:16 *flieth*; Joel 2:24 *fats*; 1 Chronicles 2:4 *bare*; 2 Chronicles 33:19 *all his sin*; Psalm 148:8 *vapour*; Romans 9:9 and 4:19 *Sara*
  - **The KJV's own spellings** given back: *cloke*, *any thing*, *every thing*, *to day*, *to morrow*, *firstborn*, *throughly*, *chesnut*, *Nicolaitans*, *Ænon*, *Æneas*, *wits’ end*, *ours* (Mark 12:7), and names (*Carchemish*, *Kerioth*, *Geba*, *Adonizedek*, *Hapharaim*); Psalms 70:1 and 92:1, Proverbs 22:1 and Lamentations 3:1 had their first words in capitals
  - **Punctuation** as printed, and words written together or apart as the KJV has them (*daytime*, *noonday*, *housetops*), in about 75 verses
  - Not changed: 144 verses where our text agrees with the Oxford-printed 1769 text and only the Pure Cambridge differs (*enquire* / *inquire*, *counsellor* / *counseller*, *razor* / *rasor*, *Spirit* / *spirit* in Acts 11:12, 11:28 and 1 John 5:8). They are listed in tools/text-review/edition-differences.json, a choice of edition for the church to make
  - Everything that copies the text was rebuilt with it: the concordance's counts, Strong's (now lined up word by word in 126 verses, from about 180), the Timeline's key verses, the places, the chapter pages, and the Treasury phrases of the corrected verses. Phones that saved these books fetch them again once (BOOK_FIXES v3). The comparison (tools/text-review/compare.py, vote.py), the corrections with their witnesses (corrections.json) and tools/apply-text-corrections.js are kept so it can be run again; tools/check-app.js checks every correction is in
- **2 Kings 8:16 reads “Jehoshaphat” (v64.02)** — the verse showed *the son of Je hoshaphat*, with a stray space in the name. Fixed in bible/2Kings.json and the chapter page kjv/2-kings-8.html; phones that saved 2 Kings fetch it again once, quietly (BOOK_FIXES v3). A search of the whole Bible for other names or words split the same way found none
- **The morning notification sends the same Verse of the Day as the app (v64.01)** — the daily notification keeps its own copy of the 365 verses, and two days had drifted: on July 23 it sent Psalm 28:7 while the app showed Psalm 27:1, and on November 10 it sent Jeremiah 17:5 (*Cursed be the man that trusteth in man*) while the app showed Jeremiah 1:5. Both now match the app, and tools/check-app.js compares the two lists day by day so they can't drift again
- **The sleep timer can be turned off (v63.04)** — tapping 🌙 on the audio player used to cycle 15 → 30 → 60 → off, widening the button and squeezing the bar, with no plain way to cancel. 🌙 now opens a short sheet: 15, 30 or 60 minutes, **Turn off the sleep timer** (when one is set, with the minutes left) and Cancel; Back closes it. The moon stays small and turns gold while a timer is set
- **Back always returns to where you began (v63.03)** — every way into a chapter or a page from a card, map or tool now keeps your place: Back brings back the verse card (after a person, place, word, Strong's entry, hymn, timeline, journey, Present or the card maker), the cross-reference card and the parallel-passage panel (after Open), the chapter's 📍 Where map and any map of places, a classic map (after *Read about it*), Tips (after *All tips & help*), the reading calendar (after a chapter) and Sword Drill on the same verse (after its reference), each over the page and chapter that was under it, just as you left it. Back once more closes it. Before, most of these closed and Back went on past them. One mechanism does it (`stepAside`), and tools/check-app.js walks each of these
- **Back returns to the journey (v63.02)** — from a journey stop, Read ›, the stop's verse, its place, its Psalm, the timeline or the classic map all left the journey behind: Back went to whatever was under it. The journey now steps aside and keeps its place, so Back brings it back at the same stop, over the page it was opened from; Back again closes it
- **A journey stop's verse opens its chapter; a new card scene (v63.01)** — on a journey (David's, or any other), tapping the verse quoted at a stop did nothing; it now opens that verse in its chapter, marked in gold, like **Read ›**. Verse cards gain a photo scene, **Morning devotion**: an open Bible on a wooden table by a sunlit window, softened and shaded behind the words so the verse reads clearly in landscape and portrait (backgrounds/morning.jpg and morning_land.jpg, kept for offline use)
- **The churches of the New Testament: a map and a journey (v62.25)** — Search → Maps → 📜 Classic maps has an eleventh map, *Local churches of the Bible: 70 AD*: 34 churches from Rome to Jerusalem and the six regions of churches, each with the verse that names it (drawn as an SVG, saved as maps/local-churches.jpg and kept for offline use). Beside it, a new 🧭 journey, **The churches of the New Testament**, visits the same 33 churches (all but *Babylon*, read on the plate as Rome) on the app's own map in the order the Bible tells of them, from Jerusalem through Paul's churches to the seven churches of Asia. Each stop is a verse that names the church. It is drawn as numbered pins with no route line, since no one road joins them, and a **📜 Classic map** button at the top opens the printed plate. Any journey with a classic map of its own now has that button (Paul's journeys, the Exodus, the Lord's ministry). The plate is offered from a chapter only through **📍 Where**, in Epistle and Revelation 1–3 chapters that name places, so chapters such as Romans 8 gain no new button. Chapters with a stop show the 🧭 journey button (Revelation 2–3, Colossians 1 and 4, Philippians 1, Romans 1 and 16, Titus 1)
- **Search reads a range of chapters (v62.24)** — *2 Samuel 11-12* was taken as words and showed every verse with *Samuel* in it. Search now lists both chapters, each with a ↗ Read button to open it; *Jude 3-5* (a book of one chapter) still means verses 3 to 5
- **Every chapter of the audio Bible starts in the right place (v62.23)** — the chapter timings for Alexander Scourby's recordings were measured from the recordings themselves: each chapter now starts at the reader's own announcement (*Chapter twenty-one*, *Psalm twenty-three*) and ends just before the next. About 80 chapters had started or stopped noticeably off, some by a minute or two (2 Samuel 4 began in the middle of chapter 3; 1 Samuel 25 near its fourth verse; John 21 a sentence in). The 1 Kings recording runs on into 2 Kings, and 1 Thessalonians into 2 Thessalonians: their last chapter, and playing the whole book, now stop at the end of the book. The tools are in tools/scourby.
- **Chapter audio stays in its chapter (v62.22)** — playing one chapter, the progress bar shows that chapter, but a tap on it moved to the same point in the whole book (a touch near the end of John 19's bar played John 18). A tap now moves within the chapter shown.
- **A sweep for bugs, area by area (v62.21)** — the streak rules are unchanged.
  - **Search:** other forms of a word are tried before closest matches (*being interpreted a stone* finds John 1:42, *by interpretation, A stone*); *being* counts as a common word like *be* and *been*.
  - **Your work is safer:** typing in a study is no longer lost when another study opens straight after; **＋ Add** with a list's own name never takes the verse out; the Save sheet's rows stay put while you tap; a highlight change can no longer strip a study's tappable reference; a Reading Journal heading for John 1 is no longer mistaken for John 10; 📝＋ on a cross-reference adds the passage with its verses numbered; a long link no longer pushes ✕ off a note; damaged storage no longer stops Home or the notebook.
  - **Reading:** two books tapped quickly on a slow connection no longer mix one's text with the other's name; Back after Next into a new book shows that book's chapters; the Gospel parallels follow Next and Prev; the Verse of the Day turns over in an app left open overnight; 13 chapters of the Scourby audio (John 20, 1 Corinthians 15 and others) now play their chapter instead of under a second (the split between each and the next is estimated by word count).
  - **Bible text:** six slips put right (*thyself ?* in Ecclesiastes 7:16 and Isaiah 2:22, *God:for* in Leviticus 25:17, double spaces in Joshua 7:2 and Revelation 19:3, a trailing space in Mark 10:19); phones that saved those books fetch the corrected copy once, quietly.
  - **Sharing:** a Style tap on the Sword Drill certificate keeps the certificate; the certificate and several-verse card show only the buttons that work on them; Back on the Screenshot Verses tray closes just the tray; ✕ or Esc on Present with *Go to* open ends full screen; Copy on the verse card says it copied; one Psalm reads *Psalm* in the tray, its card and the numbered Copy.
  - **Streak card:** a floating ✕ at its top right (it stays in view as the card scrolls) replaces the Close button at the bottom.
  - **Sword Drill:** *Add your own verse* shows above the list; a slow load can't start the wrong verse, and a failed one says so; badges and the memory streak survive a restore; Proverbs 3:6 was in two packs (the Wisdom Pack now has Proverbs 15:1); a Psalm added from the reader isn't added twice; a broken memory streak no longer shows on the list or the certificate; two badges earned together both show; a lone mark or a hyphenated word (*God-ward*) no longer gets stuck; a number heard as digits matches; removing your own verse asks first; First Letters, Word Order, Learn and Full Recall each keep their own best time (the older shared times are kept for older copies of the app); the verse's reference in a round, and under *Well Done!*, is tappable and opens the chapter.
  - **My Verses:** each list has its own name. Making or renaming a list with a name already used (in any capitals) opens or keeps the one you have, and says so; lists that already share a name are left as they are.
- **Verse of the Day (v62.20):** Psalm 28:7 came up twice a year; its second day (23 July) is now Psalm 27:1, *The LORD is my light and my salvation; whom shall I fear?*
- **Search finds what you mean, every time (v62.19)**
  - **No more stale results:** a search still loading from an earlier word could draw its results after you had typed something new. Each new letter now retires the search before it, and Enter, a recent search, the Testament buttons and the Concordance all replace a typed search still waiting to run.
  - **Everyday words:** *God loves* finds *God loveth*, *he teaches* finds *he teacheth*, *carries* finds *carrieth*, *says* finds *saith*, and *your* also finds *thy* and *thine* (*your word is a lamp* → Psalm 119:105).
  - **Misspellings put right:** when a misspelt word finds nothing (*salvaton*, *faith beleive*), the results for the right spelling show, with **Search for "…" instead** to see what was typed.
  - **Closer "closest matches":** when no verse has every word, the verses with the rarer words come first (*jesus heals* opens with *who healeth all thy diseases*, not every verse that says Jesus).
  - **Enter** searches at once and puts the keyboard away.
  - The Testament buttons no longer clear the Hebrew & Greek language buttons, and one Verse of the Day (10 November) named a book that does not exist; it is now Jeremiah 1:5.
- **Psalm 47, and only the names a verse says (v62.18)**
  - **Psalms:** one Psalm now reads as the KJV prints it, **Psalm 47** or **Psalm 23:1**, in these places:
    - the reader's header and the line under the title (where other books say *Chapter 9*);
    - the verse card, screenshots, Copy and Share;
    - plans and Continue Reading;
    - My Verses, Highlights and Notes;
    - Present and the Verse of the Day.
  - **Several Psalms** keep the plural (*Psalms 23–24*), and the book is still *Psalms*. Saved highlights, notes and lists are untouched.
  - **Names:** a verse's Names row lists a person only when the verse uses one of their names. 3 John 1:1 (*The elder unto the wellbeloved Gaius*) no longer lists John, its writer. Peter still leads to Simon Peter.
- **A way to write to the church, and plainer streak words (v62.17)**
  - **Write to the church:** Settings → About has **✉️ Write to the church** (the church's email, kept out of the page's text so robots cannot harvest it), and the Privacy page says to write there to have a restore-code backup removed.
  - **Streak words:** Tips & Help and the streak panel now say what a 🛡️ shield does: it keeps your streak through a time away. The streak rules themselves are unchanged.
  - **Present:** Back on Present's **Go to** box closes just the box
  - **Licence:** the app is © Faith Baptist Church of Plymouth County under **CC BY-NC-ND 4.0**. Churches and anyone may use and share it as it is, with the church named, but may not sell or change it. Details are in the new LICENSE file and in Settings → About. Works by others keep their own terms; the Webster transcription stays CC BY-SA 4.0
- **Before sharing widely: a sweep for bugs (v62.16)**
  - **Your notes are safer.**
    - A phone with no room left can no longer undo a newer edit made on another device.
    - Sword Drill progress, your own drill verses and the books you have read now merge between devices, verse by verse, instead of the last phone to sync winning.
    - An older backup file can no longer take your streak's date backwards.
    - A full phone says so on restore.
    - The notebook no longer says *Saved* when it was not.
  - **Back does what you expect.**
    - While picking verses, Back puts the bar away and keeps the chapter.
    - Back closes the Copy sheet and What's New.
    - ✕ on Tips & Help, the chapter list and the screenshot tray no longer leave a Back press that does nothing.
    - A pop-up over a map closes before the map.
    - A study you closed stays closed.
    - Back while picking verses in a list returns to the list.
  - **Screenshots:**
    - The style buttons on a screenshot of several verses keep that card.
    - A long passage in portrait makes the card taller instead of running off it.
    - The long-press bar and Add to Study read *John 3:1, 5* for a gap.
  - **Elsewhere:**
    - Present's *Go to* says when a chapter or verse is not there, instead of freezing.
    - Reading plan names are shown as typed.
    - The Sword Drill streak counts your own days, not world time.
    - The Verse of the Day turns at midnight all year.
  - **Privacy:** a plain-words **🔒 Privacy** page in Settings → About.
  - **Doctrine:** the doctrines are labelled *the primary doctrines of the faith*.
- **Tips & Help catch up (v62.15)** — the verse card's tip, the Dictionary and Names tool tips, the reading hint and the *Hear it* tip now describe today's card: tap any word of the verse for its meaning, the one 📛 Names row, the Cross-references fold, ✕ Close at the top or a tap outside. Picking verses now says *Tap more verses to add them · tap a blank spot when done* (it used to say *long-press was detected!*, even after the Select button on a computer). Checked on a wide screen, beside an open notebook, and on a tablet
- **A plain ✕ on a word's meaning (v62.14)** — the meaning that opens under a tapped word closes with a small **✕** at its top right, like the other panels, instead of *✕ Put away*
- **Tap a word of the verse (v62.13)** — on the verse card, any word of the verse (all but the smallest) opens its meaning just below: our church's KJV note on top where there is one, then Webster's 1828, and **Full dictionary entry →**. A thin entry for a form gives the root word's instead (*transfigured* → *transfigure*). A name opens its place in the Names row. This replaces the **📖 Words in this verse** row, which offered only 100 chosen words. A first-use hint and Tips & Help show it. The church's notes on **election** and **elect** now say what the Election doctrine says: being singled out by God for a special purpose, privilege, or service, never God choosing who will believe, and always with conditions, responsibilities and warnings. **Predestinate** now reads *God's planned purpose for all believers*
- **Cross-references fold (v62.12)** — on the verse card, **🔗 Cross-references · 23** is now a fold like Strong's and the hymns: open as before, but one tap on the heading puts it away and the card stays shorter on this device until you open it again. **See all ›** sits just inside it
- **One row for the names in a verse (v62.11)** — the verse card's *Names*, *People* and *Places* rows are now one, **📛 Names in this verse**: each person and place once, under the name the verse uses (*Peter*, not *Simon*), in the order they come. Tap a name for its meaning from Hitchcock, then **👤 Simon · Peter, brother of Andrew ›** opens the person's story or **📍 Where Bethel was ›** the place's site; **🗺️ Show on map** sits under the names. *Cited in our doctrines* stays below. Tips & Help mentions it
- **A tidier verse card top (v62.10)** — the ✕ Close bar now sticks right at the top of the card with a thin line under it, so text no longer peeks above it as the card scrolls; and **Add to Screenshot** sits on one line
- **Screenshots of skipped verses, and a list screenshot (v62.09)** — verses picked with gaps now read as chosen, **John 3:16–17, 36** (not *3:16–36*), and the screenshot, Copy and Share join their words with **…** where verses are not next to each other. In My Verses, **📸 Screenshot** (under Share, Present and Study) lets you tap up to 3 verses of a list, from any books, and make one screenshot (*John 3:16; Rom 5:8*); nothing already there moved. While picking verses in a chapter, a verse is now chosen when a finger lifts from a still tap rather than when it touches, so scrolling the chapter no longer picks verses by accident. Tips & Help and the list hint mention them
- **Add to Card is now Add to Screenshot (v62.08)** — the verse card's button, the tray (**📸 Screenshot Verses**, its badge now 📸 and its button **Make Screenshot**) and the toasts no longer use the word *card*, which also names the verse pop-up. The first time a verse is added, a toast says it gathers up to 3 verses from anywhere; the long-press bar shows **📸 2 waiting** when verses are in the tray, and tapping it opens them. Tips & Help and the verse hint mention it
- **Close is easy to find (v62.07)** — the verse card's **✕ Close** now sits at its top right (it stays in view as the card scrolls), where the long-press bar's **✕ Cancel** already is, instead of at the bottom of a long card. A tap on the blank part of the page now puts the long-press bar away, as a tap behind the verse card already closes the card
- **Two more hymn verses (v62.06)** — Psalm 145:10 (“All thy works shall praise thee”) on *Holy, Holy, Holy* and John 20:20 (“he shewed unto them his hands and his side”) on *Crown Him with Many Crowns*, struck in the first review and kept on a second look as close echoes
- **More Scripture behind every hymn (v62.05)** — 1,033 verses that the hymns' words quote or echo were added to 222 of the 224 hymns (*Amazing Grace*: Romans 7:24, Luke 15:24, John 9:25, Titus 2:11–12…), drafted with each hymn line beside the KJV words and reviewed on a review page. Hymns now stand on 856 verses instead of 259, so the verse card's 🎵 fold, a hymn's ✝ doctrines and a doctrine's 🎵 hymns appear far more often. The review sheet is tools/hymns/REVIEW-VERSES.md and tools/hymns/apply-review.js adds its ticked verses
- **Hymns and the study tools lead to one another (v62.04)** — a hymn shows **✝** the doctrines that cite the verses it stands on (*Amazing Grace* → *Grace — Unmerited Favour*), and a doctrine lists **🎵 Hymns on these verses**. A Dictionary word, a Strong's word (by its first KJV rendering) and a Nave topic offer **🎵 “grace” in 55 hymns ›** when hymns sing that word; it opens Search → Hymns on those hymns (whole words only, so *art* does not find *heart*), and Back returns. The Hymns tool's tips mention them
- **A classic map leads on (v62.03)** — under each of the ten atlas maps, **📖 Verses, places & journeys** (shut until opened) lists the passages the map shows (*Exodus 12:37*, *Exodus 14:21–22*…), the 🧭 journeys drawn on it, and the 📍 places those passages name. Each opens its chapter, journey or place page, and the map closes first so Back returns where you were. Every reference is checked against the KJV text by tools/check-app.js. A Hitchcock name's page has **🔤 In Hebrew & Greek**. Tips & Help mentions them
- **People, places and journeys lead to one another (v62.02)** — a person's page and a place's page have a new section, **In the story**, drawn from the verses that name them: the 📅 timeline events among those verses, the 🧭 journeys with a stop in them, and the 📍 places named alongside a person (David: Jerusalem, Hebron, Bethlehem…) or the 👤 people named at a place (Bethel: Jacob, Jeroboam, Joshua…). Each chip opens that page, and Back returns. The name on a person's or a place's page has **🔤 “David” in Hebrew & Greek ›**, which opens Strong's for it. On a journey's map, the stop's name (**📍 Bethel ›**) now opens the place's page. Tips & Help mentions them
- **🧭 When & where on the verse card (v62.01)** — a verse that is the key verse of a timeline event (*The Flood*, Genesis 6:8) or a stop on a journey (*Bethel*, Genesis 28:19) now has a fold, **🧭 When & where**, above the hymns fold: tap a row to see the event on the Timeline or follow the journey on its map, and Back returns to the chapter. It stays shut until opened, and a verse that is neither shows nothing. 275 verses have one (96 events, 182 with journey stops). New **verse-index.json** (~21 KB) from **tools/build-verse-index.js**, so the card never loads the whole timeline and every journey. Tips & Help mentions it
- **A study shared as text keeps its paragraphs apart (v61.08)** — Share as text put each paragraph on its own line with no space between, so in Telegram they ran together. Now a blank line separates paragraphs, verses and lists (a list's points stay together)
- **The Romans Road is readable in Sepia, with more contrast everywhere (v61.09)** — in the Sepia theme the Romans Road card took the dark theme's pale pink text and washed out; it now uses the deep red it used to. Dark and Light have stronger text, numbers and arrows too
- **Readable in every theme (v61.10)** — an audit of Home, the chapter, Search, Plans, Notes and Settings in Dark, Light and Sepia found muted text, gold headings, the 🔥 streak badge and the verse-of-the-day “Enable” button too faint. The muted and gold tones are now darker in Light and Sepia and brighter in Dark, so small print reads clearly everywhere
- **Verse numbers and the popovers are easier to see (v61.11)** — verse numbers were drawn in a border shade (about 2 to 1 against the page in Light and Sepia); they now have their own gold text shade in each theme and are a touch larger. The verse-image maker's labels, search-match highlights, the hymn “📝＋” button and the streak panel's locked milestones (the medal stays faded, the words no longer do) are clearer too. A new check in tools/check-app.js keeps verse numbers, small print and the Romans Road readable in all three themes
- **Sword Drill gives a mastered verse a month's rest (v61.12)** — a verse you had just mastered (three stars and a badge) came back for review the very next day. Now its first review comes a month later, then 2 months, 3 months and 6 months as each review is cleared. Verses already mastered get the same rest, counted from their last review. Tips & Help and the Sword Drill tip say so
- **Verse cards are clearer and signed by the church (v61.13)** — the words are drawn in Crimson Pro (the app's Scripture face) on every phone, and no longer run past the right-hand rule (they were broken into lines in one face and drawn in a wider one). The large church logo no longer sits behind the verse: the foot of the card now carries a small logo beside the church's name, with fbckjv.app/KJVBible centred beneath it, a step quieter than the verse (so the ✝ Logo switch for photos is no longer needed). The corner gems are a little larger, to mark the card's edges. Quote marks are gone, so one verse and a passage look alike. Portrait cards size the verse to fill the space; photo backgrounds are darkest behind the words, and the Night scene's moon keeps to the corner. A card of several verses (the clipboard) follows suit
- **The photo controls show only for a photo you add (v61.14)** — Top / Middle / Bottom, L / C / R and the pinch-to-zoom hint showed on every card, even the colours and the bundled scenes, where they do nothing. They now appear only once you add a photo of your own with 📷
- **Back in Sword Drill steps back one screen at a time (v61.15)** — on a phone, Back from a verse went to the list and the next Back closed the app. Sword Drill put its Back step back from inside the Back press, which Android skips, and a verse had no step of its own. Now opening Sword Drill and opening a verse each add a step, and Back goes verse → list → the page you came from. The ‹ Verses and ✕ Close buttons agree with it. The verse card maker (and the Sword Drill certificate) now closes on Back too, instead of moving the page beneath it
- **Hymn cards (v61.16)** — tap a verse of a hymn (or the refrain), and more if you like, and a bar offers **📸 Card**, **📝＋ Study** and **📤 Share**. The card is made in the same card maker as a verse, with every style, scene and photo: the hymn's title and author at the top, each line of the verse kept as it is sung and centred, the refrain in italic under a small label, and the church's footer. A first-use hint, the Hymns tip and Tips & Help explain it
- **A copied or shared study ends with the study (v61.07)** — the “— KJV Bible · Faith Baptist Church” line is no longer added at the end
- **A copied study pastes into Telegram without Premium (v61.06)** — the study's title and headings were copied as heading styles, which Telegram counts as rich formatting needing Telegram Premium. They are now bold lines (the title in capitals), so Telegram takes the whole study free with its bold and italics; Google Docs and Word show it much the same
- **A study copies with its formatting (v61.05)** — 📋 Copy in the notebook (and Share on a computer) now puts the study on the clipboard with its bold, italics, underline, headings and lists, so it pastes as it looks into Google Docs, Word, Gmail or Telegram on a computer, instead of plain text or Markdown's ** and > marks. Each verse comes plainly: its reference in bold and the words in italics, a passage's verse numbers in bold; a hymn its name and lines. The gold verse card stays in the notebook. Plain-text places still get plain text; Copy as Markdown is unchanged (now described as for Claude or a slide maker)
- **Share on a computer copies instead (v61.04)** — a computer's share menu (Windows) lists only programs installed on it, never Google Drive, Gmail or Docs, so Share there was little use. On a computer, Share on a verse, verses, a study, a My Verses list, Notes, a page or the app now copies the words and link with a note to paste them; phones keep their full share menu. Picture cards and the backup file still use the share menu. Tips & Help says so
- **The select bar stays beside an open notebook (v61.03)** — on a computer or tablet with the notebook open, the bar of buttons for selected verses ran under the notebook, hiding **Study** and **Share**. It now stops at the notebook's edge, as the page does; so do the audio player bar and the Prev / Next buttons
- **A cross-reference opens on its verse (v61.03)** — **Open ↗** on a cross-reference card (Zechariah 14:8 → John 7:38) opened the chapter at the top; it now scrolls to the verse and outlines it. The card also stays beside an open notebook instead of running under it
- **The top of the page shows the chapter (v61.03)** — beside Home it now reads *John 7*, not just *John*, and follows Next / Prev, so in a long chapter you can see where you are
- **A way back to your chapter (v61.03)** — after stepping from a chapter to Search (or Plans, Notes, Home), the only way back was the browser's Back. Now the top left shows **📖 John 7**, the chapter you were reading: tap it to return to the place you left. Tips & Help says so
- **Home puts Scripture first (v61.02)** — under Continue Reading and the Verse of the Day come the Old Testament, the New Testament and the Romans Road, all one large size with the name and a round fold button; Search, Plans, Notes and Sword Drill follow as narrow one-line cards. **Swipe the Verse of the Day** left or right to put it away until tomorrow (Undo appears at the bottom). Tips & Help and the Home hint say so
- **🎧 Listen on the new hymns (v61.01)** — the hymns added in v61 did not yet know which of them are sung in the FBC Hymns app, so only the first 38 offered 🎧 Listen. Now 54 do (*A Mighty Fortress*, *Revive Us Again*, *Open My Eyes, That I May See*, *There Shall Be Showers of Blessing*, *Take the Name of Jesus with You* and more), and a hymn recorded under a shorter title (*Come Thou Fount*, *Pass Me Not, O Gentle Savior*, *Brighten the Corner*) is found too. The Hymns app in turn shows the Scriptures behind these hymns
- **Offline, a script or data file is no longer answered with the app's page (v57)** — when a request failed, the service worker answered everything with the saved app page, so the Firebase and notification scripts (and any data file) could be handed a web page and fail with “Unexpected token <”. Only opening the app falls back to the saved page now
- **No more silent failures when saving or backing up (v56.02)** — a backup that failed (too large, refused, the service busy) or a phone with no room left to save a change used to fail without a word. Now a card at the top says what happened, that the notes are safe on the phone, and offers **Try again**; being offline is not a failure and stays quiet. **Settings → Backup** shows when this phone last backed up (“✅ Backed up today at 9:14”) or what is wrong. A notice comes if the backup nears its size limit
- **Studies are backed up in records of their own (v56.02)** — everything shared one cloud record per restore code, which Firestore limits to 1 MB, so a year of sermon studies could fill it and stop the backup. Each study now has its own record (users/{code}/studies/{id}); the main record keeps an index, and a sync fetches only the studies that changed. Existing studies move over at the next sync. An older copy of the app still works meanwhile (it keeps its studies and they are picked up); if the cloud's rules do not yet allow the new records, the phone keeps the old way and tries again the next day
- **Tips & Help brought up to date (v56.01)** — the verse card's row now lists everything on the card (colour names, cross-references, 🔤 Hebrew / Greek words); *One search looks everywhere* includes the Hebrew & Greek; the two 🔥 rows are one, and say that a chapter reached any way counts toward the streak (v55.18); new rows for the ✍️ Reading Journal; My Verses and Sword Drill name ⚔️ Drill, 📸 Card and 🎤; the Dictionary's tips name its Hebrew & Greek link. New first-use hints for the Hebrew & Greek tool, the reading calendar and badges, and a My Verses list's ↑ ↓ / 📸 Card / ⚔️ Drill; the verse card's hint mentions ✏️ colour names
- **Every chapter you read keeps your streak (v55.18)** — a chapter reached from Search, the Next arrow, a cross-reference or any other link was counted on the calendar once read to the end, but the 🔥 streak only went up when a chapter was opened from the book list, a plan or Home. Now reading any chapter to the end counts for the day, so the calendar and the streak always agree
- **Back retraces every path (v55.17)** — a sweep of 25 journeys through every tool, each walked forward and then backed out step by step, on a phone and on a laptop: reading (books, chapters, Next, the chapter picker, verse cards, parallel passages, cross-references, places, doctrines, the dictionary, Present), Search and its results, Topics, the Concordance, Names, the Timeline, Maps and journeys, Plans and the streak calendar, Notes (My Verses, Highlights, a list presented), Sword Drill, Settings, Tips, the notebook and shared links. Two fixes: **the chapter picker** left a broken step behind, so the first Back after picking a chapter landed nowhere — the picked chapter now takes the picker's place and one Back returns to the chapter it was opened from; and on a phone, **a reference tapped in the notebook** now sets the study aside instead of closing it — Back brings the study back just as it was, and Back again shows the chapter that was under it
- **Back on a laptop: the map and timeline panels stay too, and Back finds the right chapter (v55.16)** — like the notebook, the map and timeline panels beside the page now stay open until ✕: Back steps the page back through what you read from them (after reading two events from the timeline, Back closed the panel and then did nothing for two presses). A journey, which fills the screen, still closes with Back. And the reader's place in the Back history now knows its chapter: reading on with Next after a search and pressing Back twice showed the last chapter read instead of the one you had left
- **The notebook stays open on a laptop (v55.15)** — on a wide screen the Back button closed the notebook. Now the notebook is a panel beside the page, switched on and off only with ✕ or the 📝 at the top (which now also puts it away): Back only moves the page on the left, and tapping a verse, hymn or place in the notebook opens it on the left with the notebook still open. On a phone, where the notebook fills the screen, Back still closes it
- **Maps, places and hymns in a study (v55.14)** — 📝 on a classic map puts **a small picture of the map** in the study, named underneath; tap it for the full map, and it has **a slide of its own, full screen**, when the study is presented (and prints). 📝＋ on a place adds **a place card** (“📍 Bethel — Town or city; today Beitin”) that opens the map at the place. A hymn verse or the refrain now comes in **like a Bible verse**: a gold label (“🎵 Amazing Grace · verse 2”) that opens the hymn, and a slide of its own with the lines as written; Copy as Markdown and Share put the label after the lines. Also: Back now closes a full-screen map opened over the notebook (it closed the notebook and left the map), and a study no longer gets a blank slide from the empty line after an inserted verse. An older copy of the app shows the map's and the place's names as text and a hymn verse as a quote
- **The page moves over for the notebook; a hymn a verse at a time (v55.13)** — on a laptop or a tablet held sideways, the notebook (and the map and timeline panels) covered the right side of every screen but the chapter: a hymn's words, search results, Notes and the header's ⚙ were cut off. Now the whole app — header, page and bottom bar — moves over beside the open panel on every screen, and takes the one-column phone layout while it is open; the wide layout comes back when the panel closes. Hymns: each verse and the refrain has its own **📝＋** to add just that part to the study, and **📝＋ Add to Study** at the top adds only the lines selected (the first verse and refrain when none are)
- **Study Notebook: underline, highlight, spelling and a word count (v55.12)** — **U** underlines and **🖍** highlights the words selected in gold (tap inside a highlight and 🖍 again to take it off); both show when the study is presented. The phone's or computer's own spell checker marks misspelled words as you write, but no longer marks the King James spelling of the verses you add (“doest”, “hath”). The word count sits beside “Saved on this device”. An older copy of the app shows underlined and highlighted words as plain text
- **The timeline beside the chapter on a laptop (v55.11)** — on a laptop or a tablet held sideways, a chapter's **📅 About …** opened the whole Timeline tab in place of the chapter; now it opens the timeline as a side panel, like the map and the notebook, with the chapter's event marked. Tap another event and its chapter opens on the left while the panel stays; read on and the mark follows. It takes the map's place if the map is open, can be widened or narrowed by its edge, and closes with ✕ or Back. On a phone it opens the Timeline tab as before
- **The Verse of the Day opens at the verse (v55.10)** — tapping it on Home opened its chapter at the top; now it scrolls to the verse and marks it in gold for a moment, as any reference does
- **No more going round in circles in Doctrines (v55.09)** — inside a doctrine, “‹ Search” at the top added a new Search page on top of the doctrine, so the phone's Back went back into the doctrine, and “← All Doctrines” went to whatever came before (search results, or the chapter) rather than the list — together they could loop. Now “‹ Search” steps back to the Search page you came from (each history entry in Search knows how far back it is), so Back from there leaves Search; and “All Doctrines” always shows the list — when the doctrine was opened from a search, a verse card or Continue, the list takes its place, so Back still returns to where you were
- **🔎 One search looks everywhere (v55.08)** — above the verses, one box, **In the study tools**, gathers what the whole app has on the search: a well-known passage, a person or place, our **doctrines** (new to search), Nave's topics, the **dictionary** (Webster's as well as the church's notes), **hymns** by title or first line (new — “grace” finds Amazing Grace), **timeline** events, **journeys**, the classic **maps** (all new) and the **concordance**'s count (“hart — 9 verses”). The first four show, “Show more” opens the rest; each opens its page, and Back returns to the results. It replaces the separate cards that stood above the verses
- **🕘 Recent searches in every tool, on every device (v55.07)** — the Dictionary, Topics, Concordance, Names, the map's place finder and Hymns each remember their last eight searches, as the main search does. Tap into an empty box and its recent searches show just under it (the last three under the Home search box); tap one to look it up again, or Clear. A search is kept when it is put to use (Enter, or a result tapped), under the name of what was tapped (“Abigail”, not the “abig” typed). They go with the restore code (`kjv_recent`, in SYNC_KEYS) and two devices' lists are merged, newest first; Clear on one device clears the others. The main search's old list carries over
- **📤 Share a name, place, word or map (v55.06)** — a small **📤 Share** beside **📝＋ Add to Study** on every name, person, place, dictionary word, topic and hymn page, and 📤 in the top bar of a classic map. It opens the phone's share sheet (or copies the link) with a line about it — “👤 Mephibosheth (say it: meh-FIB-oh-sheth) — son of Jonathan (2 Samuel 4:4)” — and a link that opens the app on that very page (`#person=…`, `#place=…`, `#word=…`, `#name=…`, `#topic=…`, `#hymn=…`, `#map=…`); Back from there goes to Home. Tips & Help and the tool tips tell of it
- **🔊 Emerods said right (v55.05)** — v55.04 doubled the last letter of short pieces so a voice would not spell them, but a doubled piece like “emm” was spelled out instead (E-M-uh-rods). Only pieces a voice could take for an abbreviation are changed now, and into real words that sound the same (ock, ick, add, odd); pieces like “em”, “el” and “es” are left as they are, since even read as a letter they sound right. *Emerods* is given to the voice as “emma-rods”
- **🔊 Hear it no longer spells out letters (v55.04)** — a short piece of a sound-it-out spelling could be read as letters: *emerods* came out “M… E… H… rods”, and Antioch's last piece “ok” could be “okay”. The soft middle sounds are now written “uh” as they are said (EM-uh-rodz, BAB-uh-lon, jair-uh-MYE-uh — 52 spellings), and a two-letter piece a voice would spell out is handed to it the way it sounds (ock, idd, emm), while real words like “us” and “in” are left alone
- **A web page for every chapter (v55.03)** — the whole King James Bible as plain, quick web pages, so someone who searches “John 3 KJV” or “Psalm 23 King James” can find us: `kjv/index.html` (the 66 books), a page for each book (`kjv/john.html`) and for each of the 1,189 chapters (`kjv/john-3.html`). Each chapter page has the text with verse numbers, ‹ › to the chapters either side, and **📖 Read John 3 in the app**, which opens the app at that chapter. They follow the theme chosen in the app (or the phone's day / night), and work at phone size. `sitemap.xml` lists all 1,257 addresses for Google. Built from `bible/` by `tools/build-chapters.js`; ⚙ Settings → About links to them, and the app's offline copy leaves them out
- **A gentler first visit, and found on Google (v55.02)** — someone new now sees the Welcome screen and the four-card tour again: the cloud backup made this device's restore code at launch, so the app took a first visit for a returning one, skipped the welcome and showed a What's New list of every update ever made. The first visit is now decided before the code is made. The “Welcome to Home” hint no longer pops up behind the welcome, and the Verse of the Day notification offer (now “Would you like the Verse of the Day sent to you each morning?” — it said notifications needed re-enabling “at our new address”) waits until the second visit. **💡 Something to try** on Home, from the second day: one small card under the Verse of the Day naming one thing not yet used — a reading plan, keeping a verse, Sword Drill, looking something up, listening, a study — with **Not now** (rests it three days) and ✕ (not that one again); it follows the Helpful hints setting. **🔊 Hear it answers sooner**: the phone's voice is woken silently on the tap that opens a name or word (never while the audio Bible plays), and a word no longer waits on an empty cancel. **For search engines**: a description, title, link preview, the app's details for Google (free, works on any device) and `sitemap.xml`. The notification and reminder links, the iPhone home-screen icon and the offline copy now point at the app's own address, fbckjv.app/KJVBible/ (they pointed at fbckjv.app)
- **Hear it said (v55.01)** — **🔊 Hear it** on every name page, person, place and dictionary word: the phone's own voice says it aloud (tap again within a few seconds to hear it slowly); nothing to download or pay for, and it works offline where the phone has a voice. About 660 hard names and 107 old words (shew, divers, victuals, Selah, cherubim…) are written the way they sound under the word, the strong part in capitals — **meh-FIB-oh-sheth** — and the voice is given that spelling so it does not guess; where a phone has no voice, the spelling still shows. On the verse card, a word in *Words in this verse* or a name in *Names in this verse* has it too. Names and words are kept apart (the man Job is said “jobe”, the word job is untouched). The spellings are in `tools/pronounce/`, one per line, built into `pronounce.json` by `tools/build-pronounce.js`. Tips & Help, the Dictionary and Names tips and a first-use hint tell of it
- **Bookmarks, highlights, notes and studies sync item by item (v46.06)** — they used to be sent to the backup as one block each, so the last phone or computer to sync replaced the others' changes (a bookmark added on the phone could disappear when the laptop synced, and Sync Now or a restore could bring back an older copy). Now each bookmark, highlight, note and study remembers when it was last changed or deleted, and every sync merges the two copies item by item: the newer change wins and nothing is lost to an older copy. A restore or Sync Now adds the backup's items to what is already on the device instead of replacing them. Deleting from the Saved screen (and bookmarking several selected verses) now syncs straight away, and an open study shows a newer copy from another device unless you have typed in it since
- **Tips where you need them (v46.05)** — each tool has a small **?** at the top that opens just its tips: the Search tools (Doctrines, Topics, Dictionary, Concordance, Names, Timeline, Maps, Hymns — and it follows the page you open, so a place shows the place tips and Compare Scripture the Treasury tips), the Where map and Journeys, the classic maps, Present, and the Study Notebook (“❓ Notebook tips” at the top of ☰ Studies). A gold dot marks each **?** until you first open it (per device). Every tool's tips are also in Tips & Help under “🧰 Tips for each tool”. Back now closes Tips & Help when it was opened over the notebook or another panel (it closed the panel underneath), and keys pressed while a tips card is open over Present no longer change the slide
- **A tidier header (v46.04)** — the **?** (Tips & Help) and **Share** buttons move from the top bar to the top of **⚙ Settings**: “❓ Tips & Help” and “📤 Share this app (QR code)”, which open exactly as before (Back returns to Settings). The top bar keeps the church name, 📝, 🔥 and ⚙. The welcome screen now says the backup code is in ⚙ Settings → Backup & Restore (it said Tips & Help)
- **Disputed sites, both views (v46.03)** — each disputed site is now its own switch, shared wherever it appears, with the literal reading of the text shown first where the views split between the text and a site fixed by later church tradition: **Red Sea & Sinai** (the Aqaba / Arabian Route first; Elijah's Horeb now moves with mount Sinai, and in that view Kadesh is Petra, Numbers 20:16), **Ur** (Urfa first), **Golgotha & the tomb** (the Garden Tomb first, then the Church of the Holy Sepulchre), **Emmaus** (“threescore furlongs”, el-Qubeibeh, first; Motza and Emmaus Nicopolis), **Bethsaida** (et-Tell or el-Araj) and **Paul's shipwreck** (St Paul's Bay or St Thomas Bay). Place pages for these, and for **Ai** (Khirbet el-Maqatir first), **Sodom & Gomorrah** (Tall el-Hammam first), **where the ark rested** (Mount Ararat, Durupınar, Mount Judi) and **Mount Hor**, show a ⚖️ box: each view, its site, why it is held, “Show this view on the maps” and 🗺️ all of them on one map
- **Study names and other map views (v46.02)** — the study's name in the notebook's top bar is now plainly a box to type in (a dashed line and ✎; Enter or Done finishes), and each study in ☰ Studies has ✏️ Rename — before, the first study's name looked like a plain heading, and only a new study put the cursor in it. Typing a name straight after typing in the study no longer drops the study's last words, and a study is saved the moment the app is put away. Journeys whose sites are disputed now show **both views**, switched on the stop card: the **Exodus** by the **Suez / Peninsula Route** (the Gulf of Suez and Jebel Musa) or the **Aqaba / Arabian Route** (across the Sinai peninsula to Nuweiba on the Gulf of Aqaba, and mount Sinai at Jabal al-Lawz in Midian — Exodus 3:1, Galatians 4:25); **Abraham** from **Ur of Tell el-Muqayyar** in southern Iraq or **Ur of Urfa / Şanlıurfa** (Edessa) near Haran (Genesis 24:4, 10). “Why this view?” gives the reasons; the choice is kept per device
- **Copy as Markdown (v46.01)** — ☰ Studies in the Study Notebook gains **Ⓜ️ Copy as Markdown**: the study with `#` title, `##` headings, `-` and `1.` lists (indented for an outline), **bold** and *italic*, `>` verses followed by their reference, and `---` at each ✂ slide break — the plain-text structure Claude, Google Docs, Word and slide makers read, so a lesson built in the app can be taken anywhere
- **Reading Plans styling restored (v45)** — the plan cards, today's reading card and the day list lost their styles in the June 24 upload (the same one that dropped the Sword Drill styles) and showed as plain text with grey browser buttons; the styles are restored from the June 21 version
- **Clean-up (v41.01)** — red letter is gone for good: anyone who had turned it on before the button was removed still saw some chapters in orange with no way to turn it off; that code is removed (and no longer synced). Also removed code nothing used any more — the old word pop-up, an old backup/import pair, an unused theme toggle and a handful of leftover helpers and styles (about 170 lines). The help text says 96 timeline events; the changelog counts ten classic maps
- **Full verse on the verse card (v38.02)** — long verses were cut off in a 120px box with its own scrollbar (e.g. Genesis 12:8, Psalm 44:22); the whole verse now shows, and the card itself scrolls when it is taller than the screen
- **Sword Drill polish (v38.01)** — a 💡 hint in Full Recall now shows its letters inside the blank, on the line, instead of under a strike-through underline; inside a verse the top-left button reads “‹ Verses” and the ✕ Close (which left the game for Home) is hidden until you're back on the verse list
- **What's New wording (v36.01)** — the v34 *Follow the Thread* item no longer mentions the swipeable tab row that v36 replaced with the Search hub
- **Nine more hymns (v34.01)** — *Softly and Tenderly*, *Jesus Paid It All*, *Whosoever Will*, *Bringing in the Sheaves*, *Jesus Saves*, *Wonderful Words of Life*, *Holy Bible, Book Divine*, *Shall We Gather at the River?* and *Christ the Lord Is Risen Today* — the hymnal now has 98. Seven came from lindsaysperring/GetHymnLyrics (an Adventist hymnal) and were restored to the standard wording (*Jesus Paid It All*: “Jesus died my soul to save, my lips shall still repeat”; *Softly and Tenderly*: all four stanzas)
- **What's New complete (v32.01)** — the pop-up now lists every feature from versions 28–32, newest first, including the church dictionary notes (baptism, the elect, predestination) and the fixed "Download All 66 Books"
- **Church dictionary notes (v31.01)** — new KJV notes for *baptism* and *baptize* (the ordinance: full immersion of one who has believed, in obedience to God — not sprinkling, not infants; Acts 8:36–38, Rom. 6:4), *elect* (those who have entered the election of grace by faith — not persons picked beforehand; Rom. 5:2, 11:5–6, 20, Matt. 24:22), *reprobation* (Rom. 1:24–28, 1 Tim. 4:2) and *predestination* (Rom. 8:29, Eph. 1:5); *election* revised to match. Each sits above Webster's 1828 text, and word forms find their note (*baptized* → baptize)
- **Note references all tappable (v31.01)** — "Rom. 5:2; 11:5–6, 20" now links every reference (the book and chapter carry over), and "S.S." links to the Song of Solomon
- **Faster, steadier loading (v28.01)** — Bible books are now saved on your device the first time they're read, and the rest download quietly in the background (a one-time ~5 MB, skipped when Data Saver is on). Searching and reading no longer re-download books every few minutes, and everything works offline afterward
- **Offline download fixed (v28.01)** — "Download All 66 Books" was skipping all the numbered books (1 Samuel – 3 John) and Song of Solomon, so it always reported a partial download. It now saves all 66
- **Doctrines Back button (v28.01)** — after opening a verse from a doctrine topic, Back returns to that topic where you left off instead of the closed-up Doctrines list; the list also remembers which categories were open and where you were scrolled
- `CH_COUNTS` array corrected — Jude was showing 22 chapters and Revelation was showing `undefined` (1 John was missing its 5-chapter count, shifting all subsequent books)
- Screenshot overlay `display:none` CSS rule restored after being accidentally dropped during a Python edit, fixing the overlay being permanently visible on the page

---

## Technical Notes
- Single HTML file — ~408 KB (up from 316 KB at v1.0)
- Offline Bible cache uses the Cache API (~3MB additional device storage when downloaded)
- All new features remain zero-dependency — no external libraries added

---

*"Thy word is a lamp unto my feet, and a light unto my path." — Psalm 119:105 (KJV)*
