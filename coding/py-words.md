---
layout: page
ref: py-words
title: py-words
subtitle: A Latin-English-Latin and Latin-Spanish-Latin dictionary with morphology
permalink: /coding/py-words/
description: py-words, a Latin dictionary with morphology by Nicolás Vaughan, in all its forms (window, command line, terminal, web, KRunner and Android), how to install it, and its versions.
---

py-words analyses inflected Latin words, and whole lines of Latin, into their forms and dictionary entries, with the meanings in English or in Spanish, and it finds the Latin for English or Spanish words. It began as a faithful Python translation of William Whitaker's *WORDS*, from the Ada version kept at [mk270/whitakers-words](https://github.com/mk270/whitakers-words). I then redesigned it as ordinary Python, with the same analyses, a clearer output and its data in XML, and the dictionary has grown since then with Lewis and Short, with De Miguel and Echave-Sustaeta for Spanish, with Latham's medieval word-list, and with rare and medieval words from Wiktionary.

<div class="buttons">
  <a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Open py-words online</a>
  <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirror</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-words/releases"><i class="fas fa-download" aria-hidden="true"></i> Downloads</a>
</div>

<dl class="facts">
  <dt>Version</dt><dd>3.50 (31 December 2026)</dd>
  <dt>Programs</dt><dd>a window, the command line, the terminal in full screen, a web page; also in KRunner and on Android</dd>
  <dt>Dictionary</dt><dd>93,373 entries, with meanings in English and in Spanish</dd>
  <dt>Interface</dt><dd>English, Spanish and Medieval Latin</dd>
  <dt>Needs</dt><dd>Python 3.13 or later; PySide6 for the window (without it, the older window made with Tk opens); nothing else for the command line, the terminal and the web page (the installers, the AppImage, the Flatpak and the packages bring what they need)</dd>
  <dt>Licence</dt><dd>GNU General Public License, version 3 or later</dd>
  <dt>Code</dt><dd><a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></dd>
</dl>

## What it gives

Type *laudatus* and py-words says what it can be:

<pre><code>laudatus
  laudo, laudare, laudavi, laudatus  verb, 1st conjugation  [XXXAX]
    recommend; praise, approve, extol; call upon, name; deliver eulogy on;
    laudat-us      PRF.PASS.PTCP.NOM.SG.M
    participle + est  3SG.PRF.PASS.IND
</code></pre>

Each entry shows its principal parts and its grammar, the codes of its age, frequency and source in brackets, the meaning, and every form the word can be, written as stem and ending with the long vowels marked (*amīc-ōrum*, *am-ābat*). The analyses use the abbreviations of the Leipzig Glossing Rules (`GEN.PL`, `2SG.PRF.ACT.IND`), and in the window and on the web page each code and each abbreviation explains itself under the mouse. Prefixes, suffixes and enclitics are shown on their own line, and so are the tricks needed to find a word: medieval spellings (*michi*, *ecclesie*, *hystorie*), syncopated perfects, two words written as one. A word with a typo is not lost: the fuzzy search tries the spellings one letter away (*amcius* finds *amicus*).

The search also goes the other way, from an English or Spanish word to the Latin. And the window, the terminal, the command line and the web page can show, instead of py-words' own entries, those of [Logeion](https://logeion.uchicago.edu), the Latin dictionaries of the University of Chicago (Lewis and Short, Gaffiot, Georges, Du Cange, the DMLBS and others). Logeion does not analyse inflected forms, so py-words analyses the word first and asks Logeion for its lemmas. The results can also keep only the entries of one of the dictionaries py-words was made from (WORDS, Latham, Lewis and Short and Wiktionary in English; De Miguel, Echave-Sustaeta and Wiktionary in Spanish), with that dictionary's meanings.

## The programs

All of them share the same dictionary, the same settings and the same history of searches.

### The window

`words_gui.py` is the usual way to use it: a search box, the direction (Latin to English or Spanish, or back), the language of the meanings, and the results, where a click on the first word of an entry, or a double click on any word, looks it up. It has a dark mode, a help guide, settings, and the two editors of the dictionary. Since version 3.37 the window is made with Qt, through PySide6; where PySide6 is missing, the older window, made with Tk, opens instead, and the settings can choose either.

<figure class="screenshot">
  <img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="The window of py-words in dark mode, showing the entries of perspicio" loading="lazy">
  <figcaption>The window, in dark mode, with <i>perspicio</i>.</figcaption>
</figure>

### The command line

`words.py` takes the words as arguments (`python3 words.py rem acu tetigisti`), or reads them one line after another in an interactive session, where commands such as `~E` change the direction and `~H` shows the help. It also reads files, and its output can be kept in a file.

<figure class="screenshot">
  <img src="{{ "/images/py-words/cli_en.webp" | relative_url }}" alt="py-words on the command line" loading="lazy">
  <figcaption>The interactive command line.</figcaption>
</figure>

### The terminal, in full screen

`words_tui.py` is the window in a terminal: a line for searching, the results below, and the function keys shown on the last line (F2 changes the direction, F5 the language of the meanings, F6 that of the interface, F8 switches to Logeion). It needs nothing but curses, which Python has on Linux and macOS.

<figure class="screenshot">
  <img src="{{ "/images/py-words/tui_en.webp" | relative_url }}" alt="py-words in full screen in a terminal" loading="lazy">
  <figcaption>The full-screen terminal version.</figcaption>
</figure>

### The web page

`words_web.py` starts a small web server on the computer and opens the browser at it. The page has everything the window has, except the editors, and each search has its own address, so it can be bookmarked. The same program, on a public server, is the online dictionary: [py-words.uniandes.edu.co](https://py-words.uniandes.edu.co/), with a mirror at [nivaca.pythonanywhere.com](https://nivaca.pythonanywhere.com/). There each visitor has their own settings and earlier searches, kept in the cookies of their browser and never on the server.

<figure class="screenshot">
  <img src="{{ "/images/py-words/web_en.webp" | relative_url }}" alt="The web page of py-words" loading="lazy">
  <figcaption>The web page, the same as the one online.</figcaption>
</figure>

### In KRunner (KDE Plasma)

[krunner-py-words](https://github.com/{{ site.github_username }}/krunner-py-words) (version 1.1.4) puts the dictionary in KRunner, the launcher of KDE Plasma 6. Type `pw` and a Latin word, or a whole line, and the entries appear as you type, each with its dictionary form, its meaning and its forms; `pw ~e friend` goes from English or Spanish to Latin. Enter opens the search in the window of py-words, and other actions copy the results or open the search online. The runner stays in memory with the dictionary loaded, so each query is quick. It follows the settings of py-words, and has a small settings window of its own (`pw ?`) for the prefix, the languages and the number of results. On Fedora, its package on [Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/) brings py-words with it.

### On Android

[py-words for Android](https://github.com/{{ site.github_username }}/py-words-android) (version 2.28) carries py-words itself, with its data and a Python 3.13 to run it, so it works on the phone without the Internet. A menu changes the source to the online site, and back; both show the same page, and changing the source keeps the search on the screen. The first time, the dictionary takes a few seconds to load on the phone, and less afterwards. A word or a line of Latin can be looked up from any app, by selecting it and choosing *Look up in py-words*, or by sharing the text with the app. The app is written in Kotlin, with Chaquopy to run Python, and needs Android 10 or later on a 64-bit ARM device. It can be installed from its [releases on GitHub](https://github.com/{{ site.github_username }}/py-words-android/releases), with [Obtainium](https://github.com/ImranR98/Obtainium), or from my own F-Droid repository, [nicolasvaughan.org/fdroid](https://nicolasvaughan.org/fdroid/); all three use the same signed APK, so any one of them updates the others.

<figure class="screenshot phone">
  <img src="{{ "/images/py-words/android.webp" | relative_url }}" alt="py-words for Android, with the analysis of arma and the DMLBS entry from Logeion" loading="lazy">
  <figcaption>py-words for Android, with Logeion as the source.</figcaption>
</figure>

## Languages

The programs speak English, Spanish or Medieval Latin: their menus, messages, help and settings, the editors and the comments of the configuration file. The language is chosen with a button that shows its code (EN, ES, LA), and the choice is kept for every program. The meanings are in English or in Spanish; with the Latin interface they stay in one of these two. The Spanish meanings come from the Latin-Spanish dictionaries of De Miguel and Echave-Sustaeta, and from the Spanish Wiktionary, wherever they have the word, and the rest were translated from the English. Other languages can be added, one XML file for each.

## The dictionary

The dictionary is an XML file of 94,876 entries, with its inflections, irregular forms, affixes and long vowels in files of their own. It comes from these works:

- *WORDS*, by William Whitaker (1936–2010): the analyses, the inflections and the original entries.
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish Sources* (1965): medieval senses, new words and spelling variants.
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: corrected and added entries, in English and Spanish.
- C. T. Lewis and C. Short, *A Latin Dictionary* (1879), from the Perseus Digital Library: 6,653 rare words, 1,783 names, and the English definitions of 30,601 entries.
- R. de Miguel and the Marqués de Morante, *Nuevo diccionario latino-español etimológico* (1867): 25,149 words and names, and most of the Spanish meanings.
- The English Wiktionary (CC BY-SA 4.0), as extracted by wiktextract (kaikki.org): 1,503 rare, medieval and New Latin words, with their meanings; and the Spanish Wiktionary: the Spanish meanings of 267 entries.
- *Collatinus*, by Yves Ouvrard and Philippe Verkerk: the long vowels of the stems and endings; the order of the readings by how often they occur, from the counts of the LASLA (Université de Liège), and the reading in context.

Two editors, one in a window and one in the terminal, add, correct and delete entries, and a checker tests the data.

## Installing it

Every release is signed, and is on [GitHub](https://github.com/{{ site.github_username }}/py-words/releases).

| System | How |
|---|---|
| Windows, macOS | an installer built on that system from the source, with `tools/bundle-installer.py` (the README says how) |
| Linux | an installer (`.run`), or an AppImage, both with their own Python |
| Any Linux | a Flatpak built from the source, with `tools/bundle-flatpak.py` (the README says how; 3.49 was the last release that had one), on the KDE runtime, which Flatpak fetches from Flathub; then `flatpak run io.github.nivaca.py-words` (add `cli`, `tui` or `web` for the other programs) |
| Fedora | `sudo dnf copr enable nivaca/py-words`, then `sudo dnf install py-words` |
| Debian, Ubuntu | a signed `.deb` package |
| Android | the app, from its releases, Obtainium or F-Droid (see above) |
| Anywhere with Python 3.13 | the zip, or a clone of the repository: `python3 words_gui.py` (with PySide6 for the window), or `uv run words_gui.py` |

The installers and the packages add menu entries and a `py-words` command (`py-words` opens the window, `py-words cli amicus` looks up a word). To use it from the source there is nothing to build: the folder is the program.

## Documentation

- The user manual, in PDF: [English](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_en.pdf), [Spanish](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_es.pdf), [Medieval Latin](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_la.pdf).
- The README, with everything at length: [English](https://github.com/{{ site.github_username }}/py-words/blob/main/README.md), [Spanish](https://github.com/{{ site.github_username }}/py-words/blob/main/README_es.md), [Latin](https://github.com/{{ site.github_username }}/py-words/blob/main/README_la.md).
- [How py-words was made](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/DESCRIPTION.md), and the [changelog](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md).

## Versions

The main steps, from the first version to the present one. The [changelog](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) has every version.

<ul class="history">
  <li><span class="when">1.0</span><span>The first public version: <i>WORDS</i> in Python, from its Ada version, with its data in XML.</span></li>
  <li><span class="when">1.4–1.6</span><span>The analyses written with the abbreviations of the Leipzig Glossing Rules; a settings dialogue; the searches remembered between sessions.</span></li>
  <li><span class="when">1.7, 1.8</span><span>The full-screen terminal version (<code>words_tui.py</code>) and the web page (<code>words_web.py</code>).</span></li>
  <li><span class="when">2.0, 2.1</span><span>Meanings in other languages than English, and the whole dictionary and the interface in Spanish.</span></li>
  <li><span class="when">2.2–2.12</span><span>Dark mode; the dictionary online; a fuzzy search for typos; a help guide in each program; a clearer window.</span></li>
  <li><span class="when">2.13–2.15<br>Oct. 2026</span><span>The repository begins. The dictionary compared with Echave-Sustaeta and with Latham's medieval word-list: 44,380 entries.</span></li>
  <li><span class="when">3.0<br>23 Oct.</span><span>The long vowels, from Collatinus; more medieval spellings; the licence becomes the GNU GPL, version 3 or later.</span></li>
  <li><span class="when">3.2<br>25 Oct.</span><span>Lewis and Short and De Miguel added: 93,370 entries, with the Spanish meanings rewritten from De Miguel and Echave-Sustaeta.</span></li>
  <li><span class="when">3.5–3.10<br>Nov.</span><span>An AppImage for Linux; the web page on a public server, with each visitor's settings in cookies; a signed RPM package for Fedora.</span></li>
  <li><span class="when">3.17–3.23</span><span>Logeion as a second source, in every program.</span></li>
  <li><span class="when">3.26–3.29</span><span>The manual in English, Spanish and Medieval Latin; a <code>.deb</code> package; the language of the interface in the main window; installers for Windows, macOS and Linux.</span></li>
  <li><span class="when">3.30, 3.31<br>22–24 Nov.</span><span>Every file of a release signed, with its checksums; the ways to get the Android app.</span></li>
  <li><span class="when">3.32, 3.33<br>26–27 Nov.</span><span>Logeion reached again from the installer for Windows; the cookie consent of the Universidad de los Andes on the public web page.</span></li>
  <li><span class="when">3.34, 3.35<br>28 Nov.</span><span>The most usual readings first, by the counts of the LASLA, as Collatinus uses them; each word of a line read in its context; the vocabulary of a text; the stress, if wished. 93,373 entries.</span></li>
  <li><span class="when">3.36<br>2 Dec.</span><span>Releases on GitHub only; no more installers for Windows and macOS in them (they are built from the source).</span></li>
  <li><span class="when">3.37–3.40<br>2–3 Dec.</span><span>The window and the editor made with Qt (PySide6), with the older ones in Tk kept as a reserve and as a choice in the settings; a project of uv; the cookie banner of the public page shown again; a Flatpak again.</span></li>
  <li><span class="when">3.41<br>4 Dec.</span><span>The Flatpak's ID, now <code>io.github.nivaca.py-words</code>, as Flathub asks.</span></li>
  <li><span class="when">3.42<br>10 Dec.</span><span>Logeion's entries easier to read: the DMLBS keeps its line breaks, each sense apart with its quotations below it, and each article of Du Cange is a paragraph of its own.</span></li>
  <li><span class="when">3.43<br>10 Dec.</span><span>The window can keep running in the background, with an icon in the system tray, and then opens at once; on PythonAnywhere, where Logeion can't be reached, a link to the same search on py-words.uniandes.edu.co.</span></li>
  <li><span class="when">3.44–3.45<br>15 Dec.</span><span>Logeion asked four pages at a time, and a search can be stopped; View &gt; Back and Forward in the window, which opens at its last size; the web page easier to use on phones and ten times faster; Help &gt; What's new…, with the notes of each version in the language of the interface.</span></li>
  <li><span class="when">3.46–3.47<br>17 Dec.</span><span>The AppImage and the installer for Linux open the window on systems without the X11 libraries that Qt needs, such as a new Ubuntu 22.04.</span></li>
  <li><span class="when">3.48–3.49<br>28 Dec.</span><span>1,503 rare, medieval and New Latin words from the English Wiktionary, and Spanish meanings from the Spanish one: 94,876 entries; the results can keep only the entries of one dictionary, with its meanings.</span></li>
  <li><span class="when">3.50<br>31 Dec.</span><span>No Flatpak in the releases any more (3.49 has the last one); it can be built from the source.</span></li>
</ul>
