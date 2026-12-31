---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Biwriten, hyden, leef-tellen, leyen and reden by OCR PDF writtes in oon craft
permalink: /me/engynes/py-pdftools/
description: py-pdftools, a craft by Nicolás Vaughan for to biwrite, hyde, leef-telle, leye and rede by OCR PDF writtes, wiþ his wiſes, his heſte-lyne, how to ſetten it vp, and his verſiouns.
---

py-pdftools beteþ PDF writtes. It biwriteþ hem and hydeþ þat which ſhal nat be red, ſhifteþ þe leef-names of hir leues, hir heed-lynes, foot-lynes and water-merkes and þe rewe of hir leues, leyeþ hem for to be ſtamped, redeþ þe writynge of hir liȝt-taken leues, and ſhifteþ eek hir writynge and hir likneſſes hemſelf. It haþ a wyndowe and an heſte-lyne, boþe in Engliſſh and in Spaigniſſh, and it renneþ on Linux, Windows and macOS.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Bokes</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Book of þe brukere</a>
</div>

<dl class="facts">
  <dt>Verſioun</dt><dd>1.65.3 (þe .xxxi. day of Decembre, .mmxxvi.)</dd>
  <dt>Craftes</dt><dd>a wyndowe (<code>py-pdftools-gui</code>) and an heſte-lyne (<code>py-pdftools</code>)</dd>
  <dt>Face</dt><dd>Engliſſh and Spaigniſſh</dd>
  <dt>Writen in</dt><dd>Python, wiþ PyMuPDF, pikepdf, reportlab and PySide6 (Qt)</dd>
  <dt>Nedeþ</dt><dd>Python 3.14 or later (þe AppImage, þe Flatpak, þe pakkes and þe ſetteres vp ymaad for Windows and macOS bryngen wiþ hem al þat hem nedeþ); Ghostscript for PDF/A and PDF/X, tesseract for OCR, pyHanko for rekened tokenes</dd>
  <dt>Leue</dt><dd>GNU General Public License, verſioun 3 or later</dd>
  <dt>Welle-writ</dt><dd><a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## Whennes it cam

py-pdftools ſprong of ſixe craftes þat I hadde writen er þis, ech for oon kynde of werk on PDF writtes. Þei hadden growen ſyde by ſyde, and muche þei hadden in commune: þe ouerſettynge of þe face, þe ſettynges, þe turnynge into PDF/A and PDF/X, þe makynge of pakkes. Þe ſame writ, eek, wente ofte þurgh ſondry of hem: firſt biwriten, þanne hidde, þanne ȝeuen his leef-names, þanne leyd for to be ſtamped. And þerfore I broȝte hem togidre in Nouembre of .mmxxvi. Hir welle-writ was eft-writen into py-pdftools, ſo þat it nedeþ nat þat þei be ſet vp; ech of hem dwelleþ as it was, wiþ his owene hoord.

| Craft | What it bicam in py-pdftools |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | þe wiſe Biwriten (Annotate), and þe wyndowe itſelf: his leues, his litel likneſſes and his bordes |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | þe wiſe Hyden (Redact) |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | þe wiſe Leef-tellen (Foliate), and þe heſtes `labels`, `view`, `header-footer`, `watermark` and `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | þe wiſe Leyen (Impose), and þe heſtes vnder `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | þe wiſe OCR, and þe heſte `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Tools > Word index (þe fynder-tale of wordes), and þe heſte `find-words` |

A ſeuenþe, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), cam in al hool: it makeþ þe eft-writtes as PDF/A and PDF/X, and is no lenger ſet vp by itſelf. Writtes ymaad wiþ þe elder craftes ben red as biforn.

## Þe wiſes

A ſhelf at þe top of þe wyndowe (or Ctrl+1 to Ctrl+6) cheſeþ what þe wyndowe ſhal doon. Ech wiſe kepeþ his owene leyynge of ſhelues of toles and of bordes, eek þe nexte tyme þat þe craft is opened, and þere is oon tale for hem alle: Undo gooþ bak þurgh al þat was doon to þe writ, in what wiſe ſo it be.

- **Reden** (Read): þe leues and hir litel likneſſes, wiþ þe toles for to fynde, to goon þurgh þe leues and to make hem gretter or laſſe.
- **OCR**: tesseract redeþ þe writynge of þe liȝt-taken leues, and it is writen into þe writ, vnſeyn, vnder þe likneſſes of þe leues, ſo þat it may be founden, eft-writen and merked. Þe wordes of whiche tesseract was nat ſiker ben ſhewed biſyde hir likneſſes, for to be beted firſt. Leues liȝt-taken on ſyde or vp ſo doun may be turned, and þe ſikerer ſpeche-ſhapes of tesseract ben drawen doun from þe craft.
- **Hyden** (Redact): boxes ouer þat which ſhal be doon awey, drawen by honde, leyd ouer writynge, or founden by a ſekynge, wiþ tokenes of hydynge. Þei ben kept as þe owene hydynge-merkes of þe PDF, and no þing is doon awey til Apply redactions do awey þat which is vnder hem, in þe writ þat is open, after oon axynge; þe ende is fonded for any writynge ȝit redable vnder a box, and Undo bryngeþ al aȝeyn til þe writ be kept. Find covered text ſekeþ writynge þat ſemeþ oonly hidde, and is ȝit in þe writ vnder a blak box or a likneſſe.
- **Biwriten** (Annotate): liȝtynges, notes, boxes of writynge, ſhapes, drawynges, lynkes and ſtampes (þe wonted ones, and a mannes owene ſtampes, ymaad of a likneſſe or of a leef), writen as wonted PDF annotaciouns, wiþ a bord þat telleþ hem, ſekeþ, ſifteþ and ſetteþ hem in rewe.
- **Leef-tellen** (Foliate): leef-names (Romayn tales, folios, fore-ſettynges), heed-lynes and foot-lynes wiþ Bates tales, water-merkes, þe ſiȝte whan þe writ is opened, and þe rewe of þe leues, alle ſhewed as ſoone as þei ben maad.
- **Leyen** (Impose): litel bokes, many leues on oon ſyde of þe ſheete, oon leef ofte ſet aȝeyn, bledes and keruynge-merkes, rewes and ſhrynes þat ben waited, yſeyn er þei be kept or doon.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in þe wiſe Biwriten" loading="lazy">
  <figcaption>Þe wiſe Biwriten.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_en.webp" | relative_url }}" alt="py-pdftools in þe wiſe Hyden, wiþ a box ouer a lyne" loading="lazy">
  <figcaption>Þe wiſe Hyden: a box ouer a lyne, ſet on euery leef from þe ſecounde forþ.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_en.webp" | relative_url }}" alt="py-pdftools in þe wiſe Leef-tellen, wiþ þe ſtrecches of þe leef-names" loading="lazy">
  <figcaption>Þe wiſe Leef-tellen: no name on þe leef of þe title, þanne 1, 2, 3, and þe name in þe foot-lyne.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_en.webp" | relative_url }}" alt="py-pdftools in þe wiſe Leyen, makynge a litel book" loading="lazy">
  <figcaption>Þe wiſe Leyen: a litel book.</figcaption>
</figure>

## Ouer and aboue þe ſixe craftes

py-pdftools dooþ eek muche þat noon of þe elder craftes dide:

- it filleþ fille-leues, wiþ hir tales and hir dayes fonded and hir tales rekened wiþouten JavaScript, and ſendeþ out and bryngeþ in hir wordes (JSON, CSV, XFDF, FDF);
- it tokneþ writtes wiþ a digital ID, ſeyn or nat, and fondeþ hir tokenes: wheþer ech be hool and trewe, who tokned, and what was ſhifted after it;
- it ſheldeþ writtes wiþ derne wordes, lokked in derne rune by AES-256;
- it beteþ bok-merkes and lynkes, and telleþ, openeþ and eekeþ writtes ybounde inne;
- it knytteþ togidre writtes, or ſom of hir leues, makeþ PDFs of likneſſes, cleueþ writtes (after euery ſo many leues, at hir bok-merkes, or by hir mikelneſſe), and ſetteþ leues in rewe in a net of grete litel likneſſes;
- it ſendeþ out leues as likneſſes, þe likneſſes of þe writ, or his writynge (Markdown, HTML or pleyn writynge), and makeþ laſſe eft-writtes, or eft-writtes as an oþer verſioun of PDF;
- it ſhifteþ þe leef itſelf: his writynge, likneſſes and drawynges may be moeued, maad gretter or laſſe, hewed newe, doon awey, or oþere ſet in hir ſtede, and Edit text writeþ wordes newe in þe owene ſtaf-ſhap, mikelneſſe and hewe of þe writynge;
- it meteþ two PDFs leef by leef, and renneþ þe ſame ſteppes (OCR, an heed-lyne, a water-merk, a laſſe mikelneſſe, PDF/A) on many writtes at ones;
- it fyndeþ þe leues where ech word of a rewe ſheweþ, by hir leef-names, as lynes redy for þe fynder-tale of a book.

Þe wyndowe openeþ writtes in flappes, may ſhewe two ſyde by ſyde, and haþ a ſwift ſekynge þat fyndeþ at euery lettre þat is writen. It may abyde, rennynge bihynde, wiþ a token in þe tray, ſo þat writtes openen anon.

Syn verſioun 1.43.0, File &gt; Open online PDF draweþ doun a PDF from his webbe-ſtede and openeþ it, after a ſekynge by ClamAV ȝif Settings &gt; Documents axe it. An eekynge of Firefox, “Open in py-pdftools”, eekeþ *Open link in py-pdftools* to þe cheſynge-rewe of lynkes, and a knop þat openeþ þe PDF ſhewed in þe flappe. Þe eekynge ȝeueþ þe webbe-ſtede of þe PDF to py-pdftools, whos wyndowe draweþ it doun; oonly whan þe webbe-ſtede ȝeueþ nat þe PDF wiþouten þe webbe-redere (a leef where men moten entren by hir name) draweþ Firefox it doun, wiþ þe cookies of þe webbe-ſtede, and takeþ it to a litel brigge ſet vp wiþ þe craft, which openeþ it in þe wyndowe. A ſettynge of þe eekynge, *Open every PDF in py-pdftools*, openeþ þere euery PDF þat a flappe ſholde ſhewe, ſaue þo of þe webbe-ſtedes writen on his leef of cheſynges (oon by lyne, wiþ `*` for any deel of a name, as `*annas*`), whiche Firefox ſheweþ. Þe eekynge, ytokned by Mozilla, comeþ wiþ þo forþ-ſendynges in which it was ſhifted, and þe biwritynges of þe oþere tellen which of hem haþ þe neweſte; it werkeþ wiþ Firefox from þe pakkes of þe deel or from Mozilla, nat wiþ þe Snap ne þe Flatpak, whiche mowe nat bigynne craftes wiþoute hir box.

## Þe heſte-lyne

Þe heſtes comen in flokkes, and `py-pdftools COMMAND -h` vnfoldeþ ech of hem:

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

`py-pdftools pdf2iso` is þe owene heſte-lyne of pdf2iso, and `py-pdftools completion bash|fish|zsh` writeþ out a fulfillynge writ for þe ſhelle.

## How to ſetten it vp

Euery forþ-ſendynge is on [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases). Euery writ and euery tagge is ytokned wiþ þe ſame keye, and ech forþ-ſendynge haþ þe tale-tokenes of his writtes.

| Ground | How |
|---|---|
| Windows, macOS | a ſettere vp ymaad on þat ground from þe welle-writ, wiþ `tools/bundle-installer.py` (þe README ſeiþ how) |
| Fedora 45 and later | `sudo dnf copr enable nivaca/py-pdftools`, þanne `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 and later | þe `.deb` of a forþ-ſendynge, or myn APT hoord, ytokned, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Any Linux | þe AppImage, which bryngeþ wiþ it his owene Python, Qt and bok-hoordes |
| Any Linux | a Flatpak bilt of þe welle-writ, wiþ `tools/bundle-flatpak.py` (þe README ſeiþ how; 1.65.2 was þe laſte forþ-ſendynge þat hadde oon), on þe Freedesktop rennynge-ground, which Flatpak feccheþ from Flathub; þanne `flatpak run io.github.nivaca.py-pdftools` (in his box it may nat reche LaTeX, Tesseract, Ghostscript and oþere craftes ſet vp wiþoute it) |
| Linux, macOS, Windows | þe writtes for to ſetten it vp in þe welle-writ (`install/install.sh`, `install\install.bat`), wiþ Python 3.14 or later |
| From þe welle-writ | `uv run py-pdftools-gui`, wiþ [uv](https://docs.astral.sh/uv/) |

## Writtes þerof

- Þe book of þe brukere, in PDF, wiþ likneſſes of þe wyndowe and of his axynge-wyndowes: [Engliſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf).
- Þe README: [Engliſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md).
- [How py-pdftools was maad](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPTION.md), and þe [tale of ſhiftes](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md).

## Verſiouns

py-pdftools is yong: his firſte verſioun cam forþ þe .xviiii. day of Nouembre, .mmxxvi. Here ben þe chief ſteppes ſiþ þat tyme; þe [tale of ſhiftes](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md) haþ euery verſioun.

<ul class="history">
  <li><span class="when">0.1.0<br>.xviiii. Nou.</span><span>py-annotate, py-redact, py-foliation and py-imposition in oon wyndowe and oon heſte-lyne, in Engliſſh and Spaigniſſh.</span></li>
  <li><span class="when">0.2.0</span><span>Fyue wiſes, in þe rewe of þe werk on a writ (Reden, Hyden, Biwriten, Leef-tellen, Leyen), ech wiþ his owene leyynge of þe wyndowe; pdf2iso broȝt in.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>.xx. Nou.</span><span>OCR, from py-pdfocr, and þanne þe wiſe OCR; cheſynge of writynge; rennynge bihynde.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>.xx. Nou.</span><span>Bok-merkes, lynkes, flappes and a ſiȝte cloue in two; fyndynge of couered writynge; derne wordes; knyttynge togidre of writtes, and PDFs of likneſſes; laſſe eft-writtes, fille-leues and rekened tokenes.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>.xxi. Nou.</span><span>Þe cheſynge-rewes in flokkes; a ſwifter bigynnynge, wiþ þe craft bigonne wiþ þe ſittynge; goynge þurgh þe leues, and þe owenneſſes of a writ.</span></li>
  <li><span class="when">1.8.0</span><span>Þe fynder-tale of wordes, from pdf-word-finder: þe ſixte craft.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>.xxiii. Nou.</span><span>Writtes ybounde inne; a cheſynge-rewe Tools, wiþ þe ſortere of leues, ſteppes ronne on ſondry writtes and þe tale of ſhiftes; a mannes owene ſtampes; þe ſekynge as ȝe writen.</span></li>
  <li><span class="when">1.13.0</span><span>A cheſynge-rewe Find, wiþ euery ſekynge, in euery wiſe.</span></li>
  <li><span class="when">1.14.0<br>.xxiiii. Nou.</span><span>Toknynge by rekened token, in þre pleyn ſteppes, wiþ a digital ID maad in þe axynge-wyndowe ȝif þere be noon.</span></li>
  <li><span class="when">1.15.0<br>.xxiiii. Nou.</span><span>Euery ſekynge as ſwift as þe ſekynge as ȝe writen: ech leef red ones, into oon fynder-tale of þe writ.</span></li>
  <li><span class="when">1.16.0<br>.xxv. Nou.</span><span>Setteres vp for Windows and macOS þat neden noon oþer þing; þe cheſynge-rewe Annotate in ſmale rewes; a token for annotaciouns; annotaciouns redable on grete liȝt-taken leues.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>.xxv. Nou.</span><span>Eft-writtes wiþ þe leues as likneſſes; Close document (Ctrl+W) ſhetteþ þe writ, nat þe craft; laſſe eft-writtes þat kepen euery hewe; redynge aloud wiþ þe ſteuene of þe ground; foure mo hewynges, and a cheſynge of tokenes.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>.xxvi.–.xxvii. Nou.</span><span>Þe annotaciouns kept, ȝif a man wol, in a writ of hir owene biſyde þe PDF, which þanne dwelleþ riȝt as it was; þe notes of Skim broȝt in; annotaciouns þrongen flat into þe leef, wiþ hir notes in þe rym; leues eft-writen or moeued to a newe PDF; leues drawen and ſhewed aȝeyn ſwifter.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>.xxvii.–.xxviii. Nou.</span><span>Wiþ Pandoc, þe annotaciouns and þe writynge of þe leues ſent out as Word, ODT, EPUB, HTML or LaTeX, and newe PDFs maad from ſwiche writtes; annotaciouns ſent out for Skim; þe leues drawen by MuPDF, PDFium or Poppler; eft-writtes ſtreiȝt-leyd for þe webbe.</span></li>
  <li><span class="when">1.26.0–1.27.1<br>.xxviii.–.xxviiii. Nou.</span><span>Newe weyes þurgh a writ by þe keyborde (a token of þe ſtede, cleuynge in halues, lynkes by hir lettres); þe writynge ychoſen ſouȝt on þe webbe; þe tole Picture of an area; leues kut in þe writ, and an oþer PDF leyd ouer or vnder hem; a ſhelf for redynge; EPUB, MOBI, FB2, CBZ and XPS opened as PDFs; a leef of helpe for euery leef of Settings.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>.xxviiii. Nou.</span><span>Tables ſent out as Markdown or CSV; OCR wiþ a mannes owene wordes, and wiþ leues maad ſtreiȝt and clenſed firſt; wordes myſwriten vnderlyned in notes; SyncTeX wiþ LaTeX; liȝt-takynges of writynge in blak and whit, fyue or ten tymes laſſe; a fondynge of eþe redynge for alle; þe owene writynge, likneſſes and drawynges of þe leef moeued and ſhifted; axynges aboute þe writynge ychoſen put to a ſpeche-ſhap on a mannes owene rekenere; PDFs from a liȝt-takere.</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>.xxviiii. Nou.</span><span>File &gt; Revert; þre, foure or ſixe leues ſyde by ſyde; a LaTeX rekenynge-ſhap as a ſtampe; þe writynge of a leef red by ſtrakes; Read aloud doon awey; þe ſetteres vp vſen Python 3.14 whan it is þere.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>.xxviiii. Nou.</span><span>OCR writynge in Grek, Cyrillik, Ebrew or Arabik kept, no lenger kept as prikkes; þe left bord ſhet by drawynge his egge; ſwifter wiþ þouſandes of annotaciouns and in metynge; þe bok-merkes kept as a writ of writynge and red bak from oon; liȝt-takynges wiþ a pore OCR of biforn red aȝeyn; a mannes owene notes ſet on a leef wiþ þe riȝt knop of þe mous; a leef of what is wiþinne, maad from þe bok-merkes; Help &gt; What's new.</span></li>
  <li><span class="when">1.32.0–1.34.0<br>.xxviiii.–.xxx. Nou.</span><span>Þe wordes told; þe likneſſes and hir ſharpneſſe; an eft-writ wiþ þe feeldes of his fille-leef lokked or vnlokked, or wiþouten his tokenes; File &gt; This file (þe nexte or þe raþer PDF of þe ſhryne, newe nempnynge, caſtynge awey); leues from riȝt to left; þe keyes of euery heſte in Settings &gt; Shortcuts; LaTeX, Pandoc and þe oþere craftes founden whan it is bigonne from þe cheſynge-rewe of þe deſke, and ſet in Settings &gt; Programs; ſondry writtes opened at ones, in flappes; two fyngres nyped for enlargynge; Undo ſeiþ what it takeþ bak, and a warnynge vndooþ what was doon awey; þe book of þe brukere wiþinne þe craft (Shift+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>.xxx. Nou.</span><span>Þe axynge-wyndowes of eft-writtes and of ſendynges out han in mynde hir cheſynge; a ſhelf of toles Colour and width in Annotate; View &gt; Full screen for reading (Ctrl+F11), wiþ þe toles at honde; enlargynge in þe ful ſhewe-glas of F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>.xxx. Nou.</span><span>Þe craft abideþ in þe tray after File &gt; Quit, but ȝif it be ſet oþerwiſe; a ſmoþer enlargynge; leues drawen in þe litel likneſſes, and eft-writen bitwene writtes; long werk ſheweþ how fer it is goon, and may be ſtynted.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>.i. Dec.</span><span>Snappynge whil men drawen; þe ſyde knop of þe penne as a tole; knoppes of þe ſhelues of toles moeued wiþ Shift and a drawynge; briȝtneſſe, contraſte and gamma for faded liȝt-takynges; eft-writtes in hewes for redynge, or wiþ euery ſtaf-ſhap ſet wiþinne; Watch a folder; View &gt; Zoom &gt; Read by columns (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>.i.–.ii. Dec.</span><span>Edit text kepeþ þe owene ſtaf-ſhap, mikelneſſe and hewe of þe writynge, wiþinne þe rymes; ſondry bok-merkes ychoſen at ones; þe keyes of Okular, Skim, Evince, Papers or SumatraPDF; writtes openen in þe wiſe Reden; nyne mo hewynges; þe firſte leef ſonner; no mo ſetteres vp for Windows and macOS in þe forþ-ſendynges, whiche ben on GitHub oonly; writtes wiþ many lynkes openen ſonner.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>.ii. Dec.</span><span>File &gt; Open online PDF, and þe eekynge of Firefox “Open in py-pdftools”, which may open euery PDF in it; Help &gt; Find a command ſekeþ in euery wiſe; a warnynge whan a writ ſeiþ þat it folweþ PDF/A, PDF/X, PDF/UA or PDF/E; Rename… in þe cheſynge-rewe of a flappe.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>.ii.–.iii. Dec.</span><span>Webbe-ſtedes alwey left to Firefox, in þe cheſynges of þe eekynge; a Flatpak wiþ euery forþ-ſendynge.</span></li>
  <li><span class="when">1.48.0<br>.iiii. Dec.</span><span>Writynge ychoſen and merked lettre by lettre; a ſtrake merked wiþ Alt and a drawynge; a liȝtynge and his note in oon ſtep; a merk moeued onto oþer writynge; newe ſettynges of firſt (rennynge bihynde, þe laſte ſittynge opened aȝeyn, flappes).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>.iiii.–.v. Dec.</span><span>Writtes for ſtampynge (PDF/X) kepen hir annotaciouns apart, and ſhiftes to hir leues axen firſt; Apply redactions dooþ awey þe writynge vnder þe hydynge-merkes in þe writ þat is open, wiþ Undo; a tellynge doun er þe eekynge of Firefox open a PDF; liȝt-takynge doon awey.</span></li>
  <li><span class="when">1.52.0<br>.viiii. Dec.</span><span>Settings &gt; Scrolling: þe ſpede and þe glydynge of þe whele of þe mous, þat may goon þe faſter whan men turne it faſt, and of þe touchpad, þat may glyde forþ after þe fyngres ben lift; þe whele at his riȝt ſpede on Wayland.</span></li>
  <li><span class="when">1.53.0<br>.x. Dec.</span><span>Þe ſikerneſſe of it ſouȝt þurgh: writtes turned into PDF mowe no lenger rede oþere writtes ne þe world-nette, þe eekynge of Firefox takeþ oonly trewe PDF, derne wordes ſtonden nat on þe heſte-lyne, writtes þat ben kept holden hir leue as it was, and þe text of a writ is euere ſhewed as pleyn text.</span></li>
  <li><span class="when">1.54.0<br>.xi. Dec.</span><span>Settings &gt; Documents &gt; Default tool, þe tole wiþ which a writ openeþ, and to which Escape gooþ aȝeyn; text choſen in þe riȝte rewe on leues kept on hir ſide, as leues taken by liȝt wiþ OCR ofte ben; bettre eft-writtes for ſmale ſhewe-glaſſes of ſwiche leues.</span></li>
  <li><span class="when">1.55.0–1.56.0<br>.xiii. Dec.</span><span>Laſſe eft-writtes þat kepen likneſſes ſharpe þere þei ben ſhewed gretter, and likneſſes in blak and whit wiþouten loſſe; longe werk (laſſe eft-writtes, OCR, hydynges, ſteppes doon on many writtes) nempneþ þe ſteppe þat it is inne, wiþ a barre þat telleþ al þe werk and þe tyme þat ȝet lakkeþ.</span></li>
  <li><span class="when">1.57.0–1.59.0<br>.xiii.–.xv. Dec.</span><span>Swifter: a writ openeþ ſoner, þe leues in ſiȝte firſt, and wiþ þouſandes of annotaciouns it openeþ and walkeþ ſmoþe; þe craft bigynneþ ſoner, and a writ opened from þe kepere of writtes ſheweþ his firſte leef in þe þridde deel of þe tyme; þe eekynge of Firefox haþ a verſioun of his owene.</span></li>
  <li><span class="when">1.60.0–1.62.0<br>.xvi.–.xvii. Dec.</span><span>View &gt; Page layout &gt; Single-page view and Page by page, wiþ þe ſettynge of þe leues in vſe ſhewed in þe lyne of þe ſtaat; a fuller cheſynge-rewe in þe tray, wiþ Open…, þe writtes opened laſt and Settings…; Tools &gt; Word index draweþ his tellynge newe anon, wiþ þe wordes in bolde and ech ſtede liȝted.</span></li>
  <li><span class="when">1.63.0–1.64.0<br>.xvii. Dec.</span><span>Writtes of Word 97-2003 (.doc) ben maad PDFs eek, and writtes ben maad PDFs in half þe tyme; annotaciouns þrongen flat into þe leef kepen how þei loken; þe AppImage openeþ on groundes wiþouten þe bok-hoordes of X11 þat Qt nedeþ.</span></li>
  <li><span class="when">1.65.0–1.65.3<br>.xxx.–.xxxi. Dec.</span><span>Writtes openen ſoner and wyndowes ben maad ſwifter; a writ opened from þe kepere of writtes comeþ biforn þe oþere wyndowes on Wayland; wiþ PyMuPDF 2.3, ſhapes and boxes of writynge ſhrynken no more at ech kepynge; a PDF þat is ȝit in writynge (by LaTeX, or drawen doun) ne makeþ þe wyndowe faile no more; from 1.65.3 forþ þe forþ-ſendynges han no Flatpak, but it may ben bilt of þe welle-writ.</span></li>
</ul>
