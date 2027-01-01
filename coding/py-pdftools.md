---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Annotate, redact, label, impose and OCR PDF documents in one program
permalink: /coding/py-pdftools/
description: py-pdftools, a program by Nicolás Vaughan to annotate, redact, label, impose and OCR PDF documents, with its modes, its command line, how to install it, and its versions.
---

py-pdftools edits PDF documents. It annotates and redacts them, changes their page labels, headers, footers, watermarks and the order of their pages, imposes them for printing, reads the text of their scanned pages, and changes their text and pictures themselves. It has a window and a command line, both in English and in Spanish, and runs on Linux, Windows and macOS.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Downloads</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Manual</a>
</div>

<dl class="facts">
  <dt>Version</dt><dd>1.65.3 (31 December 2026)</dd>
  <dt>Programs</dt><dd>a window (<code>py-pdftools-gui</code>) and a command line (<code>py-pdftools</code>)</dd>
  <dt>Interface</dt><dd>English and Spanish</dd>
  <dt>Written in</dt><dd>Python, with PyMuPDF, pikepdf, reportlab and PySide6 (Qt)</dd>
  <dt>Needs</dt><dd>Python 3.14 or later (the AppImage, the Flatpak, the packages and the installers built for Windows and macOS bring what they need); Ghostscript for PDF/A and PDF/X, tesseract for OCR, pyHanko for digital signatures</dd>
  <dt>Licence</dt><dd>GNU General Public License, version 3 or later</dd>
  <dt>Code</dt><dd><a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## Where it comes from

py-pdftools grew out of six programs I wrote earlier, each for one kind of work on PDF documents. They had grown side by side, and they had much in common: the translation of the interface, the configuration, the conversion to PDF/A and PDF/X, the packaging. And the same document often went through several of them: I annotated it, redacted it, gave it its page labels, and then imposed it for printing. So I brought them together in November 2026. Their code was copied into py-pdftools, which does not need them installed; each one stays as it was, with its own repository.

| Program | What it became in py-pdftools |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | the mode Annotate, and the window itself: its pages, thumbnails and panels |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | the mode Redact |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | the mode Foliate, and the commands `labels`, `view`, `header-footer`, `watermark` and `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | the mode Impose, and the commands under `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | the mode OCR, and the command `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Tools > Word index, and the command `find-words` |

A seventh, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), came in whole: it makes the copies as PDF/A and PDF/X, and is no longer installed separately. Documents made with the earlier programs are read as before.

## The modes

A bar at the top of the window (or Ctrl+1 to Ctrl+6) chooses what the window does. Each mode keeps its own arrangement of toolbars and panels from one session to the next. But there is one history for all of them: Undo goes back through everything done to the document, in any mode.

- **Read**: the pages and their thumbnails, with the tools to find, move through the pages and zoom.
- **OCR**: tesseract reads the text of the scanned pages, which is written into the document, invisible, under the pictures of the pages, so that you can search, copy and mark it. The words tesseract was not sure of are shown beside their pictures, to be corrected first. Pages scanned sideways or upside down can be turned, and tesseract’s more accurate language models are downloaded from the program.
- **Redact**: boxes over what is to be removed, drawn by hand, put over text, or found by a search, with redaction codes. They are saved as the PDF’s own redaction marks, and nothing is removed until you choose Apply redactions, which removes what is under them in the open document, after one question. The result is checked for any text still readable under a box, and Undo brings everything back until the document is saved. Find covered text looks for text that only seems redacted, still in the file under a black box or a picture.
- **Annotate**: highlights, notes, text boxes, shapes, drawings, links and stamps (the standard ones, and your own, made from a picture or a page), written as ordinary PDF annotations, with a panel that lists, searches, filters and sorts them.
- **Foliate**: page labels (roman numbers, folios, prefixes), headers and footers with Bates numbers, watermarks, the view when the document is opened, and the order of the pages, all shown as soon as they are made.
- **Impose**: booklets, n-up, step and repeat, bleeds and crop marks, sequences and hot folders, previewed before they are saved or applied.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in the mode Annotate" loading="lazy">
  <figcaption>The mode Annotate.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_en.webp" | relative_url }}" alt="py-pdftools in the mode Redact, with a box over a line" loading="lazy">
  <figcaption>The mode Redact: a box over a line, which goes on every page from the second.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_en.webp" | relative_url }}" alt="py-pdftools in the mode Foliate, with the ranges of page labels" loading="lazy">
  <figcaption>The mode Foliate: no label on the title page, then 1, 2, 3, and the label in the footer.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_en.webp" | relative_url }}" alt="py-pdftools in the mode Impose, making a booklet" loading="lazy">
  <figcaption>The mode Impose: a booklet.</figcaption>
</figure>

## Beyond the six programs

py-pdftools also does many things that none of the earlier programs did:

- fills forms, with their numbers and dates checked and their sums worked out without JavaScript, and exports and imports their values (JSON, CSV, XFDF, FDF);
- signs documents with a digital ID, visibly or not, and checks their signatures: whether each is intact and valid, who signed, and what changed after it;
- protects documents with passwords, encrypted with AES-256;
- edits bookmarks and links, and lists, opens and adds attached files;
- combines files, or some of their pages, makes PDFs of pictures, splits documents (every so many pages, at their bookmarks, or by size), and puts pages in order in a grid of large thumbnails;
- exports pages as pictures, the pictures of the document, or its text (Markdown, HTML or plain text), and makes smaller copies, or copies as another PDF version;
- changes the page itself: its text, pictures and drawings can be moved, resized, recoloured, deleted or replaced, and Edit text rewrites words in the text’s own font, size and colour;
- compares two PDFs page by page, and runs the same steps (OCR, a header, a watermark, a smaller size, PDF/A) on many files at once;
- finds the pages where each word of a list appears, by their labels, as lines ready for the index of a book.

The window opens documents in tabs, can show two side by side, and has a quick search that finds words as you type. It can keep running in the background, with an icon in the tray, so that documents open at once.

Since version 1.43.0, File &gt; Open online PDF downloads a PDF from its web address and opens it, after a scan with ClamAV if Settings &gt; Documents asks for it. A Firefox extension, “Open in py-pdftools”, adds *Open link in py-pdftools* to the menu of links and a button that opens the PDF shown in the tab. The extension gives the PDF’s address to py-pdftools, which downloads it. If the site gives the PDF only to the browser (because it has a login page, for instance), Firefox downloads it, with the site’s cookies, and hands it to a small bridge installed with the program, which opens it in the window. A setting of the extension, *Open every PDF in py-pdftools*, opens in the program every PDF that a tab is about to show. The sites listed on the options page of the extension are left to Firefox (one per line, with `*` for any part of a name, as in `*annas*`). The extension, signed by Mozilla, comes with the releases where it changed, and the notes of the others say which one has the latest; it works with Firefox from the distribution’s packages or from Mozilla, not with the Snap or the Flatpak, which cannot start programs outside their box.

## The command line

The commands come in groups, and `py-pdftools COMMAND -h` explains each one:

<pre><code>py-pdftools labels set book.pdf 1:r 9:D -i      # i, ii ... from page 1; 1, 2 ... from page 9
py-pdftools header-footer book.pdf --footer-center 'Page $pagelabel' -i
py-pdftools watermark book.pdf --text DRAFT --opacity 30% -i
py-pdftools pages book.pdf --move 201-214 9 --delete LAST -i
py-pdftools impose booklet book.pdf -o booklet.pdf
py-pdftools ocr scan.pdf -l lat+spa --rotate --report
py-pdftools find-words book.pdf amor "re:virtu(s|tem|tis)" --sort
py-pdftools combine a.pdf b.pdf:2-5 -o all.pdf
py-pdftools export text book.pdf
</code></pre>

`py-pdftools pdf2iso` is pdf2iso’s own command line, and `py-pdftools completion bash|fish|zsh` prints a completion script for the shell.

## Installing it

Every release is on [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases). Every file and every tag is signed with the same key, and each release has the checksums of its files.

| System | How |
|---|---|
| Windows, macOS | an installer built on that system from the source, with `tools/bundle-installer.py` (the README says how) |
| Fedora 45 and later | `sudo dnf copr enable nivaca/py-pdftools`, then `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 and later | the `.deb` of a release, or my signed APT repository, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Any Linux | the AppImage, which brings its own Python, Qt and libraries |
| Any Linux | a Flatpak built from the source, with `tools/bundle-flatpak.py` (the README says how; 1.65.2 was the last release that had one), on the Freedesktop runtime, which Flatpak fetches from Flathub; then `flatpak run io.github.nivaca.py-pdftools` (from its box it does not reach LaTeX, Tesseract, Ghostscript and other programs installed outside it) |
| Linux, macOS, Windows | the install scripts in the source (`install/install.sh`, `install\install.bat`), with Python 3.14 or later |
| From the source | `uv run py-pdftools-gui`, with [uv](https://docs.astral.sh/uv/) |

## Documentation

- The user manual, in PDF, with pictures of the window and its dialogs: [English](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf), [Spanish](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf).
- The README: [English](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md), [Spanish](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md).
- [How py-pdftools was made](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPTION.md), and the [changelog](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md).

## Versions

py-pdftools is young: its first version came out on 19 November 2026. These are the main steps since then; the [changelog](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md) has every version.

<ul class="history">
  <li><span class="when">0.1.0<br>19 Nov.</span><span>py-annotate, py-redact, py-foliation and py-imposition in one window and one command line, in English and Spanish.</span></li>
  <li><span class="when">0.2.0</span><span>Five modes, in the order of the work on a document (Read, Redact, Annotate, Foliate, Impose), each with its own arrangement of the window; pdf2iso brought in.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>20 Nov.</span><span>OCR, from py-pdfocr, and then the mode OCR; text selection; running in the background.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>20 Nov.</span><span>Bookmarks, links, tabs and a split view; finding covered text; passwords; combining files and PDFs of pictures; smaller copies, forms and digital signatures.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>21 Nov.</span><span>The menus in groups; a quicker start, if the program is started with the session; page navigation and the properties of a document.</span></li>
  <li><span class="when">1.8.0</span><span>The word index, from pdf-word-finder: the sixth program.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>23 Nov.</span><span>Attached files; a menu Tools, with the page sorter, steps run on several files and the history of changes; your own stamps; the search as you type.</span></li>
  <li><span class="when">1.13.0</span><span>A menu Find, with every search, in every mode.</span></li>
  <li><span class="when">1.14.0<br>24 Nov.</span><span>Signing digitally, in three plain steps, with a digital ID made in the dialog if there is none.</span></li>
  <li><span class="when">1.15.0<br>24 Nov.</span><span>Every search as quick as the search as you type: each page read once, into one index of the document.</span></li>
  <li><span class="when">1.16.0<br>25 Nov.</span><span>Installers for Windows and macOS that need nothing else; the menu Annotate in submenus; a sign for comments; annotations readable on large scanned pages.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>25 Nov.</span><span>Copies with the pages as pictures; Close document (Ctrl+W) closes the document, not the program; smaller copies that keep every colour; reading aloud with the system’s voice; four more colour themes and a choice of icons.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>26–27 Nov.</span><span>The annotations kept, if you wish, in a separate file beside the PDF, which then stays exactly as it was; Skim’s notes imported; annotations flattened into the page, with their comments in the margin; pages copied or moved to a new PDF; pages drawn and shown again faster.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>27–28 Nov.</span><span>With Pandoc, the annotations and the text of the pages exported as Word, ODT, EPUB, HTML or LaTeX, and new PDFs made from such documents; annotations exported for Skim; the pages drawn by MuPDF, PDFium or Poppler; linearised copies for the web.</span></li>
  <li><span class="when">1.26.0–1.27.1<br>28–29 Nov.</span><span>New ways through a document with the keyboard (a mark, halving, links by their letters); the selected text looked up on the web; the tool Picture of an area; pages cropped in the file, and another PDF put over or under them; a reading bar; EPUB, MOBI, FB2, CBZ and XPS opened as PDFs; a help page for every page of Settings.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>29 Nov.</span><span>Tables exported as Markdown or CSV; OCR with your own words, and with pages straightened and cleaned first; misspelt words underlined in notes; SyncTeX with LaTeX; scans of text in black and white, five or ten times smaller; a check of accessibility; the page’s own text, pictures and drawings moved and changed; questions about the selection to a language model on your own computer; PDFs from a scanner.</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>29 Nov.</span><span>File &gt; Revert; three, four or six pages side by side; a LaTeX formula as a stamp; the text of a page read by columns; Read aloud removed; the installers use Python 3.14 when it is there.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>29 Nov.</span><span>OCR text in Greek, Cyrillic, Hebrew or Arabic kept, no longer saved as dots; the left panel closed by dragging its border; faster with thousands of annotations and when comparing documents; the bookmarks saved as a text file and read back from one; scans with a poor earlier OCR read again; your own comments put on a page with the right button of the mouse; a contents page made from the bookmarks; Help &gt; What’s new.</span></li>
  <li><span class="when">1.32.0–1.34.0<br>29–30 Nov.</span><span>The words counted; the pictures and their resolution; a copy with its form fields locked or unlocked, or without its signatures; File &gt; This file (the next or previous PDF of the folder, rename, trash); pages right to left; the keys of every command in Settings &gt; Shortcuts; LaTeX, Pandoc and the other programs found when started from the desktop’s menu, and set in Settings &gt; Programs; several files opened at once, in tabs; pinch to zoom; Undo says what it takes back, and a notice undoes what was deleted; the manual inside the program (Shift+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>30 Nov.</span><span>The dialogs of copies and exports remember their choices; a toolbar Colour and width in Annotate; View &gt; Full screen for reading (Ctrl+F11), with the tools at hand; zoom in the full screen of F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>30 Nov.</span><span>The program waits in the tray after File &gt; Quit, unless set otherwise; a smoother zoom; pages dragged in the thumbnails, and copied between documents; long tasks show how far they have gone, and can be cancelled.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>1 Dec.</span><span>Snapping while drawing; the pen’s side button as a tool; toolbar buttons moved with Shift and a drag; brightness, contrast and gamma for faded scans; copies in reading colours, or with every font embedded; Watch a folder; View &gt; Zoom &gt; Read by columns (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>1–2 Dec.</span><span>Edit text keeps the text’s own font, size and colour, within the margins; several bookmarks chosen at once; the keys of Okular, Skim, Evince, Papers or SumatraPDF; documents open in the mode Read; nine more colour themes; the first page sooner; no more installers for Windows and macOS in the releases, which are on GitHub only; documents with many links open sooner.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>2 Dec.</span><span>File &gt; Open online PDF, and the Firefox extension “Open in py-pdftools”, which can open every PDF in it; Help &gt; Find a command searches every mode; a notice when a document claims to follow PDF/A, PDF/X, PDF/UA or PDF/E; Rename… in the menu of a tab.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>2–3 Dec.</span><span>Sites always left to Firefox, in the options of the extension; a Flatpak with each release.</span></li>
  <li><span class="when">1.48.0<br>4 Dec.</span><span>Text selected and marked letter by letter; a column marked with Alt and a drag; a highlight and its note in one step; a mark moved onto other text; new defaults (running in the background, the last session opened again, tabs).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>4–5 Dec.</span><span>Files for print (PDF/X) keep their annotations apart, and changes to their pages ask first; Apply redactions removes the text under the marks in the open document, with Undo; a countdown before the Firefox extension opens a PDF; scanning removed.</span></li>
  <li><span class="when">1.52.0<br>9 Dec.</span><span>Settings &gt; Scrolling: the speed and glide of the mouse wheel, which can speed up when it turns fast, and of the touchpad, which can glide on after the fingers leave it; the wheel at its right speed on Wayland.</span></li>
  <li><span class="when">1.53.0<br>10 Dec.</span><span>A review of its safety: documents turned into PDF can no longer read other files or the network, the Firefox extension takes only real PDFs, passwords stay off the command line, saved files keep their permissions, and the text of a document is always shown as plain text.</span></li>
  <li><span class="when">1.54.0<br>11 Dec.</span><span>Settings &gt; Documents &gt; Default tool, the one a document opens with and Escape goes back to; text selected in the right order on pages stored on their side, as scans with OCR often are; better copies for small screens of scans with OCR.</span></li>
  <li><span class="when">1.55.0–1.56.0<br>13 Dec.</span><span>Smaller copies that keep pictures sharp where they are shown larger, and black-and-white pictures without loss; long tasks (smaller copies, OCR, redactions, steps run on several files) name the step they are in, with a bar for the whole task and the time still needed.</span></li>
  <li><span class="when">1.57.0–1.59.0<br>13–15 Dec.</span><span>Faster: a document opens sooner, the pages in view first, and with thousands of annotations it opens and scrolls smoothly; the program starts sooner, and a document opened from the file manager shows its first page in a third of the time; the Firefox extension keeps a version of its own.</span></li>
  <li><span class="when">1.60.0–1.62.0<br>16–17 Dec.</span><span>View &gt; Page layout &gt; Single-page view and Page by page, with the layout in use shown in the status bar; a fuller tray menu, with Open…, the recent documents and Settings…; Tools &gt; Word index redraws its report at once, with the terms in bold and each place highlighted.</span></li>
  <li><span class="when">1.63.0–1.64.0<br>17 Dec.</span><span>Word 97-2003 documents (.doc) become PDFs too, and documents become PDFs in half the time; flattening keeps how the annotations look; the AppImage opens on systems without the X11 libraries that Qt needs.</span></li>
  <li><span class="when">1.65.0–1.65.3<br>30–31 Dec.</span><span>Documents open sooner and windows appear faster; a document opened from the file manager comes to the front on Wayland; shapes and text boxes no longer shrink at each save with PyMuPDF 2.3; a PDF still being written (by LaTeX, or a download) no longer makes the window fail; from 1.65.3 on the releases have no Flatpak, but it can be built from the source.</span></li>
</ul>
