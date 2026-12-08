---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Gloſen, cancellen, folien, impoſen and reden by OCR PDF writtes in oon engyn
permalink: /me/engynes/py-pdftools/
description: py-pdftools, an engyn by Nicolás Vaughan for to gloſe, cancelle, folie, impoſe and rede by OCR PDF writtes, wiþ his modes, his lyne of comaundementz, how to ſetten it vp, and his verſiouns.
---

py-pdftools amendeþ PDF writtes. It gloſeþ and cancelleþ hem, chaungeþ þe labels of hir pages, hir heed-lynes, foot-lynes and water-merkes and þe ordre of hir pages, impoſeþ hem for to be emprented, redeþ þe text of hir ſcanned pages, and chaungeþ eek hir text and hir pictures hemſelf. It haþ a wyndowe and a lyne of comaundementz, boþe in Engliſſh and in Spaigniſſh, and it renneþ on Linux, Windows and macOS.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Drawen doun</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Book of þe vſere</a>
</div>

<dl class="facts">
  <dt>Verſioun</dt><dd>1.51.0 (þe .v. day of Decembre, .mmxxvi.)</dd>
  <dt>Engynes</dt><dd>a wyndowe (<code>py-pdftools-gui</code>) and a lyne of comaundementz (<code>py-pdftools</code>)</dd>
  <dt>Interface</dt><dd>Engliſſh and Spaigniſſh</dd>
  <dt>Writen in</dt><dd>Python, wiþ PyMuPDF, pikepdf, reportlab and PySide6 (Qt)</dd>
  <dt>Nedeþ</dt><dd>Python 3.14 or later (þe AppImage, þe Flatpak, þe pakkes and þe ſetteres vp ymaad for Windows and macOS bryngen wiþ hem al þat hem nedeþ); Ghostscript for PDF/A and PDF/X, tesseract for OCR, pyHanko for digital ſignatures</dd>
  <dt>Licence</dt><dd>GNU General Public License, verſioun 3 or later</dd>
  <dt>Code</dt><dd><a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## Whennes it cam

py-pdftools grew out of ſixe engynes þat I wroot er þis, ech for oon maner of werk on PDF writtes. Þei hadden growen ſyde by ſyde, and muche þei hadden in commune: þe tranſlacioun of þe interface, þe configuracioun, þe chaungynge into PDF/A and PDF/X, þe makynge of pakkes. Þe ſame writ, eek, wente ofte þurgh ſondry of hem: firſt gloſed, þanne cancelled, þanne ȝeuen his labels of pages, þanne impoſed for to be emprented. And þerfore I broȝte hem togidre in Nouembre of .mmxxvi. Hir code was copied into py-pdftools, which nedeþ hem nat ſet vp; ech of hem dwelleþ as it was, wiþ his owene repoſitorie.

| Engyn | What it bicam in py-pdftools |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | þe mode Gloſen (Annotate), and þe wyndowe itſelf: his pages, his litel pictures and his paneles |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | þe mode Cancellen (Redact) |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | þe mode Folien (Foliate), and þe comaundementz `labels`, `view`, `header-footer`, `watermark` and `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | þe mode Impoſen (Impose), and þe comaundementz vnder `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | þe mode OCR, and þe comaundement `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Tools > Word index (þe table of wordes), and þe comaundement `find-words` |

A ſeuenþe, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), cam in al hool: it makeþ þe copies as PDF/A and PDF/X, and is no lenger ſet vp by itſelf. Writtes ymaad wiþ þe elder engynes ben red as biforn.

## Þe modes

A barre at þe top of þe wyndowe (or Ctrl+1 to Ctrl+6) cheſeþ what þe wyndowe ſhal doon. Ech mode kepeþ his owene ordinaunce of barres of toles and of paneles, eek þe nexte tyme þat þe engyn is opened, and þere is oon hiſtorie for hem alle: Undo gooþ bak þurgh al þat was doon to þe writ, in what mode ſo it be.

- **Reden** (Read): þe pages and hir litel pictures, wiþ þe toles for to fynde, to goon þurgh þe pages and to make hem gretter or laſſe.
- **OCR**: tesseract redeþ þe text of þe ſcanned pages, and it is writen into þe writ, inuiſible, vnder þe pictures of þe pages, ſo þat it may be founden, copied and merked. Þe wordes of whiche tesseract was nat ſiker ben ſhewed biſyde hir pictures, for to be amended firſt. Pages ſcanned on ſyde or vp ſo doun may be turned, and þe more exacte modeles of langages of tesseract ben drawen doun from þe engyn.
- **Cancellen** (Redact): boxes ouer þat which ſhal be doon awey, drawen by honde, ſet ouer text, or founden by a ſerche, wiþ codes of cancellacioun. Þei ben ſaued as þe owene merkes of cancellacioun of þe PDF, and no þing is doon awey til Apply redactions do awey þat which is vnder hem, in þe writ þat is open, after oo queſtioun; þe ende is preued for any text ȝit redable vnder a box, and Undo bryngeþ al aȝeyn til þe writ be ſaued. Find covered text ſekeþ text þat ſemeþ oonly cancelled, and is ȝit in þe file vnder a blak box or a picture.
- **Gloſen** (Annotate): enlumynynges, notes, boxes of text, ſhapes, drawynges, lynkes and ſtampes (þe commune ones, and a mannes owene ſtampes, ymaad of a picture or of a page), writen as ordinarie PDF annotaciouns, wiþ a panel þat rekeneþ hem, ſekeþ, ſifteþ and ſorteþ hem.
- **Folien** (Foliate): labels of pages (Romayn nombres, folios, prefixes), heed-lynes and foot-lynes wiþ Bates nombres, water-merkes, þe ſiȝte whan þe writ is opened, and þe ordre of þe pages, alle ſhewed as ſoone as þei ben maad.
- **Impoſen** (Impose): litel bokes, many pages on oo ſyde of þe ſheete (n-up), oon page ofte repeted (step and repeat), bleedes and merkes of keruynge, ſequences and folders þat ben waited (hot folders), yſeyn er þei be ſaued or applied.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in þe mode Gloſen" loading="lazy">
  <figcaption>Þe mode Gloſen.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_en.webp" | relative_url }}" alt="py-pdftools in þe mode Cancellen, wiþ a box ouer a lyne" loading="lazy">
  <figcaption>Þe mode Cancellen: a box ouer a lyne, which gooþ on euery page from þe ſecounde.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_en.webp" | relative_url }}" alt="py-pdftools in þe mode Folien, wiþ þe ſpaces of þe labels of pages" loading="lazy">
  <figcaption>Þe mode Folien: no label on þe page of þe title, þanne 1, 2, 3, and þe label in þe foot-lyne.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_en.webp" | relative_url }}" alt="py-pdftools in þe mode Impoſen, makynge a litel book" loading="lazy">
  <figcaption>Þe mode Impoſen: a litel book.</figcaption>
</figure>

## Ouer and aboue þe ſixe engynes

py-pdftools dooþ eek muche þat noon of þe elder engynes dide:

- it filleþ formes, wiþ hir nombres and hir dates preued and hir ſommes rekened wiþouten JavaScript, and ſendeþ out and bryngeþ in hir valewes (JSON, CSV, XFDF, FDF);
- it ſigneþ writtes wiþ a digital ID, ſeyn or nat, and preueþ hir ſignatures: wheþer ech be hool and valide, who ſigned, and what was chaunged after it;
- it kepeþ writtes wiþ ſecree wordes, cloſed in ſecree cifre by AES-256;
- it amendeþ merkes and lynkes, and rekeneþ, openeþ and addeþ files atteched;
- it ioyneþ files, or ſom of hir pages, makeþ PDFs of pictures, departeþ writtes (after euery ſo many pages, at hir merkes, or by hir gretneſſe), and ſetteþ pages in ordre in a lattis of large litel pictures;
- it ſendeþ out pages as pictures, þe pictures of þe writ, or his text (Markdown, HTML or pleyn text), and makeþ laſſe copies, or copies as anoþer verſioun of PDF;
- it chaungeþ þe page itſelf: his text, pictures and drawynges may be moeued, maad gretter or laſſe, colowred newe, doon awey or chaunged for oþere, and Edit text writeþ wordes newe in þe owene font, gretneſſe and colour of þe text;
- it compareþ two PDFs page by page, and renneþ þe ſame ſteppes (OCR, a heed-lyne, a water-merk, a laſſe gretneſſe, PDF/A) on many files at ones;
- it fyndeþ þe pages where ech word of a liſte appereþ, by hir labels, as lynes redy for þe table of a book.

Þe wyndowe openeþ writtes in tablettes, may ſhewe two ſyde by ſyde, and haþ a ſwift ſerche þat fyndeþ at euery lettre þat is writen. It may kepe rennynge bihynde, wiþ an ymage in þe tray, ſo þat writtes openen anon.

Siþ þe verſioun 1.43.0, File &gt; Open online PDF draweþ doun a PDF from his addreſſe on þe web and openeþ it, after a ſerchynge by ClamAV ȝif Settings &gt; Documents aſkeþ it. An extenſioun of Firefox, “Open in py-pdftools”, addeþ *Open link in py-pdftools* to þe rolle of lynkes, and a botoun þat openeþ þe PDF ſhewed in þe tablet. Þe extenſioun ȝeueþ þe addreſſe of þe PDF to py-pdftools, whos wyndowe draweþ it doun; oonly whan þe ſite ȝeueþ nat þe PDF wiþouten þe browſer (a page where men moten entren by hir name) draweþ Firefox it doun, wiþ þe cookies of þe ſite, and takeþ it to a litel brigge ſet vp wiþ þe engyn, which openeþ it in þe wyndowe. A ſettynge of þe extenſioun, *Open every PDF in py-pdftools*, openeþ þere euery PDF þat a tablet is aboute to ſhewe, ſaue þo of þe ſites liſted on his page of opciouns (oon by lyne, wiþ `*` for any part of a name, as `*annas*`), whiche Firefox ſheweþ. Þe extenſioun comeþ wiþ euery edicioun, ſigned by Mozilla; it werkeþ wiþ Firefox from þe pakkes of þe diſtribucioun or from Mozilla, nat wiþ þe Snap ne þe Flatpak, whiche mowe nat bigynne engynes wiþoute hir box.

## Þe lyne of comaundementz

Þe comaundementz comen in companyes, and `py-pdftools COMMAND -h` expowneþ ech of hem:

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

`py-pdftools pdf2iso` is þe owene lyne of comaundementz of pdf2iso, and `py-pdftools completion bash|fish|zsh` emprenteþ a ſcript of completioun for þe ſhelle.

## How to ſetten it vp

Euery edicioun is on [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases). Euery file and euery tagge is ſigned wiþ þe ſame keye, and ech edicioun haþ þe ſommes of preuynge (checksums) of his files.

| Syſteme | How |
|---|---|
| Windows, macOS | a ſettere vp ymaad on þat ſyſteme from þe ſources, wiþ `tools/bundle-installer.py` (þe README ſeiþ how) |
| Fedora 45 and later | `sudo dnf copr enable nivaca/py-pdftools`, þanne `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 and later | þe `.deb` of an edicioun, or myn APT repoſitorie, ſigned, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Any Linux | þe AppImage, which bryngeþ wiþ it his owene Python, Qt and libraries |
| Any Linux | þe Flatpak, oon file on þe Freedesktop runtime, which Flatpak feccheþ from Flathub: `flatpak install --user py-pdftools-VERSION-x86_64.flatpak`, þanne `flatpak run io.github.nivaca.py-pdftools` (in his box it may nat reche LaTeX, Tesseract, Ghostscript and oþere engynes ſet vp wiþoute it) |
| Linux, macOS, Windows | þe ſcriptes for to ſetten it vp in þe ſources (`install/install.sh`, `install\install.bat`), wiþ Python 3.14 or later |
| From þe ſources | `uv run py-pdftools-gui`, wiþ [uv](https://docs.astral.sh/uv/) |

## Writtes þerof

- Þe book of þe vſere, in PDF, wiþ pictures of þe wyndowe and of his dialoges: [Engliſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf).
- Þe README: [Engliſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md).
- [How py-pdftools was maad](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPTION.md), and þe [regiſtre of chaunges](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md).

## Verſiouns

py-pdftools is yong: his firſte verſioun cam out þe .xviiii. day of Nouembre, .mmxxvi. Here ben þe chief ſteppes ſiþ þat tyme; þe [regiſtre of chaunges](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md) haþ euery verſioun.

<ul class="history">
  <li><span class="when">0.1.0<br>.xviiii. Nou.</span><span>py-annotate, py-redact, py-foliation and py-imposition in oo wyndowe and oo lyne of comaundementz, in Engliſſh and Spaigniſſh.</span></li>
  <li><span class="when">0.2.0</span><span>Fyue modes, in þe ordre of þe werk on a writ (Reden, Cancellen, Gloſen, Folien, Impoſen), ech wiþ his owene ordinaunce of þe wyndowe; pdf2iso broȝt in.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>.xx. Nou.</span><span>OCR, from py-pdfocr, and þanne þe mode OCR; cheſynge of text; rennynge bihynde.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>.xx. Nou.</span><span>Merkes, lynkes, tablettes and a ſiȝte departed in two; fyndynge of couered text; ſecree wordes; ioynynge of files, and PDFs of pictures; laſſe copies, formes and digital ſignatures.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>.xxi. Nou.</span><span>Þe rolles in companyes; a ſwifter bigynnynge, wiþ þe engyn bigonne wiþ þe ſeſſioun; goynge þurgh þe pages, and þe propretees of a writ.</span></li>
  <li><span class="when">1.8.0</span><span>Þe table of wordes, from pdf-word-finder: þe ſixte engyn.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>.xxiii. Nou.</span><span>Files atteched; a rolle Tools, wiþ þe ſortere of pages, ſteppes ronne on ſondry files and þe hiſtorie of chaunges; a mannes owene ſtampes; þe ſerche as ȝe writen.</span></li>
  <li><span class="when">1.13.0</span><span>A rolle Find, wiþ euery ſerche, in euery mode.</span></li>
  <li><span class="when">1.14.0<br>.xxiiii. Nou.</span><span>Signynge by digital ſignature, in þre pleyn ſteppes, wiþ a digital ID maad in þe dialoge ȝif þere be noon.</span></li>
  <li><span class="when">1.15.0<br>.xxiiii. Nou.</span><span>Euery ſerche as ſwift as þe ſerche as ȝe writen: ech page red ones, into oon table of þe writ.</span></li>
  <li><span class="when">1.16.0<br>.xxv. Nou.</span><span>Setteres vp for Windows and macOS þat nede noon oþer þing; þe rolle Annotate in ſmale rolles; a ſigne for commentes; annotaciouns redable on large ſcanned pages.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>.xxv. Nou.</span><span>Copies wiþ þe pages as pictures; Close document (Ctrl+W) cloſeþ þe writ, nat þe engyn; laſſe copies þat kepen euery colour; redynge aloud wiþ þe vois of þe ſyſteme; foure mo lyuerees of colours, and a choys of ymages.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>.xxvi.–.xxvii. Nou.</span><span>Þe annotaciouns kept, ȝif a man wol, in a file of hir owene biſyde þe PDF, which þanne dwelleþ riȝt as it was; þe notes of Skim broȝt in; annotaciouns preſſed flat into þe page, wiþ hir commentes in þe margyne; pages copied or moeued to a newe PDF; pages drawen and ſhewed aȝeyn ſwifter.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>.xxvii.–.xxviii. Nou.</span><span>Wiþ Pandoc, þe annotaciouns and þe text of þe pages ſent out as Word, ODT, EPUB, HTML or LaTeX, and newe PDFs maad from ſwiche writtes; annotaciouns ſent out for Skim; þe pages drawen by MuPDF, PDFium or Poppler; copies linearized for þe web.</span></li>
  <li><span class="when">1.26.0–1.27.1<br>.xxviii.–.xxviiii. Nou.</span><span>Newe weyes þurgh a writ by þe keyborde (a ſigne of þe place, departynge in halues, lynkes by hir lettres); þe text ychoſen ſouȝt on þe web; þe tole Picture of an area; pages kut in þe file, and anoþer PDF leyd ouer or vnder hem; a barre for redynge; EPUB, MOBI, FB2, CBZ and XPS opened as PDFs; a page of help for euery page of Settings.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>.xxviiii. Nou.</span><span>Tables ſent out as Markdown or CSV; OCR wiþ a mannes owene wordes, and wiþ pages maad ſtreiȝt and clenſed firſt; wordes miſwriten vnderlyned in notes; SyncTeX wiþ LaTeX; ſcannes of text in blak and whit, fyue or ten tymes laſſe; a preue of acceſſibilitee; þe owene text, pictures and drawynges of þe page moeued and chaunged; queſtiouns aboute þe text ychoſen put to a model of langage on a mannes owene computour; PDFs from a ſcannere.</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>.xxviiii. Nou.</span><span>File &gt; Revert; þre, foure or ſixe pages ſyde by ſyde; a formule of LaTeX as a ſtampe; þe text of a page red by columpnes; Read aloud doon awey; þe ſetteres vp vſen Python 3.14 whan it is þere.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>.xxviiii. Nou.</span><span>OCR text in Grek, Cyrillik, Ebrew or Arabik kept, no lenger ſaued as poyntes; þe left panel cloſed by drawynge his bordure; ſwifter wiþ þouſandes of annotaciouns and in comparynge; þe merkes ſaued as a file of text and red bak from oon; ſcannes wiþ a pore OCR of biforn red aȝeyn; a mannes owene commentes ſet on a page wiþ þe riȝt botoun of þe mous; a page of contentes maad from þe merkes; Help &gt; What's new.</span></li>
  <li><span class="when">1.32.0–1.34.0<br>.xxviiii.–.xxx. Nou.</span><span>Þe wordes rekened; þe pictures and hir reſolucioun; a copie wiþ þe feeldes of his forme locked or vnlocked, or wiþouten his ſignatures; File &gt; This file (þe nexte or þe raþer PDF of þe folder, chaungynge of his name, caſtynge awey); pages from riȝt to left; þe keyes of euery comaundement in Settings &gt; Shortcuts; LaTeX, Pandoc and þe oþere engynes founden whan it is bigonne from þe rolle of þe deſke, and ſet in Settings &gt; Programs; ſondry files opened at ones, in tablettes; two fyngres pynched for enlargynge; Undo ſeiþ what it takeþ bak, and a notice vndooþ what was doon awey; þe book of þe vſere wiþinne þe engyn (Shift+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>.xxx. Nou.</span><span>Þe dialoges of copies and of ſendynges out remembren hir choys; a barre of toles Colour and width in Annotate; View &gt; Full screen for reading (Ctrl+F11), wiþ þe toles at honde; enlargynge in þe ful ſcreene of F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>.xxx. Nou.</span><span>Þe engyn abideþ in þe tray after File &gt; Quit, but ȝif it be ſet oþerwiſe; a ſmoþer enlargynge; pages drawen in þe litel pictures, and copied bitwene writtes; long werk ſheweþ how fer it is goon, and may be ſtynted.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>.i. Dec.</span><span>Snappynge whil men drawen; þe ſyde botoun of þe penne as a tole; botouns of þe barres of toles moeued wiþ Shift and a drawynge; briȝtneſſe, contraſte and gamma for faded ſcannes; copies in colours for redynge, or wiþ euery font ſet wiþinne; Watch a folder; View &gt; Zoom &gt; Read by columns (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>.i.–.ii. Dec.</span><span>Edit text kepeþ þe owene font, gretneſſe and colour of þe text, wiþinne þe margynes; ſondry merkes ychoſen at ones; þe keyes of Okular, Skim, Evince, Papers or SumatraPDF; writtes openen in þe mode Reden; nyne mo lyuerees of colours; þe firſte page ſonner; no mo ſetteres vp for Windows and macOS in þe ediciouns, whiche ben on GitHub oonly; writtes wiþ many lynkes openen ſonner.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>.ii. Dec.</span><span>File &gt; Open online PDF, and þe extenſioun of Firefox “Open in py-pdftools”, which may open euery PDF in it; Help &gt; Find a command ſekeþ in euery mode; a notice whan a writ ſeiþ þat it folweþ PDF/A, PDF/X, PDF/UA or PDF/E; Rename… in þe rolle of a tablet.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>.ii.–.iii. Dec.</span><span>Sites alwey left to Firefox, in þe opciouns of þe extenſioun; a Flatpak wiþ euery edicioun.</span></li>
  <li><span class="when">1.48.0<br>.iiii. Dec.</span><span>Text ychoſen and merked lettre by lettre; a columpne merked wiþ Alt and a drawynge; an enlumynynge and his note in oo ſtep; a merk moeued onto oþer text; newe ſettynges of firſt (rennynge bihynde, þe laſte ſeſſioun opened aȝeyn, tablettes).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>.iiii.–.v. Dec.</span><span>Files for emprentynge (PDF/X) kepen hir annotaciouns apart, and chaunges to hir pages aſken firſt; Apply redactions dooþ awey þe text vnder þe merkes of cancellacioun in þe writ þat is open, wiþ Undo; a countynge doun er þe extenſioun of Firefox open a PDF; ſcannynge doon awey.</span></li>
</ul>
