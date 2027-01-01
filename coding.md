---
layout: page
ref: coding
title: Coding
permalink: /coding/
description: Software, scripts and programming tools by Nicolás Vaughan.
---

I write software mostly in [Python](https://www.python.org/): command-line tools, desktop programs with PySide6 (Qt), plugins for KDE Plasma, and a few Android apps in Kotlin. I first make most of these apps in Python, as a prototype, and only then port them to Kotlin. That is why their names begin with “py-” (py-scanner, py-tagger, py-record…), even when the app on the phone is written in Kotlin. Most of my programs grew out of my own work with Latin texts, TEI-XML, PDF documents and music. The code is on [GitHub](https://github.com/{{ site.github_username }}); the languages and tools I work with have [a page of their own]({{ "/coding/tools/" | relative_url }}).

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: a Latin dictionary with morphology</a></h2>
    <p class="project-role">v3.50 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/coding/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="More about py-words: the window of py-words in dark mode, showing the entries of perspicio" loading="lazy"></a>
    <p><b>py-words</b> is a Latin-English-Latin and Latin-Spanish-Latin dictionary written in Python. It started from William Whitaker’s WORDS, but I have redesigned both the code and the data. It now includes Lewis and Short’s English dictionary, the Spanish ones of Echave-Sustaeta and De Miguel, and rare and medieval words from Wiktionary. It analyses inflected Latin words, and whole lines of Latin, into their forms and dictionary entries, with meanings in English or Spanish, and finds the Latin for English or Spanish words. It runs in a window, on the command line, in the terminal or in a web browser, and needs Python 3.13 or later, with PySide6 for the window. It also works in KRunner, the launcher of KDE Plasma, and as an Android app that carries the whole dictionary and needs no Internet connection.</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Try it in your browser</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirror</a>
      <a class="button" href="{{ "/coding/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: annotate, redact, label, impose and OCR PDF documents in one program</a></h2>
    <p class="project-role">v1.65.3 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="on the command line">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/coding/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="More about py-pdftools: py-pdftools in the mode Annotate" loading="lazy"></a>
    <p><b>py-pdftools</b> edits PDF documents: it annotates and redacts them, changes their page labels, headers, footers, watermarks and the order of their pages, imposes them for printing, reads the text of their scanned pages with tesseract, and changes their text and pictures themselves. It brings together, in one window and one command line, seven programs that I wrote before it (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder and pdf2iso). It adds forms, digital signatures, passwords and bookmarks, and it also combines, splits and exports documents. Since version 1.43.0 it also opens PDFs from the web, and a Firefox extension, “Open in py-pdftools”, sends it a PDF link or the PDF shown in a tab. It is in English and Spanish, and is written in Python with PyMuPDF, pikepdf, reportlab and PySide6. It comes as an AppImage for Linux, as Fedora and Debian packages, with an installer for Linux, or from the source with Python 3.14 or later, from which a Flatpak can also be built.</p>
    <p><a class="button button-primary" href="{{ "/coding/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: an abbreviation expander and clipboard history for Linux</a></h2>
    <p class="project-role">v4.13.0 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_en.webp" | relative_url }}" alt="py-abbr on GitHub: the window of py-abbr in dark mode, showing the abbreviations found for today" loading="lazy"></a>
    <p><b>py-abbr</b> expands abbreviations on Linux: type <code>isod</code>, press Enter, and today’s date goes to the clipboard, or, with <code>|paste</code>, is pasted in the window where you were working. It runs in a small search window of its own, opened with a global shortcut in Plasma, GNOME or other desktops, and in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, the launcher of KDE Plasma 6, after a keyword (<code>ex isod</code>); both use the same abbreviations. These are kept in one TOML file, which you edit by hand or in a settings dialog. They can use dates in any format and language, the clipboard, small forms that ask for data, shell commands, and filters applied one after another (case, quotes, unwrapping text copied from PDFs). There are examples for LaTeX, Latin and Spanish, and for fetching BibTeX from a DOI; abbreviations can also be imported from espanso. Abbreviations are found by their names, by words of their descriptions, and by some of their letters typed in order (<code>mcrns</code> finds <code>macrons</code>). The window can show them by group. It also finds emoji by their names, in English or Spanish (<code>emoji star</code>). The window also keeps its own history of the clipboard, with text and pictures. Its entries can be pinned, edited, given a note and searched, and several can be pasted at once. Passwords, very large copies, and whatever is copied in the programs you exclude are never kept. In Plasma it can take the place of Klipper, with Meta+V. Until version 3 it was called krunner-abbr. It is written in Python and needs Python 3.14 or later with dbus-python and PyGObject, and PyQt6 or PySide6 for the window. It comes as a Fedora package (in Copr) or an AppImage, or from the source, from which a Flatpak can also be built.</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> See it on GitHub</a></p>
  </li>
</ul>

<h2 class="project-group">Dictionaries</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">Wiktionary from the terminal or the desktop</p>
    <p class="project-role">v1.21 · <span class="project-tags"><abbr title="on the command line">CLI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="in a window">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Looks up words in the English <a href="https://en.wiktionary.org">Wiktionary</a> without a web browser, and shows the whole entry: etymology, pronunciation, inflection tables, quotations and translations, for the languages you choose.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk in KRunner: type <code>wk</code> and a word.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.6 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>A small Android app for reading Wiktionary on a phone, with the languages you prefer first.</p>
    </div>
    <details>
      <summary>Read more</summary>
    <p><b>py-wk</b> is a Python interface to the <a href="https://en.wiktionary.org">English Wiktionary</a> for looking up words without opening a web browser. It comes as a command-line tool, a full-screen terminal interface and a desktop window, all sharing the same code. It shows the complete entry: definitions, etymology, pronunciation, examples and quotations, usage notes, inflection tables, synonyms, derived and related terms, descendants and translations, for all the languages on the page or only for those you choose (Latin, say, or Latin and Spanish). It can also search page titles and output structured JSON for use in other programs. A word typed without its accents also brings the entries of the same word with them (<code>apostrofo</code> shows the Spanish <i>apóstrofo</i> and the Italian <i>apostrofò</i>). It needs only Python 3.15 or later and its standard library (plus Tkinter for the window), and there is also a self-contained AppImage for Linux.</p>
    <p><b>krunner-py-wk</b> brings <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> to <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a> in KDE Plasma 6: type <code>wk</code> and a word, and its Wiktionary entries appear, one for each part of speech in each language, with the headword line and the first definitions. You can choose the languages in the query itself (<code>wk rosa @la</code> for Latin only), and search for expressions of several words; if a word has no page, similar titles are suggested. Enter opens the entry in py-wk’s window, and other actions copy the full entry or open it on Wiktionary. Lookups wait for a pause in typing and run on a separate thread, so KRunner never hangs, and recent results are cached. A small settings window sets the prefix, the languages and the number of results and definitions shown. It is written in Python and needs Python 3.14 or later, py-wk and the D-Bus bindings for Python, and comes as a Fedora package (in Copr, with py-wk’s) or from the source.</p>
    <p><b>wk: Wiktionary Reader</b> is a small Android app for reading the <a href="https://en.wiktionary.org">English Wiktionary</a>, the Android sibling of <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a>. You type a word in any language, with suggestions from Wiktionary as you type, and it shows the whole entry, with the styles of the site adapted to a phone. Wide tables scroll sideways in their own box, and the sections open and close when you touch their titles. A bar at the top lists the languages of the page: those you prefer come first, and the others are hidden but one touch away. Links to other entries open in the app, in the right language, and other links open in the browser. A word can be looked up from any app, by selecting it and choosing <i>Look up in Wiktionary</i>, or by sharing a text with wk. Pages are kept for a week, so a word seen again opens at once, and the app follows the light or dark mode of the system. The interface is in English and Spanish. It is written in Kotlin with only the Android framework, no other libraries (the release APK is about 80 KB), and needs Android 10 or later.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">The Linux desktop</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Quick Look-style file previews for KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Press Space on a file in Dolphin and a preview appears: images, PDFs, EPUB books, Markdown, code, audio, video, spreadsheets, office documents and fonts. A reworked fork of Mustapha Alioglou’s program.</p>
    <details>
      <summary>Read more</summary>
    <p><b>QuickView</b> is a reworked fork of <a href="https://github.com/MustaphaAlioglou/QuickView">Mustapha Alioglou’s QuickView</a>, a macOS Quick Look-style previewer for KDE Plasma 6. Select a file in Dolphin, press Space, and a floating panel appears with the preview; the arrow keys go through the folder, or through the files you have selected. It previews images, PDFs (with search and a contents sidebar), EPUB books laid out as pages, rendered Markdown, syntax-highlighted source code, HTML, audio and video, archive listings, spreadsheets with their grid, and office documents laid out as pages through LibreOffice. A font opens as specimen pages, with its alphabet, its sizes and a grid of its glyphs, and <b>More info…</b> shows what a system tool (pdfinfo, exiftool, ffprobe or otfinfo) says of the file. PDFs, and Word or ODF text documents, show their comments. A resident daemon makes the panel appear in about 20 ms, and every parser runs in a bubblewrap sandbox with no network or filesystem access. The fork adds support for the Flathub LibreOffice, fixes a bug that could leave the panel hanging, splits the daemon into smaller modules and makes the installer safer. It is written in Python with PySide6 and needs Python 3.15 or later and bubblewrap.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Animated Windows cursors for KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Turns animated Windows cursors, such as the walking dinosaur of the old themes, into animated cursors for KDE Plasma, and puts them into copies of the pointer themes you have.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-ani2xcursor</b> turns animated Windows cursors (<code>.ani</code>) into animated cursors for Linux, in the formats KDE Plasma reads. It began with one cursor, the walking dinosaur of the old Windows themes, but it works with any <code>.ani</code>. For each cursor and each pointer theme it finds (Breeze, Capitaine Cursors, macOS Monterey or any other), it makes a copy of the theme, named after the cursor (“Breeze Dark-dinosaur”). In the copy, the animated cursor replaces the busy cursor and that of a program that is starting; a cursor can also bring a progress cursor of its own. The original themes are not touched. The cursor is written as an Xcursor file, at the three sizes Breeze uses, and as the scalable SVG cursors of Plasma 6 when the theme has them. The frames, their timing and the hotspot come from the <code>.ani</code>, old or new, and pixel art stays sharp at any size. It can install the new themes for Plasma and remove them again, and it touches only the folders it made itself. No <code>.ani</code> comes with it, since most of the old ones belong to Microsoft. It is written in Python with the standard library alone, needs Python 3.14 or later, and comes as a Fedora RPM or from the source.</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">Unwanted mail to the trash, by your own rules</p>
    <p class="project-role">v0.2.4 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Moves unwanted mail to the trash, in a Microsoft 365 (Outlook) mailbox or any IMAP one, following rules you write. It also looks in the junk folder, and every action can be undone.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-antispam</b> moves unwanted mail to the trash, following your own rules. It works on a Microsoft 365 (Outlook) mailbox, through Microsoft Graph, or on any IMAP mailbox (Gmail, Fastmail, Proton Mail Bridge, a university’s own server). It looks in the junk folder as well as the Inbox, so it also catches what the server’s spam filter has already put aside: in Microsoft 365, mail from blocked senders goes only to Junk Email, where inbox rules do not run. It can handle several mailboxes at once, each with its own account, by the same rules. The rules live in one text file and match the sender’s address, domain or name, the subject (by a regular expression), the recipients or any header, alone or combined; other rules protect mail (<code>allow:</code>) or take it out of the junk folder (<code>keep:</code>). Each message is marked as read before it goes to the trash, every action is logged with its rule, and <code>antispam restore</code> undoes it. It can also unsubscribe you from the blocked senders that offer it in one click, show which senders you never read and how often each rule acts, and send a weekly summary to the desktop; a systemd timer runs it every day. It is written in Python with the standard library alone, needs Linux and Python 3.14 or later, and comes as a Fedora RPM or from the source.</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">Lock the keyboard for a while, to clean it</p>
    <p class="project-role">v0.2.3 · <span class="project-tags"><abbr title="in a window">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Locks every keyboard for a while, with a large countdown, so that it can be cleaned; the mouse and the touchpad keep working, on Wayland and on X11.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-lockkeyboard</b> is a small window that locks the keyboard for a while, so that it can be cleaned. While the time runs (30 seconds, unless you choose another time), no key reaches the desktop or any program, and the window shows a large countdown with two buttons: +30 s adds half a minute, and Unlock now gives the keyboard back at once, as closing the window does. It takes the keyboards with the kernel’s <code>EVIOCGRAB</code>, so it works the same on Wayland and on X11. It takes only true keyboards: mice, touchpads, trackpoints, tablets and touch screens are never locked, and <code>--list</code> shows what would be. Only a small helper, written with the standard library alone, runs with the rights of root; installed with a polkit rule, it does not ask for a password. It gives the keyboard back as soon as the window closes or dies, or at its own deadline, so the keyboard cannot stay locked by mistake. The interface is in English and Spanish. It is written in Python with Tkinter, needs Linux and Python 3.14 or later, and comes as a Fedora package (in Copr), a wheel, or from the source.</p>
    </details>
  </li>

  <li class="project" id="krunner-org-roam">
    <h3><a href="https://github.com/{{ site.github_username }}/krunner-org-roam">krunner-org-roam</a></h3>
    <p class="project-tagline">Your org-roam notes, searched from KRunner</p>
    <p class="project-role">v1.1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-org-roam">GitHub</a></p>
    <p>Finds the headlines of your org-roam notes from KRunner, in KDE Plasma 6, and opens them in Emacs at that headline; it can also start a new note.</p>
    <details>
      <summary>Read more</summary>
    <p><b>krunner-org-roam</b> puts the headlines of your <a href="https://www.orgroam.com/">org-roam</a> notes in KRunner, in KDE Plasma 6: type <code>org</code> and some words, and the headlines that contain them appear, with the titles of their notes and their tags; <code>org rosa #latin</code> keeps only what is tagged latin. The search ignores case, accents and apostrophes. It also looks for the words in the headlines above, in the title of the note and in its aliases, and it puts first the exact matches and the notes you open most often. Enter opens the note in Emacs at that headline, unfolded, in the Emacs already running or in a new one. Other actions copy an Org link to the headline, and the last result, or <code>org !new</code> without searching, opens org-roam’s node finder in a new Emacs frame to make a new note, with its title already typed. It reads the list of notes from org-roam’s database (or every <code>.org</code> file of the folder) and the headlines from the files themselves, which it reads again only when they have changed. A small settings app, in Tk, has a trial search and the history. It is written in Python, talks to KRunner over D-Bus, needs Python 3.14 or later, and comes as a Fedora package (in Copr) or from the source.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Paper into PDF</h2>

<ul class="projects project-grid">
  <li class="project" id="py-scanner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-scanner">py-scanner</a></h3>
    <p class="project-tagline">Turns pages into PDF files with the phone’s camera, without an account</p>
    <p class="project-role">v1.4 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-scanner">GitHub</a></p>
    <p>An Android app that turns pages into PDF files with the phone’s camera: it finds the page, straightens it, cleans it up and makes its text searchable, all on the phone.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-scanner</b> turns paper into PDF files with the camera of an Android phone, and does all its work on the phone, with no account and no cloud. Over the camera image it draws the outline of the page, and it takes the picture by itself once the page is still, or when you press the shutter or a volume key. Several pages go into one document, and pictures can also come from the gallery. A small neural network, FairScan’s, tells the paper from what is around it, with the help of OpenCV’s edges and contours when the network is not sure, and you can always move the four corners by hand, with a magnifier. The page is then straightened to its real proportions, the shadows and the tint of the light are removed, and it comes out in colour, grey or black and white, or in a mode for whiteboards. Tesseract reads its text on the phone and puts it in the PDF as an invisible layer, so that it can be searched and copied: English and Spanish come with the app, and 121 other languages can be downloaded when you need them. After the photos you can look at the pages one by one, take them again, crop, turn or delete them, and put them in another order; the fronts and backs of sheets printed on both sides can also be interleaved. A deletion or a change of order can be undone. The PDF (small, for black-and-white pages) or the JPEG images are shared with other apps or saved in any folder. The interface is in English and Spanish. It is written in Kotlin, needs Android 10 or later on an ARM phone, and uses the internet only to download a language; the signed APK is in the releases, and it can also be installed and kept up to date with Obtainium or from my <a href="https://nicolasvaughan.org/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Phone calls</h2>

<ul class="projects project-grid">
  <li class="project" id="soundsource">
    <h3><a href="https://github.com/{{ site.github_username }}/soundsource">soundsource</a></h3>
    <p class="project-tagline">WhatsApp calls in Bluetooth earbuds, with the phone’s own microphone</p>
    <p class="project-role">v0.2 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/soundsource">GitHub</a></p>
    <p>An Android app that chooses the microphone and the output of WhatsApp calls separately: for example, the phone’s own microphone with Bluetooth earbuds.</p>
    <details>
      <summary>Read more</summary>
    <p><b>soundsource</b> chooses which microphone takes your voice in a WhatsApp call, and where you hear the call. On a Pixel 7a, while a call plays through the Bluetooth call link, the phone records with the microphone of the earbuds, even if Android is asked for another. So the app turns off the call link of the earbuds and sends the call sound of WhatsApp, and only that, to their media link, while the phone’s own microphone takes the voice. When it is turned off, or the earbuds disconnect, it undoes both. It can also turn on by itself each time the chosen earbuds connect, even with the app closed. While it is on, normal phone calls do not go through the earbuds. It needs Android 16 or later and Shizuku, which lends it the permissions of <code>adb shell</code>, without root. It records nothing and does not use the internet. It was tried on one phone, a Pixel 7a with Android 17, with one pair of earbuds, and it uses internal functions of Android, which an update may change. It is written in Kotlin; the signed APK is in the releases, and it can also be installed and kept up to date with Obtainium or from my <a href="https://nicolasvaughan.org/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Music</h2>

<p>The programs for music and sound have <a href="{{ "/coding/audio/" | relative_url }}">a page of their own</a>:</p>

<ul class="audio-list">
  <li><a href="{{ "/coding/audio/" | relative_url }}#py-slowdown"><b>py-slowdown</b></a>: plays music slower or faster without changing its pitch</li>
  <li><a href="{{ "/coding/audio/" | relative_url }}#py-tuner"><b>py-tuner</b></a>: an accurate tuner for strings, with a needle and a strobe</li>
  <li><a href="{{ "/coding/audio/" | relative_url }}#py-metronome"><b>py-metronome</b></a>: a metronome with accents, subdivisions and tap tempo</li>
  <li><a href="{{ "/coding/audio/" | relative_url }}#py-record"><b>py-record</b></a>: records music on Android as it comes, with no effects</li>
  <li><a href="{{ "/coding/audio/" | relative_url }}#py-tagger"><b>py-tagger</b></a>: edits the tags of music files on Android, never their sound</li>
</ul>

<h2 class="project-group">TEI, XML and LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">Schematron validation for TEI-XML from the terminal</p>
    <p class="project-role">v2.10 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Checks TEI-XML documents against the Schematron rules of an ODD and reports every violation, however many there are. Its JSON report drives the two editor plugins that follow.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-schematron</b> is a Python script that checks TEI-XML documents against the Schematron rules embedded in an ODD, and runs them with Saxon. The rules can also come from a <code>.sch</code> already extracted, or from a RelaxNG schema generated from an ODD, where Jing ignores them. Unlike oXygen, which silently stops after a hundred errors, it reports every violation, with the count of each rule and, if you ask for it, the line number and <code>xml:id</code> of each element at fault. When the list is limited, it says exactly how many it left out. Its exit code is not zero when there are violations, so it can run in a Makefile or a pre-commit hook. It needs Python 3.14 or later, <code>saxonche</code> and <code>lxml</code>.</p>
    <p>It also finds the schema by itself, from the document’s <code>&lt;?xml-model?&gt;</code> declarations. A companion shell script, <code>py-schematron-all.sh</code>, adds the structural check against RelaxNG with jing and gives one verdict for both. Its JSON report drives the two editor plugins described below, each in a repository of its own: the <a href="#schematron-validator">Schematron Validator</a> extension for VS Code and <a href="#py-schematron-el">py-schematron.el</a> for Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">TEI-XML validation as you type in VS Code</p>
    <p class="project-role">v0.14.0 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron in VS Code: each violation is underlined as you type and listed in the Problems panel, with the RelaxNG errors too if jing is installed.</p>
    <details>
      <summary>Read more</summary>
    <p><b>Schematron Validator</b> is a VS Code extension that brings <a href="#py-schematron">py-schematron</a> into the editor. It checks XML and TEI files against Schematron rules (from a <code>.sch</code>, an ODD, or a RelaxNG schema with embedded rules) as you type, when you open a file and when you save it, unsaved changes included. Each violation is underlined at the element at fault and listed in the Problems panel, with its severity taken from the rule’s <code>role</code>. If the schema is RelaxNG and <a href="https://relaxng.org/jclark/jing.html">jing</a> is installed, the errors of structure are added too, and XML that is not well formed is marked where the broken tag was opened. The schema is found from the document’s <code>&lt;?xml-model?&gt;</code> declaration, or set in the settings. An indicator in the status bar shows whether the file has errors, and there are commands to choose the Python interpreter and to download again a schema that has changed. The script comes with the extension, which needs Python 3.14 or later with <code>saxonche</code> and <code>lxml</code>, and a command installs them.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Install from the Marketplace</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">TEI-XML validation as you type in Emacs, with Flycheck or Flymake</p>
    <p class="project-role">v1.3.0 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron in Emacs, with Flycheck or Flymake: problems underlined as you type, and completion from the RelaxNG schema in nxml-mode.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-schematron.el</b> is an Emacs package that brings <a href="#py-schematron">py-schematron</a> into the editor, with Flycheck when it is installed, or with Flymake, which comes with Emacs. It checks every buffer that has an <code>&lt;?xml-model?&gt;</code> declaration as you type, on opening and on saving; unsaved changes are checked from a private temporary copy, so the file itself is never written. Each problem is underlined, with its message when the cursor is on it and the layer that found it (Schematron, RelaxNG, or XML when the document is not well formed). The mode line shows the counts, and a report command gives the full text report of the file, each line linked to the document. When the schema is RelaxNG, it also checks the structure with <a href="https://relaxng.org/jclark/jing.html">jing</a> and hands the schema, converted with trang, to nxml-mode, so that completion offers the elements and attributes that the schema allows at the cursor. Since a schema’s rules can read files and fetch URLs, it only checks documents listed in Emacs’s <code>trusted-content</code>. It needs Emacs 31 or later and Python 3.14 or later with <code>saxonche</code> and <code>lxml</code>, which <code>M-x py-schematron-setup</code> installs; jing and trang are optional.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">RELAX NG schemas from TEI ODDs, from the command line</p>
    <p class="project-role">v1.6 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Makes the RELAX NG schema of a TEI ODD from the command line, with the same two TEI transformations that oXygen runs, and says whether the schema really changed.</p>
    <details>
      <summary>Read more</summary>
    <p><b>ODD2RNG</b> turns a TEI ODD into its RELAX NG schema without opening oXygen. It runs the same two transformations of the TEI Stylesheets, with the same parameters, as oXygen’s <i>TEI ODD to RELAX NG XML</i> scenario, so the schema it writes is identical to oXygen’s except for the generation date in its header comment (compared on the ODD of the SMTrad project). By default it writes <code>out/NAME.rng</code> next to the ODD, as oXygen does, and replaces the old schema only once the new one is complete, so an editor or a validator never reads it half-written. Its last line says whether the schema is new, changed, or unchanged apart from the date, and hence whether there is anything to commit. The TEI Stylesheets and the TEI source (<code>p5subset.xml</code>) can come from a clone of the TEI repository or from inside oXygen; their locations are kept in a configuration file, and an installer puts the command on the PATH. It needs Python 3.14 or later with <code>saxonche</code>.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">The code templates of Oxygen XML Editor in Emacs, and back</p>
    <p class="project-role">v0.1.8 · <span class="project-tags"><abbr title="on the command line">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Converts the code templates of Oxygen XML Editor into Tempel templates for Emacs, and back. An Emacs package makes them behave as they did in Oxygen.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-oxytempel</b> takes the code templates exported from Oxygen XML Editor and turns them into templates for <a href="https://github.com/minad/tempel">Tempel</a>, a template package for Emacs. It also goes the other way, from Tempel files to a file that Oxygen can import, so you can take to Oxygen the templates you wrote by hand in Emacs. Oxygen’s 309 stock templates are left out, so that only your own are converted. An Emacs package that comes with it makes the converted templates behave as they did in Oxygen: they wrap the selection, <code>${id}</code> gives a new id, <code>${ask(...)}</code> asks in the minibuffer, <code>${xpath_eval(...)}</code> is computed on the document with Saxon, the cursor ends where <code>${caret}</code> was, and templates with a shortcut get a key. Since version 0.1.3 the package also adds an Oxygen menu and a table of the templates of each buffer, imports them from Oxygen’s settings and binds their keys at once. The program comes with a user manual in English and Spanish and, since 0.1.5, with a tutorial with pictures that goes through a small TEI document step by step. Since 0.1.6, <code>C-c C-y #</code> lists every <code>xml:id</code> of the document and inserts the one chosen, with only the witnesses inside <code>wit</code>, as Oxygen does. It needs Python 3.14 or later and Emacs 29.1 or later with Tempel, and <code>saxonche</code> only for the XPath templates; it comes as a Fedora package or from the source.</p>
    <p>The Emacs package, <code>oxytempel.el</code>, works with nxml-mode: its minor mode, <code>oxytempel-mode</code>, is turned on with the first XML file you open, and adds the converted templates to Tempel’s <code>tempel-path</code>, so they are inserted with <code>tempel-complete</code>, <code>tempel-expand</code> or <code>tempel-insert</code>, like any other Tempel template; to wrap text, select it first. The Oxygen shortcuts are bound under <code>C-c C-y</code> (the prefix is an option). The XPath templates are evaluated by calling <code>oxytempel.py</code>, which the package finds beside it. With <a href="https://github.com/radian-software/straight.el">straight.el</a>, this form installs it from the repository, together with Tempel, and needs nothing else:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="zotero-cite">
    <h3><a href="https://github.com/{{ site.github_username }}/zotero-cite">zotero-cite</a></h3>
    <p class="project-tagline">Zotero citations in Emacs, for LaTeX, Org, Markdown and TEI XML</p>
    <p class="project-role">v0.2.6 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/zotero-cite">GitHub</a></p>
    <p>Searches your Zotero libraries from Emacs as you type, and inserts the citation in the syntax of the document: LaTeX, Org, Markdown or TEI XML.</p>
    <details>
      <summary>Read more</summary>
    <p><b>zotero-cite</b> is an Emacs package that searches your Zotero libraries from the minibuffer as you type. You can search by any words of the author, the title or the year, in any order and without accents, or by the citation key. It inserts the citation in the syntax of the document: LaTeX (biblatex or natbib), Org, Markdown (Pandoc) or TEI XML. Then it asks for the pages: <code>12-15</code> becomes <code>[12--15]</code> in LaTeX and <code>pp. 12-15</code> in Org and Markdown. If there is already a citation at the cursor, the new work is added to it. It also edits and removes citations, completes the keys inside a citation, inserts formatted references and whole bibliographies in a CSL style (in TEI, a <code>&lt;listBibl&gt;</code> whose entries the citations point to), brings the works cited into the document’s <code>.bib</code> file, and opens their PDFs in Zotero or in Emacs. Templates for <a href="https://github.com/minad/tempel">Tempel</a>, if it is installed, can cite too: there are ready ones for citations in the text, footnotes and quotations. It talks only to Zotero, on the same computer, and never changes your libraries. A manual and a two-page cheatsheet, in English and Spanish, come with it. It needs Emacs 31.1 or later, with no other package, and Zotero with the Better BibTeX add-on, which gives each work its key.</p>
    </details>
  </li>
  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">SVG drawings as clean TikZ code for LaTeX, and back</p>
    <p class="project-role">v0.5.3 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Converts SVG drawings into TikZ code that reads as if written by hand: rectangles, circles, arcs and nodes instead of Bézier curves, with named styles. It also turns TikZ into SVG, and has a window that shows both drawings side by side.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-svg2tikz</b> converts SVG drawings into TikZ code for LaTeX, and tries to write the code that a person would write by hand. A rectangle becomes a <code>rectangle</code>, a circle a <code>circle</code>, an arc an <code>arc</code>, and text a <code>\node</code>, even when the SVG draws them as plain paths (as Inkscape does with circles). Options that repeat become styles, named after their CSS class when they have one. It reads fills, strokes, dashes and opacities from attributes and from CSS style sheets, gives colours their xcolor or CSS names, turns gradients into PGF shadings, arrow heads into arrows.meta tips, clip paths into scopes with <code>\clip</code>, elements shown more than once into <code>pic</code>s, and images into <code>\includegraphics</code>. Text keeps its anchor, size, family, bold, italics and colour, with LaTeX’s special characters escaped and <code>$...$</code> kept as mathematics. Five levels of simplification make the code shorter at the cost of a small difference in the drawing, and <code>--check</code> compiles the result with LuaLaTeX. It goes the other way too: TikZ code is compiled by LaTeX and written as SVG by dvisvgm. It is a command-line program, with a window (<code>py-svg2tikz-gui</code>) that shows the SVG and its TikZ side by side, converts again whenever a setting changes, and follows an SVG as Inkscape saves it. It has a manual in English and Spanish, and can also be used from Python. It is written in Python with the standard library alone (fontTools only to draw text as outlines, PySide6 for the window), and comes as a Fedora package (in Copr), as a wheel, or from the source with Python 3.14 or later.</p>
    </details>
  </li>
</ul>

## Other software


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
