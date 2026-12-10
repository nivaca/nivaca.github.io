---
layout: page
ref: coding
title: Coding
permalink: /coding/
description: Software, scripts and programming tools by Nicolás Vaughan.
---

I write software mostly in [Python](https://www.python.org/): command-line tools, desktop programs with PySide6 (Qt), plugins for KDE Plasma, and a few Android apps in Kotlin. Most of it grew out of my own work with Latin texts, TEI-XML, PDF documents and music. The code is on [GitHub](https://github.com/{{ site.github_username }}); the languages and tools I work with have [a page of their own]({{ "/coding/tools/" | relative_url }}).

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: a Latin dictionary with morphology</a></h2>
    <p class="project-role">v3.41 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/coding/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="The window of py-words in dark mode, showing the entries of perspicio" loading="lazy"></a>
    <p><b>py-words</b> is a Latin-English-Latin and Latin-Spanish-Latin dictionary written in Python. It started from William Whitaker's WORDS, but both code and data have been redesigned, and it now includes Lewis and Short's English dictionary and the Spanish ones of Echave-Sustaeta and De Miguel. It analyses inflected Latin words, and whole lines of Latin, into their forms and dictionary entries, with meanings in English or Spanish, and finds the Latin for English or Spanish words. It runs in a window, on the command line, in the terminal or in a web browser, and needs Python 3.13 or later, with PySide6 for the window. It also works in KRunner, the launcher of KDE Plasma, and as an Android app that carries the whole dictionary and needs no Internet connection.</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Try it in your browser</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirror</a>
      <a class="button" href="{{ "/coding/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: annotate, redact, label, impose and OCR PDF documents in one program</a></h2>
    <p class="project-role">v1.52.0 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="on the command line">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/coding/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in the mode Annotate" loading="lazy"></a>
    <p><b>py-pdftools</b> edits PDF documents: it annotates and redacts them, changes their page labels, headers, footers, watermarks and the order of their pages, imposes them for printing, reads the text of their scanned pages with tesseract, and changes their text and pictures themselves. It brings together, in one window and one command line, seven programs I wrote before it (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder and pdf2iso), and adds forms, digital signatures, passwords, bookmarks, and the combining, splitting and exporting of documents. From version 1.43.0 it also opens PDFs from the web, and a Firefox extension, “Open in py-pdftools”, sends it a PDF link or the PDF shown in a tab. It is in English and Spanish, and is written in Python with PyMuPDF, pikepdf, reportlab and PySide6; it comes as an AppImage or a Flatpak for Linux, as Fedora and Debian packages, with an installer for Linux, or from the source with Python 3.14 or later.</p>
    <p><a class="button button-primary" href="{{ "/coding/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Main project</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: an abbreviation expander and clipboard history for Linux</a></h2>
    <p class="project-role">v4.8.1 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_en.webp" | relative_url }}" alt="The window of py-abbr in dark mode, showing the abbreviations found for today" loading="lazy"></a>
    <p><b>py-abbr</b> expands abbreviations on Linux: type <code>isod</code>, press Enter, and today's date goes to the clipboard, or, with <code>|paste</code>, is pasted in the window where you were working. It runs in a small search window of its own, opened with a global shortcut in Plasma, GNOME or other desktops, and in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, the launcher of KDE Plasma 6, after a keyword (<code>ex isod</code>); both use the same abbreviations. These live in one TOML file, edited by hand or in a settings dialog, and can use dates in any format and language, the clipboard, small forms that ask for data, shell commands and chainable filters (case, quotes, unwrapping text copied from PDFs), with examples for LaTeX, Latin and Spanish and for fetching BibTeX from a DOI; abbreviations can also be imported from espanso. Abbreviations are found by their names, by words of their descriptions, and by letters typed in order with others between them (<code>mcrns</code> finds <code>macrons</code>), and the window can show them by group. It also finds emoji by their names, in English or Spanish (<code>emoji star</code>). The window also keeps its own history of the clipboard, with text and pictures: entries can be pinned, edited, given a note, searched and pasted several at once, while passwords, what is copied in programs one excludes and big copies are never kept; in Plasma it can take the place of Klipper, with Meta+V. Until version 3 it was called krunner-abbr. It is written in Python and needs Python 3.14 or later with dbus-python and PyGObject, and PyQt6 or PySide6 for the window; it comes as a Fedora package (in Copr), an AppImage or a Flatpak, or from the source.</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> See it on GitHub</a></p>
  </li>
</ul>

<h2 class="project-group">Dictionaries</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">Wiktionary from the terminal or the desktop</p>
    <p class="project-role">v1.20 · <span class="project-tags"><abbr title="on the command line">CLI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="in a window">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Looks up words in the English <a href="https://en.wiktionary.org">Wiktionary</a> without a web browser, and shows the whole entry: etymology, pronunciation, inflection tables, quotations and translations, for the languages you choose.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.2 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk in KRunner: type <code>wk</code> and a word.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.5 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>A small Android app for reading Wiktionary on a phone, with the languages you prefer first.</p>
    </div>
    <details>
      <summary>Read more</summary>
    <p><b>py-wk</b> is a Python interface to the <a href="https://en.wiktionary.org">English Wiktionary</a> for looking up words without opening a web browser. It comes as a command-line tool, a full-screen terminal interface and a desktop window, all sharing the same code. It shows the complete entry, not only the definitions: etymology, pronunciation, examples and quotations, usage notes, inflection tables, synonyms, derived and related terms, descendants and translations, for all the languages on the page or only those you choose (only Latin, say, or Latin and Spanish). It can also search page titles and output structured JSON for use in other programs. A word typed without its accents brings also the entries of the same word with them (<code>apostrofo</code> shows the Spanish <i>apóstrofo</i> and the Italian <i>apostrofò</i>). It needs only Python 3.15 or later and its standard library (plus Tkinter for the window), and there is also a self-contained AppImage for Linux.</p>
    <p><b>krunner-py-wk</b> brings <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> to <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a> in KDE Plasma 6: type <code>wk</code> and a word, and its Wiktionary entries appear, one for each part of speech in each language, with the headword line and the first definitions. Languages can be chosen in the query itself (<code>wk rosa @la</code> for Latin only), expressions of several words work, and a word without a page suggests similar titles. Enter opens the entry in py-wk's window, and other actions copy the full entry or open it on Wiktionary. Lookups wait for a pause in typing and run on a separate thread, so KRunner never hangs, and recent results are cached. A small settings window sets the prefix, the languages and the number of results and definitions shown. It is written in Python and needs Python 3.14 or later, py-wk and the D-Bus bindings for Python, and comes as a Fedora package (in Copr, with py-wk's) or from the source.</p>
    <p><b>wk: Wiktionary Reader</b> is a small Android app for reading the <a href="https://en.wiktionary.org">English Wiktionary</a>, the Android sibling of <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a>. You type a word in any language, with suggestions from Wiktionary as you type, and it shows the whole entry, with the styles of the site adapted to a phone: wide tables scroll sideways in their own box, the titles of the sections open and close at a touch, and a bar at the top lists the languages of the page, those you prefer first and the others hidden but one touch away. Links to other entries open in the app, in the right language, and other links open in the browser. A word can be looked up from any app, by selecting it and choosing <i>Look up in Wiktionary</i>, or by sharing a text with wk. Pages are kept for a week, so a word seen again opens at once, and the app follows the light or dark mode of the system. The interface is in English and Spanish. It is written in Kotlin with only the Android framework, no other libraries (the release APK is about 80 KB), and needs Android 10 or later.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">The Linux desktop</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Quick Look-style file previews for KDE Plasma</p>
    <p class="project-role">v1.2.1 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Press Space on a file in Dolphin and a preview appears: images, PDFs, EPUB books, Markdown, code, audio, video, spreadsheets and office documents. A reworked fork of Mustapha Alioglou's program.</p>
    <details>
      <summary>Read more</summary>
    <p><b>QuickView</b> is a reworked fork of <a href="https://github.com/MustaphaAlioglou/QuickView">Mustapha Alioglou's QuickView</a>, a macOS Quick Look-style previewer for KDE Plasma 6: select a file in Dolphin, press Space, and a floating preview panel appears; arrow keys walk the folder or page through a multi-file selection. It previews images, PDFs (with search and a contents sidebar), EPUB books laid out as pages, rendered Markdown, syntax-highlighted source code, HTML, audio and video, archive listings, spreadsheets as real grids, and office documents laid out as pages through LibreOffice. PDFs, and Word or ODF text documents, show their comments. A resident daemon makes the panel appear in about 20 ms, and every parser runs in a bubblewrap sandbox with no network or filesystem access. The fork adds support for the Flathub LibreOffice, fixes a bug that could leave the panel hanging, splits the daemon into smaller modules and hardens the installer. It is written in Python with PySide6 and needs Python 3.15 or later and bubblewrap.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Animated Windows cursors for KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Turns animated Windows cursors, such as the walking dinosaur of the old Windows themes, into animated cursors for KDE Plasma, and puts them into copies of the pointer themes you have.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-ani2xcursor</b> turns animated Windows cursors (<code>.ani</code>) into animated cursors for Linux, in the formats KDE Plasma reads. It began with one cursor, the walking dinosaur of the old Windows themes, but it works with any <code>.ani</code>. For each cursor and each pointer theme it finds (Breeze, Capitaine Cursors, macOS Monterey or any other), it makes a copy of the theme, named after the cursor (“Breeze Dark-dinosaur”), in which the busy cursor and the cursor of a program that is starting become the animated one; a cursor can also bring a progress cursor of its own. The original themes are not touched. The cursor is written as an Xcursor file, at the three sizes Breeze uses, and as the scalable SVG cursors of Plasma 6 when the theme has them; the frames, their timing and the hotspot come from the <code>.ani</code>, old or new, and pixel art stays sharp at any size. It can install the new themes for Plasma and remove them again, and it touches no folder but those it made itself. No <code>.ani</code> comes with it, since most of the old ones belong to Microsoft. It is written in Python with nothing but the standard library, needs Python 3.14 or later, and comes as a Fedora RPM or from the source.</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">Unwanted mail to the trash, by rules of your own</p>
    <p class="project-role">v0.2.4 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Moves unwanted mail to the trash, in a Microsoft 365 (Outlook) mailbox or any IMAP one, following rules you write. It also looks in the junk folder, and every action can be undone.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-antispam</b> moves unwanted mail to the trash, following rules of your own. It works on a Microsoft 365 (Outlook) mailbox, through Microsoft Graph, or on any IMAP mailbox (Gmail, Fastmail, Proton Mail Bridge, a university's own server), and it looks at the junk folder as well as the Inbox, so it also catches what the server's spam filter already put aside: in Microsoft 365, mail from blocked senders only goes to Junk Email, and inbox rules do not run there. Several mailboxes can be handled at once, each its own account, with the same rules. The rules live in one text file and match the sender's address, domain or name, the subject (by a regular expression), the recipients or any header, alone or combined; other rules protect mail (<code>allow:</code>) or take it out of the junk folder (<code>keep:</code>). Each message is marked as read before it goes to the trash, every action is logged with its rule, and <code>antispam restore</code> undoes it. It can also unsubscribe from the blocked senders that offer one-click unsubscribe, show the senders you never read and how often each rule acts, and send a weekly summary to the desktop; a systemd timer runs it every day. It is written in Python with nothing but the standard library, needs Linux and Python 3.14 or later, and comes as a Fedora RPM or from the source.</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">Lock the keyboard for a while, to clean it</p>
    <p class="project-role">v0.2.2 · <span class="project-tags"><abbr title="in a window">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Locks every keyboard for a while, with a large countdown, so that it can be cleaned; the mouse and the touchpad keep working, on Wayland and on X11.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-lockkeyboard</b> is a small window that locks the keyboard for a while, so that it can be cleaned. While the time runs (30 seconds unless one chooses other), no key reaches the desktop or any program, and the window shows a large countdown with two buttons: +30 s adds another lap of time, and Unlock now gives the keyboard back at once, as closing the window does. It takes the keyboards with the kernel's <code>EVIOCGRAB</code>, so it works the same on Wayland and on X11, and it takes only true keyboards: mice, touchpads, trackpoints, tablets and touch screens are never locked, and <code>--list</code> shows what would be. Only a small helper, with nothing but the standard library, runs with the rights of root; installed with a polkit rule, it locks without asking for a password, and it gives the keyboard back as soon as the window closes or dies, or at its own deadline, so the keyboard can't stay locked by mistake. The interface is in English and Spanish. It is written in Python with Tkinter, needs Linux and Python 3.14 or later, and comes as a Fedora package (in Copr), a wheel, or from the source.</p>
    </details>
  </li>

  <li class="project" id="krunner-org-roam">
    <h3><a href="https://github.com/{{ site.github_username }}/krunner-org-roam">krunner-org-roam</a></h3>
    <p class="project-tagline">Your org-roam notes, searched from KRunner</p>
    <p class="project-role">v1.1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-org-roam">GitHub</a></p>
    <p>Finds the headlines of your org-roam notes from KRunner, in KDE Plasma 6, and opens them in Emacs at that headline; it can also start a new note.</p>
    <details>
      <summary>Read more</summary>
    <p><b>krunner-org-roam</b> puts the headlines of one's <a href="https://www.orgroam.com/">org-roam</a> notes in KRunner, in KDE Plasma 6: type <code>org</code> and some words, and the headlines that have them appear, with the titles of their notes and their tags; <code>org rosa #latin</code> keeps only what is tagged latin. The search ignores case, accents and apostrophes, finds a word also in the headlines above or in the note's title, searches the aliases too, and puts first the exact matches and the notes opened most often. Enter opens the note in Emacs at that headline, unfolded, in the Emacs already running or in a new one; other actions copy an Org link to the headline, and the last result, or <code>org !new</code> without searching, opens org-roam's node finder in a new Emacs frame to make a new note, with its title already typed. It reads the list of notes from org-roam's database (or every <code>.org</code> file of the folder) and the headlines from the files themselves, and reads a file again only when it has changed; a small settings app, in Tk, has a trial search and the history. It is written in Python, talks to KRunner over D-Bus, needs Python 3.14 or later, and comes as a Fedora package (in Copr) or from the source.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Music</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">Play music slower or faster without changing its pitch</p>
    <p class="project-role">v2.3.1 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Plays music slower or faster without changing its pitch, for practising a piece and learning it by ear. It has loops, finds the note of a passage, counts in, opens the audio of YouTube videos (also from Firefox, with an extension of its own), and has an Android version that opens the same files.</p>
    <p><a class="button button-primary" href="{{ "/coding/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">An accurate tuner for strings, with a needle and a strobe</p>
    <p class="project-role">v0.7.0 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>A tuner for guitar, bass, double bass and violin, or chromatic, with a needle and a strobe. It finds the fundamental from all the harmonics, so even a low string heard through a small microphone tunes well.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-tuner</b> is a tuner for guitar, bass, double bass and violin, with a chromatic mode for any other instrument. It shows a needle with the in-tune zone in green, a strobe of three bands, or both, and it runs in a window, in a full-screen terminal or as a single line on the command line. It finds the fundamental from all the harmonics of the string, with their inharmonicity, so it reads a low string well even when a small microphone hardly picks up its fundamental; on a steady string the reading stays within about a tenth of a cent, even with some noise. It knows the usual tunings and others (Drop D, DADGAD and the open tunings, the five- and six-string bass, the solo tuning of the double bass, two scordature of the violin), takes tunings of one's own, and compares against the nearest string or a locked one. The reference A goes from 380 to 480 Hz in tenths of a hertz, and the notes can be named in English, Latin (Do Re Mi) or German (with H and B). It can also measure a WAV recording note by note, and sound a tuning fork, a note that goes on until it is stopped. It is in English and Spanish, and is written in Python with PySide6, NumPy and sounddevice; it comes as an AppImage, as a Fedora package (also in Copr), as a wheel, or from the source with Python 3.14 or later.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">A metronome with accents, subdivisions and tap tempo</p>
    <p class="project-role">v0.1.3 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>A metronome with accents, subdivisions, seven sounds and tap tempo. Each click falls on its exact sample, and an animation shows the beat.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome for Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>The same metronome on the phone; it keeps playing with the screen off.</p>
    </div>
    <details>
      <summary>Read more</summary>
    <p><b>py-metronome</b> is a metronome that runs in a window, in a full-screen terminal or as a single line on the command line. The tempo goes from 20 to 300 BPM, set with a slider or the keys or tapped with the beat, and its Italian marking (Largo, Andante, Allegro…) is shown beside it; a bar has from 1 to 16 beats, the first one accented or not, and the beat can be divided into eighths, triplets or sixteenths, with a softer click of their own. It has seven sounds (wood, woodblock, cowbell, claves, hi-hat, beep and click) and a boost for playing over a loud instrument. Each click falls on its exact sample, so that no rounding error piles up at any tempo, and the beat is shown when it is heard, the delay of the sound card taken into account; every change is heard from the next click, without stopping. An animation arrives with each beat: a pendulum, a bouncing ball, a sweep, a ring that fills through the bar, a flash or a conductor's beat pattern. A very faint noise between the clicks keeps Bluetooth headphones from falling silent, and the clicks can also be written to a WAV file. It is in English and Spanish, and is written in Python with PySide6, NumPy and sounddevice; it comes as an AppImage, a Fedora package (also in Copr), a Debian package, a wheel, or from the source with Python 3.14 or later.</p>
    <p><b>py-metronome for Android</b> is the Android version of <a href="#py-metronome">py-metronome</a>, with the same clicks written again in Kotlin and the same settings. Each click is placed at its exact sample in the sound that goes to the speaker, not timed by a clock the phone may wake late, so the tempo does not drift at any speed from 20 to 300 BPM; and the beat is shown when it leaves the speaker, also through Bluetooth headphones, which delay the sound by a fraction of a second. The tempo is set with − and +, a slider, by typing it or by tapping with the beat (the median of the last taps, so one uneven tap does not move it). It has from 1 to 16 beats in a bar, the first accented or not, eighths, triplets or sixteenths, the seven sounds of the desktop program, a volume boost, and one animation: the pendulum of a mechanical metronome, a bouncing ball, a sweep, a ring that fills through the bar, a flash or a conductor's pattern. It keeps playing with the screen off or the app left, with a notification that shows the tempo and has a Stop button, and it stops when the headphones are disconnected; with a keyboard, the keys are those of the desktop. It asks only to show that notification, and does not use the internet. It needs Android 10 or later; the signed APK is in the releases, and the app can also be installed, and kept up to date, with Obtainium or from my <a href="https://nivaca.codeberg.page/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>

  <li class="project" id="py-record">
    <h3><a href="https://github.com/{{ site.github_username }}/py-record">py-record</a></h3>
    <p class="project-tagline">Recording music on Android as it comes, with no effects</p>
    <p class="project-role">v1.0 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-record">GitHub</a></p>
    <p>An Android app that records music from the phone's microphone, or from one plugged in, in WAV or lossless FLAC, with no automatic gain, no effects and no compression.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-record</b> records music on Android as it reaches the microphone. Most recording apps take what the phone gives a call: a gain that rides the level up and down, noise suppression, sometimes a limiter. py-record asks Android for the unprocessed input, turns off any effect still on, and writes the samples without touching them; under the meters it says what Android really does, with the input in use, its own format, any effect, and a warning if Android converts the sample rate. It writes WAV (16-bit, 24-bit or 32-bit float, RF64 past 4 GB) or lossless FLAC, with an encoder of its own, and offers only the sample rates and channels that the chosen input takes: the phone's microphone, a USB microphone or audio interface, a headset. Five presets go from HQ music to LQ voice. The level meters, in dBFS, mark the peak and show CLIP in red when a sample reaches full scale. A touch starts recording, and stopping asks to hold the button, so that a take is not cut by a touch in the wrong place; it keeps recording with the screen off, and a recording cut short by a failure is mended the next time the app opens. A list of the recordings plays, renames, shares and deletes them. It is in English and Spanish, written in Kotlin with no other library, does not use the internet, and needs Android 10 or later; the signed APK is in the releases, and the app can also be installed, and kept up to date, with Obtainium or from my <a href="https://nivaca.codeberg.page/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">TEI, XML and LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">Schematron validation for TEI-XML from the terminal</p>
    <p class="project-role">v2.9 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Checks TEI-XML documents against the Schematron rules of an ODD and reports every violation, not only the first hundred. Its JSON report drives the two editor plugins that follow.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-schematron</b> is a Python script that checks TEI-XML documents against the Schematron rules embedded in an ODD (or in an already-extracted <code>.sch</code>, or harvested from an ODD-generated RelaxNG schema, the rules Jing ignores), running them with Saxon. Unlike oXygen, which silently stops after a hundred errors, it reports every violation, with counts per rule and, if asked, the line number and <code>xml:id</code> of each offender, and says exactly how many it left out when the listing is capped. It returns a non-zero exit code on violations, so it can run in a Makefile or a pre-commit hook. It needs Python 3.15 or later, <code>saxonche</code> and <code>lxml</code>.</p>
    <p>It also finds the schema on its own from the document's <code>&lt;?xml-model?&gt;</code> declarations, and a companion shell script, <code>py-schematron-all.sh</code>, adds the structural check against RelaxNG with jing and gives one verdict for both. Its JSON report drives the two editor plugins described below, each in a repository of its own: the <a href="#schematron-validator">Schematron Validator</a> extension for VS Code and [py-schematron.el](#py-schematron-el) for Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">TEI-XML validation as you type in VS Code</p>
    <p class="project-role">v0.13.1 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron in VS Code: each violation is underlined as you type and listed in the Problems panel, with the RelaxNG errors too if jing is installed.</p>
    <details>
      <summary>Read more</summary>
    <p><b>Schematron Validator</b> is a VS Code extension that brings <a href="#py-schematron">py-schematron</a> into the editor. It checks XML and TEI files against Schematron rules (from a <code>.sch</code>, an ODD, or a RelaxNG schema with embedded rules) as you type, on open and on save, unsaved edits included. Each violation is underlined on the offending element and listed in the Problems panel, with its severity taken from the rule's <code>role</code>. If the schema is RelaxNG and <a href="https://relaxng.org/jclark/jing.html">jing</a> is installed, structural errors are added too, and badly formed XML is flagged where the broken tag was opened. The schema is found from the document's <code>&lt;?xml-model?&gt;</code> declaration or set in the settings; a status-bar indicator shows whether the file is clean, and commands let you pick the Python interpreter or re-download a schema that changed upstream. The script comes bundled; the extension needs Python 3.15 or later with <code>saxonche</code> and <code>lxml</code>, and a command installs them.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Install from the Marketplace</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">TEI-XML validation as you type in Emacs, with Flycheck or Flymake</p>
    <p class="project-role">v1.1.2 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron in Emacs, with Flycheck or Flymake: problems underlined as you type, and completion from the RelaxNG schema in nxml-mode.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-schematron.el</b> is an Emacs package that brings <a href="#py-schematron">py-schematron</a> into the editor, with Flycheck when it is installed, or with Flymake, which comes with Emacs. It checks every buffer that has an <code>&lt;?xml-model?&gt;</code> declaration as you type, on opening and on saving; unsaved changes are checked from a private temporary copy, so the file itself is never written. Each problem is underlined, with its message when the cursor is on it and the layer that found it (Schematron, RelaxNG, or XML when the document is not well formed), and the mode line shows the counts; a report command gives the full text report of the file, each line linked to the document. When the schema is RelaxNG, it also checks the structure with <a href="https://relaxng.org/jclark/jing.html">jing</a> and hands the schema, converted with trang, to nxml-mode, so that completion offers the elements and attributes the schema allows where the cursor is. Since a schema's rules can read files and fetch URLs, it only checks documents listed in Emacs's <code>trusted-content</code>. It needs Emacs 31 or later and Python 3.15 or later with <code>saxonche</code> and <code>lxml</code>, which <code>M-x py-schematron-setup</code> installs; jing and trang are optional.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">RELAX NG schemas from TEI ODDs, from the command line</p>
    <p class="project-role">v1.4 · <span class="project-tags"><abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Makes the RELAX NG schema of a TEI ODD from the command line, with the same two TEI transformations that oXygen runs, and says whether the schema really changed.</p>
    <details>
      <summary>Read more</summary>
    <p><b>ODD2RNG</b> turns a TEI ODD into its RELAX NG schema without opening oXygen. It runs the same two transformations of the TEI Stylesheets, with the same parameters, as oXygen's <i>TEI ODD to RELAX NG XML</i> scenario, so the schema it writes is identical to oXygen's except for the generation date in its header comment (compared on the ODD of the SMTrad project). By default it writes <code>out/NAME.rng</code> next to the ODD, as oXygen does, and replaces the old schema only once the new one is complete, so an editor or a validator never reads it half-written; its last line says whether the schema is new, changed, or unchanged apart from the date, that is, whether there is anything worth committing. The TEI Stylesheets and the TEI source (<code>p5subset.xml</code>) can come from a clone of the TEI repository or from inside oXygen; their locations are kept in a configuration file, and an installer puts the command on the PATH. It needs Python 3.15 or later with <code>saxonche</code>.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">The code templates of Oxygen XML Editor in Emacs, and back</p>
    <p class="project-role">v0.1.2 · <span class="project-tags"><abbr title="on the command line">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Converts the code templates of Oxygen XML Editor into Tempel templates for Emacs, and back. An Emacs package makes them behave as they did in Oxygen.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-oxytempel</b> takes the code templates exported from Oxygen XML Editor and writes them as templates for <a href="https://github.com/minad/tempel">Tempel</a>, the template package of Emacs; it also goes the other way, from Tempel files to a file Oxygen can import, so templates written by hand in Emacs can go back to Oxygen too. Oxygen's 309 stock templates are left out, so only one's own are converted. An Emacs package that comes with it makes the converted templates behave as they did in Oxygen: they wrap the selection, <code>${id}</code> gives a new id, <code>${ask(...)}</code> asks in the minibuffer, <code>${xpath_eval(...)}</code> is computed on the document with Saxon, the cursor ends where <code>${caret}</code> was, and templates with a shortcut get a key. It needs Python 3.14 or later and Emacs 29.1 or later with Tempel, and <code>saxonche</code> only for the XPath templates; it comes as a Fedora package or from the source.</p>
    <p>The Emacs package, <code>oxytempel.el</code>, works with nxml-mode: its minor mode, <code>oxytempel-mode</code>, is turned on with the first XML file one opens, not at startup, and adds the converted templates to Tempel's <code>tempel-path</code>, so they are inserted with <code>tempel-complete</code>, <code>tempel-expand</code> or <code>tempel-insert</code>, as any other Tempel template; to wrap text, one selects it first. The Oxygen shortcuts are bound under <code>C-c C-y</code> (the prefix is an option). The XPath templates are evaluated by calling <code>oxytempel.py</code>, which the package finds beside it. With <a href="https://github.com/radian-software/straight.el">straight.el</a>, this form installs it from the repository, Tempel with it, and needs nothing else:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">SVG drawings as clean TikZ code for LaTeX, and back</p>
    <p class="project-role">v0.5.2 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Converts SVG drawings into TikZ code that reads as if written by hand: rectangles, circles, arcs and nodes instead of Bézier curves, with named styles. It also turns TikZ into SVG, and has a window that shows both drawings side by side.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-svg2tikz</b> converts SVG drawings into TikZ code for LaTeX, and tries to write the code a person would write by hand, not a heap of Bézier curves: a rectangle becomes a <code>rectangle</code>, a circle a <code>circle</code>, an arc an <code>arc</code>, text a <code>\node</code>, even when the SVG draws them as plain paths (as Inkscape does with circles), and options that repeat become named styles, named after their CSS class when they have one. It reads fills, strokes, dashes and opacities from attributes and from CSS style sheets, gives colours their xcolor or CSS names, turns gradients into PGF shadings, arrow heads into arrows.meta tips, clip paths into scopes with <code>\clip</code>, elements shown more than once into <code>pic</code>s, and images into <code>\includegraphics</code>; text keeps its anchor, size, family, bold, italics and colour, with LaTeX's special characters escaped and <code>$...$</code> kept as mathematics. Five levels of simplification make the code shorter at the cost of a small difference in the drawing, and <code>--check</code> compiles the result with LuaLaTeX. It goes the other way too: TikZ code is compiled by LaTeX and written as SVG by dvisvgm. It is a command-line program, with a window (<code>py-svg2tikz-gui</code>) that shows the SVG and its TikZ side by side, converts again at each change of a setting and follows an SVG as Inkscape saves it, and it has a manual in English and Spanish and can be used from Python too. It is written in Python with the standard library alone (fontTools only to draw text as outlines, PySide6 for the window), and comes as a Fedora package (in Copr), as a wheel, or from the source with Python 3.14 or later.</p>
    </details>
  </li>
</ul>

## Other software


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
