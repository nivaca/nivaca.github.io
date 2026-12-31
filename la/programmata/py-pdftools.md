---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Volumina PDF vno programmate annotare, expungere, foliare, imponere et per OCR legere
permalink: /la/programmata/py-pdftools/
description: py-pdftools, programma a Nicolao Vaughan ſcriptum ad volumina PDF annotanda, expungenda, folianda, imponenda et per OCR legenda; modi eius, linea mandatorum, quomodo inſtituatur, et editiones eius.
---

py-pdftools volumina PDF tractat. Ea annotat et expungit, titulos paginarum, capita et calces, ſigna aquatica et ordinem paginarum mutat, ad impreſſionem imponit, textum paginarum in imagines tranſlatarum legit, et ipſum textum imagineſque eorum mutat. Feneſtram et lineam mandatorum habet, que ambe Anglice et Hiſpanice loquuntur, et in Linux, Windows et macOS currit.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Libri</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Manuale</a>
</div>

<dl class="facts">
  <dt>Editio</dt><dd>1.65.2 (die XXXI menſis Decembris anni MMXXVI)</dd>
  <dt>Programmata</dt><dd>feneſtra (<code>py-pdftools-gui</code>) et linea mandatorum (<code>py-pdftools</code>)</dd>
  <dt>Facies</dt><dd>Anglica et Hiſpanica</dd>
  <dt>Scriptum</dt><dd>lingua Python, cum PyMuPDF, pikepdf, reportlab et PySide6 (Qt)</dd>
  <dt>Requirit</dt><dd>Python 3.14 aut recentiorem (AppImage, Flatpak, faſciculi et inſtitutores pro Windows et macOS facti ſecum ferunt quod eis opus eſt); Ghostscript ad PDF/A et PDF/X, tesseract ad OCR, pyHanko ad ſubſcriptiones numerales</dd>
  <dt>Licentia</dt><dd>GNU General Public License, verſio 3 aut poſterior</dd>
  <dt>Fontes</dt><dd>in <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## Vnde ortum ſit

py-pdftools ex ſex programmatis creuit que antea ſcripſeram, ſingulis ad vnum genus laboris in voluminibus PDF deſtinatis. Pariter creuerant, et multa communia habebant: tranſlationem faciei, optiones, conuerſionem in PDF/A et PDF/X, confectionem faſciculorum. Idem preterea volumen ſepe per plura eorum tranſibat: annotabatur, deinde expungebatur, deinde titulis paginarum inſtruebatur, deinde ad impreſſionem imponebatur. Itaque ea menſe Nouembri anni MMXXVI in vnum coegi. Fontes eorum in py-pdftools tranſcripti ſunt, ita vt py-pdftools ea inſtituta non requirat; ſingula autem vt erant manent, quodque cum repoſitorio ſuo.

| Programma | Quid in py-pdftools factum ſit |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | modus Annotare (Annotate), et ipſa feneſtra: pagine, imaguncule et tabule laterales eius |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | modus Expungere (Redact) |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | modus Foliare (Foliate), et mandata `labels`, `view`, `header-footer`, `watermark` et `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | modus Imponere (Impose), et mandata ſub `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | modus OCR, et mandatum `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Inſtrumenta > Index vocum (Tools > Word index), et mandatum `find-words` |

Septimum, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), totum receptum eſt: exemplaria PDF/A et PDF/X facit, nec iam ſeorſum inſtituitur. Volumina per priora programmata facta vt antea leguntur.

## Modi

Series bullarum in ſumma feneſtra (vel Ctrl+1 vſque ad Ctrl+6) eligit quid feneſtra faciat. Quiſque modus ſuam tabularum inſtrumentorum et tabularum lateralium diſpoſitionem ſeruat, etiam proxima vice qua programma aperitur, et vna eſt hiſtoria omnium: mandatum Reuocare (Undo) omnia que in volumine facta ſunt, in quolibet modo, retro percurrit.

- **Legere** (Read): pagine et imaguncule earum, cum inſtrumentis ad querendum, ad paginas percurrendas et ad amplificandum.
- **OCR**: tesseract textum paginarum in imagines tranſlatarum legit, eumque in volumine ſub imaginibus paginarum inuiſibilem ſcribit, vt inueniri, exſcribi et notari poſſit. Voces de quibus tesseract dubitauit iuxta imagines ſuas oſtenduntur, vt prius corrigantur. Pagine tranſuerſe aut inuerſe tranſlate erigi poſſunt, et notitie linguarum accuratiores quibus tesseract vtitur ab ipſo programmate ex rete orbis terrarum deducuntur.
- **Expungere**: quadra ſuper ea que tollenda ſunt, vel manu ducta, vel ſuper textum poſita, vel per inquiſitionem inuenta, cum notis expunctionis. Vt ſigna expunctionis ipſius PDF ſeruantur, et nichil tollitur donec mandatum Apply redactions ea que ſub eis ſunt in ipſo volumine aperto tollat, poſt vnam interrogationem; deinde probatur num ſub aliquo quadro textus adhuc legi poſſit, et mandatum Undo omnia reſtituit priuſquam volumen ſeruetur. Mandatum Quere textum tectum (Find covered text) textum querit qui expunctus tantum videtur, ſed in volumine ſub quadro nigro vel imagine adhuc latet.
- **Annotare**: illuminationes, commentaria, quadra textus, figure, delineationes, nexus et ſigilla (ſiue vſitata, ſiue propria ex imagine vel pagina facta), vt annotationes PDF vſitate ſcripta, cum tabula laterali que eas enumerat, querit, cribrat et ordinat.
- **Foliare**: tituli paginarum (numeri Romani, numeri foliorum, prefixa), capita et calces cum numeris Bates, ſigna aquatica, aſpectus quo volumen aperitur, et ordo paginarum, que omnia ſtatim ac fiunt oſtenduntur.
- **Imponere**: libelli, plures pagine in vna facie, diſpoſitiones repetite, margines excedentes et note ſectionis, ſeries et capſe vigilate, que omnia, antequam ſeruentur vel adhibeantur, inſpici poſſunt.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in modo Annotare" loading="lazy">
  <figcaption>Modus Annotare.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_en.webp" | relative_url }}" alt="py-pdftools in modo Expungere, cum quadro ſuper lineam" loading="lazy">
  <figcaption>Modus Expungere: quadrum ſuper lineam, quod in omnibus paginis a ſecunda deinceps ponitur.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_en.webp" | relative_url }}" alt="py-pdftools in modo Foliare, cum interuallis titulorum paginarum" loading="lazy">
  <figcaption>Modus Foliare: nullus titulus in frontiſpicio, deinde 1, 2, 3, et titulus in calce pagine.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_en.webp" | relative_url }}" alt="py-pdftools in modo Imponere, libellum conficiens" loading="lazy">
  <figcaption>Modus Imponere: libellus.</figcaption>
</figure>

## Vltra ſex programmata

py-pdftools multa quoque facit que nullum ex prioribus programmatis faciebat:

- formulas implet, numeris et diebus earum probatis et ſummis ſine JavaScript computatis, et valores earum exportat et importat (JSON, CSV, XFDF, FDF);
- volumina ſubſcriptione numerali obſignat, teſtimonio numerali adhibito, ſiue viſibiliter ſiue non, et ſubſcriptiones eorum probat: num queque integra et valida ſit, quis ſubſcripſerit, et quid poſt eam mutatum ſit;
- volumina verbis arcanis munit, cifris AES-256 clauſa;
- ſignacula et nexus tractat, et volumina adiuncta enumerat, aperit et addit;
- volumina, vel quaſdam eorum paginas, in vnum coniungit, volumina PDF ex imaginibus conficit, volumina diuidit (poſt certum numerum paginarum, ad eorum ſignacula, vel ſecundum magnitudinem), et paginas in reticulo magnarum imaguncularum ordinat;
- paginas vt imagines, imagines voluminis, vel textum eius (Markdown, HTML vel textum ſimplicem) exportat, et exemplaria minora facit, vel exemplaria in alia verſione PDF;
- duo volumina PDF paginatim comparat, et eoſdem gradus (OCR, caput pagine, ſignum aquaticum, magnitudinem minorem, PDF/A) in multis voluminibus ſimul exſequitur;
- ipſam paginam mutat: textus, imagines et delineationes eius moueri, maiores minoreſue fieri, colore mutari, deleri vel commutari poſſunt, et Edit text verba reſcribit eadem forma litterarum, magnitudine et colore ipſius textus;
- paginas, titulis ſuis deſignatas, inuenit in quibus ſingule voces alicuius indicis apparent, eaſque in lineis ad indicem libri paratis reddit.

Feneſtra volumina in ſchedulis aperit, duo iuxta poſita oſtendere poteſt, et inquiſitionem celerem habet que ad quamque litteram ſcriptam inuenit. In occulto currens manere poteſt, cum inſigni in area notitiarum, vt volumina ſtatim aperiantur.

Ab editione 1.43.0, File &gt; Open online PDF volumen PDF ex inſcriptione ſua in rete deducit et aperit, prius per ClamAV inſpectum ſi Settings &gt; Documents id poſtulat. Additamentum Firefox, “Open in py-pdftools”, tabelle nexuum addit *Open link in py-pdftools* et bullam que PDF in ſchedula oſtenſum aperit. Additamentum inſcriptionem voluminis PDF programmati py-pdftools tradit, cuius feneſtra id deducit; ſolum cum ſitus PDF niſi per nauigatrum non prebet (cum nomine ſuo ingrediendum eſt), Firefox ipſe volumen deducit, cum cruſtulis ſitus, et paruo ponti tradit, qui cum programmate inſtituitur et volumen in feneſtra aperit. Optio additamenti, *Open every PDF in py-pdftools*, ibi aperit omne PDF quod ſchedula mox oſtenſura eſt, preter ea ſituum qui in pagina optionum eius enumerantur (ſinguli in ſingulis lineis, cum `*` pro qualibet nominis parte, vt `*annas*`), que Firefox ipſe oſtendit. Additamentum, a Mozilla obſignatum, cum eis editionibus prebetur in quibus mutatum eſt, et note ceterarum docent que recentiſſimum habeat; valet in Firefox ex faſciculis diſtributionis vel a Mozilla prebito, non in eo quod per Snap vel Flatpak inſtitutum eſt, quod programmata extra capſam ſuam excitare non poteſt.

## Linea mandatorum

Mandata in genera diſtribuuntur, et `py-pdftools COMMAND -h` quodque explicat:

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

`py-pdftools pdf2iso` eſt ipſa linea mandatorum programmatis pdf2iso, et `py-pdftools completion bash|fish|zsh` ſcriptum completionis pro teſta imprimit.

## Quomodo inſtituatur

Omnes editiones in [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases) inueniuntur. Omne volumen et omnis nota eadem claue obſignantur, et quelibet editio ſummas probatorias voluminum ſuorum habet.

| Regimen | Quomodo |
|---|---|
| Windows, macOS | inſtitutor in ipſo regimine ex fontibus factus, per `tools/bundle-installer.py` (README docet quomodo) |
| Fedora 45 et poſteriores | `sudo dnf copr enable nivaca/py-pdftools`, deinde `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 et poſteriores | faſciculus `.deb` alicuius editionis, vel meum repoſitorium APT obſignatum, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Quodlibet regimen Linux | AppImage, quod proprium Python, Qt et bibliothecas ſecum fert |
| Quodlibet regimen Linux | Flatpak ex fontibus factum, per `tools/bundle-flatpak.py` (README docet quomodo; editio 1.65.2 vltima id habuit), quod fundamento communi Freedesktop innititur, ab ipſo Flatpak ex Flathub petito; deinde `flatpak run io.github.nivaca.py-pdftools` (ex capſa ſua LaTeX, Tesseract, Ghostscript aliaque programmata extra eam inſtituta non attingit) |
| Linux, macOS, Windows | ſcripta inſtituendi in fontibus (`install/install.sh`, `install\install.bat`), cum Python 3.14 aut recentiore |
| Ex fontibus | `uv run py-pdftools-gui`, cum [uv](https://docs.astral.sh/uv/) |

## De programmate ſcripta

- Manuale vſuarii, in forma PDF, cum imaginibus feneſtre et feneſtrellarum eius: [Anglice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf), [Hiſpanice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf).
- README: [Anglice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md), [Hiſpanice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md).
- [Quomodo py-pdftools factum ſit](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPTION.md) (Anglice), et [index mutationum](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md).

## Editiones

py-pdftools recens eſt: prima eius editio die XIX menſis Nouembris anni MMXXVI prodiit. Hic precipui gradus ex eo tempore; [index mutationum](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md) omnes editiones habet.

<ul class="history">
  <li><span class="when">0.1.0<br>XIX Nou.</span><span>py-annotate, py-redact, py-foliation et py-imposition in vna feneſtra et vna linea mandatorum, Anglice et Hiſpanice.</span></li>
  <li><span class="when">0.2.0</span><span>Quinque modi, ſecundum ordinem laboris in volumine (Legere, Expungere, Annotare, Foliare, Imponere), quiſque cum ſua feneſtre diſpoſitione; pdf2iso receptum.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>XX Nou.</span><span>OCR, ex py-pdfocr, et deinde modus OCR; electio textus; programma in occulto currens.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>XX Nou.</span><span>Signacula, nexus, ſchedule et aſpectus diuiſus; inquiſitio textus tecti; verba arcana; voluminum coniunctio et volumina PDF ex imaginibus; exemplaria minora, formule et ſubſcriptiones numerales.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>XXI Nou.</span><span>Tabelle in genera diſtribute; initium celerius, programmate ſimul cum ſeſſione excitato; nauigatio per paginas et proprietates voluminis.</span></li>
  <li><span class="when">1.8.0</span><span>Index vocum, ex pdf-word-finder: ſextum programma.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>XXIII Nou.</span><span>Volumina adiuncta; tabella Inſtrumenta, cum ordinatore paginarum, gradibus in pluribus voluminibus exſecutis et hiſtoria mutationum; ſigilla propria; inquiſitio dum ſcribitur.</span></li>
  <li><span class="when">1.13.0</span><span>Tabella Quere (Find), cum omni inquiſitione, in omni modo.</span></li>
  <li><span class="when">1.14.0<br>XXIV Nou.</span><span>Volumina ſubſcriptione numerali obſignata, tribus ſimplicibus gradibus, cum teſtimonio numerali in feneſtrella facto ſi nullum adeſt.</span></li>
  <li><span class="when">1.15.0<br>XXIV Nou.</span><span>Omnis inquiſitio tam celeris quam inquiſitio dum ſcribitur: ſingulis paginis ſemel in vnum voluminis indicem lectis.</span></li>
  <li><span class="when">1.16.0<br>XXV Nou.</span><span>Inſtitutores pro Windows et macOS quibus nichil aliud opus eſt; tabella Annotare (Annotate) in tabellas minores diuiſa; ſignum commentariorum; annotationes legibiles in paginis magnis in imagines tranſlatis.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>XXV Nou.</span><span>Exemplaria cum paginis in imagines tranſlatis; volumen, non programma, per Close document (Ctrl+W) clauſum; exemplaria minora que omnes colores ſeruant; textus voce regiminis recitatus; quattuor noua colorum exemplaria et inſignia eligenda.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>XXVI–XXVII Nou.</span><span>Annotationes, ſi placet, in volumine proprio iuxta PDF ſeruate, quod tunc ſicut erat manet; commentaria Skim importata; annotationes pagine infixe (Flatten annotations), commentariis in margine ſcriptis; pagine in PDF nouum tranſcripte vel tranſpoſite; pagine celerius picte et iterum oſtenſe.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>XXVII–XXVIII Nou.</span><span>Per Pandoc, annotationes et textus paginarum vt volumina Word, ODT, EPUB, HTML vel LaTeX exportata, et PDF noua ex talibus voluminibus facta; annotationes pro Skim exportate; pagine per MuPDF, PDFium vel Poppler picte; exemplaria que in rete citius oſtenduntur.</span></li>
  <li><span class="when">1.26.0–1.27.1<br>XXVIII–XXIX Nou.</span><span>Noue vie voluminis clauiatura percurrendi (ſignum loci, diuiſio per dimidium, nexus per litteras ſuas); textus ſelectus in rete queſitus; inſtrumentum Imago partis (Picture of an area); pagine in ipſo volumine reciſe, et aliud PDF ſuper eas vel ſub eis poſitum; faſcia legendi (Reading bar); EPUB, MOBI, FB2, CBZ et XPS vt PDF aperta; ſingulis paginis optionum ſua pagina auxilii.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>XXIX Nou.</span><span>Tabule vt Markdown vel CSV exportate; OCR cum verbis propriis, et cum paginis prius directis et purgatis; verba male ſcripta in commentariis ſublineata; SyncTeX cum LaTeX; pagine textus in imagines tranſlate, colore nigro et albo tantum ſeruate, quinquies vel decies minores; probatio acceſſibilitatis; textus, imagines et delineationes ipſius pagine mote et mutate; interrogationes de textu ſelecto ad machinam linguiſticam in machina computatrice propria; PDF ex inſtrumento quod paginas in imagines transfert.</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>XXIX Nou.</span><span>Reſtituere (Revert); tres, quattuor vel ſex pagine iuxta poſite; formula LaTeX vt ſigillum; textus pagine per columnas lectus; Recitare (Read aloud) ſublatum; Python 3.14, ſi adeſt, ab inſtitutoribus adhibitum.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>XXIX Nou.</span><span>Textus OCR Grece, Cyrillice, Hebraice aut Arabice ſcriptus ſeruatus, non iam vt puncta repoſitus; tabula ſiniſtra margine eius tracto clauſa; celerius cum milibus annotationum et in comparando; ſignacula vt volumen textus ſeruata et ex eo relecta; pagine in imagines tranſlate quarum textus OCR prior vitioſus erat iterum lecte; commentaria propria, dextra muris claue preſſa, in pagina poſita; pagina indicis ex ſignaculis facta; Auxilium &gt; Noua (What's new).</span></li>
  <li><span class="when">1.32.0–1.34.0<br>XXIX–XXX Nou.</span><span>Verba numerata; imagines et earum ſubtilitas; exemplar cum campis formularii clauſis vel apertis, aut ſine ſubſcriptionibus; File &gt; This file (volumen PDF capſe ſequens vel precedens, nomen mutatum, in purgamenta miſſum); pagine a dextra ad ſiniſtram; claues cuiuſque mandati in Settings &gt; Shortcuts; LaTeX, Pandoc et cetera programmata reperta etiam cum programma ex tabella menſe excitatur, et in Settings &gt; Programs ſtatuta; plura volumina ſimul aperta, in ſchedulis; digitis contractis amplificatio; Undo quid retractet indicans, et nuntius quo deleta reſtituuntur; manuale intra programma (Shift+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>XXX Nou.</span><span>Feneſtrelle exemplarium et exportationum electionum ſuarum memores; tabula inſtrumentorum Color et latitudo (Colour and width) in Annotate; View &gt; Full screen for reading (Ctrl+F11), inſtrumentis ad manum; amplificatio in toto quadro clauis F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>XXX Nou.</span><span>Programma poſt File &gt; Quit in area notitiarum exſpectans, niſi aliter ſtatutum eſt; amplificatio lenior; pagine in imaginibus minutis tracte, et inter volumina exſcripte; opera longa que quantum proceſſerint oſtendunt et abrumpi poſſunt.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>I Dec.</span><span>Puncta, dum delineatur, ad loca propinqua attracta (Snap while drawing); clauis lateralis calami vt inſtrumentum; bulle tabularum inſtrumentorum Shift et tractu mote; claritas, contentio et gamma pro paginis pallidis; exemplaria in coloribus ad legendum aptis, vel omnibus litterarum formis inſertis; Watch a folder; View &gt; Zoom &gt; Read by columns (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>I–II Dec.</span><span>Edit text formam litterarum, magnitudinem et colorem ipſius textus ſeruans, intra margines; plura ſignacula ſimul electa; claues Okular, Skim, Evince, Papers vel SumatraPDF; volumina in modo Read aperta; nouem colorum exemplaria addita; prima pagina citius oſtenſa; editiones iam ſine inſtitutoribus pro Windows et macOS, et in GitHub tantum; volumina multis nexibus inſtructa celerius aperta.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>II Dec.</span><span>File &gt; Open online PDF, et additamentum Firefox “Open in py-pdftools”, quod omnia PDF in programmate aperire poteſt; Help &gt; Find a command in omnibus modis querens; monitum cum volumen ſe PDF/A, PDF/X, PDF/UA vel PDF/E ſequi profitetur; Rename… etiam in tabella ſchedule voluminis.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>II–III Dec.</span><span>Situs qui ſemper Firefox relinquuntur, in optionibus additamenti; Flatpak cum quaque editione.</span></li>
  <li><span class="when">1.48.0<br>IV Dec.</span><span>Textus ſingulis litteris electus et notatus; columna Alt et tractu notata; illuminatio cum commentario ſuo vno gradu; nota in alium textum tranſlata; noua ſtatuta prefinita (programma in occulto currens, vltima ſeſſio rurſus aperta, ſchedule).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>IV–V Dec.</span><span>Volumina prelo deſtinata (PDF/X) annotationes ſeorſum ſeruantia, et interrogatio antequam pagine eorum mutentur; Apply redactions, mandatum quod textum ſub ſignis in ipſo volumine aperto tollit, cum Undo; numeratio retrograda antequam additamentum Firefox PDF aperiat; PDF ex inſtrumento quod paginas in imagines transfert factum, ſublatum.</span></li>
  <li><span class="when">1.52.0<br>IX Dec.</span><span>Settings &gt; Scrolling: velocitas et lapſus rote muris, que celerius ire poteſt cum cito voluitur, et tabule tactilis, que etiam digitis remotis labi pergere poteſt; rota in Wayland iuſta velocitate.</span></li>
  <li><span class="when">1.53.0<br>X Dec.</span><span>Securitas eius recognita: volumina in PDF conuerſa alia volumina vel rete legere iam non poſſunt, additamentum Firefox ſola vera volumina PDF admittit, verba arcana extra lineam mandatorum manent, volumina conſeruata iura ſua retinent, et textus voluminis ſemper vt textus ſimplex oſtenditur.</span></li>
  <li><span class="when">1.54.0<br>XI Dec.</span><span>Settings &gt; Documents &gt; Default tool, inſtrumentum quo volumen aperitur et ad quod Escape redit; textus iuſto ordine eligitur in paginis in latus conſeruatis, vt ſepe pagine luce capte cum OCR; meliora exemplaria pro paruis feneſtris ex paginis luce captis cum OCR.</span></li>
  <li><span class="when">1.55.0–1.56.0<br>XIII Dec.</span><span>Exemplaria minora que imagines ibi nitidas ſeruant vbi maiores oſtenduntur, et imagines nigras et albas ſine damno; opera longa (exemplaria minora, OCR, expunctiones, gradus in pluribus voluminibus acti) gradum in quo verſantur nominant, cum virgula que totum opus numerat et tempus quod adhuc reſtat.</span></li>
  <li><span class="when">1.57.0–1.59.0<br>XIII–XV Dec.</span><span>Celeritas maior: volumen citius aperitur, pagine in conſpectu primum, et cum milibus annotationum aperitur et leniter voluitur; programma citius incipit, et volumen ex indice voluminum apertum primam paginam tertia parte temporis oſtendit; additamentum Firefox editionem ſuam propriam habet.</span></li>
  <li><span class="when">1.60.0–1.62.0<br>XVI–XVII Dec.</span><span>View &gt; Page layout &gt; Single-page view et Page by page, linea ſtatus diſpoſitionem paginarum adhibitam oſtendente; tabella vberior in area notitiarum, cum Open…, voluminibus nuper apertis et Settings…; Tools &gt; Word index relationem ſuam ſtatim reficit, vocabulis litteris craſſis ſcriptis et ſingulis locis illuminatis.</span></li>
  <li><span class="when">1.63.0–1.64.0<br>XVII Dec.</span><span>Volumina Word 97-2003 (.doc) quoque in PDF vertuntur, et volumina dimidio tempore in PDF vertuntur; annotationes pagine infixe ſpeciem ſuam ſeruant; AppImage etiam in ſyſtematibus aperitur quibus bibliothece X11 a Qt requiſite deſunt.</span></li>
  <li><span class="when">1.65.0–1.65.2<br>XXX–XXXI Dec.</span><span>Volumina citius aperiuntur et feneſtre celerius fiunt; volumen ex indice voluminum apertum in Wayland ante ceteras feneſtras venit; figure et quadra textus, PyMuPDF 2.3 adhibito, non iam ad ſingulas conſeruationes contrahuntur; volumen PDF quod adhuc ſcribitur (a LaTeX, vel dum ex rete deducitur) feneſtram non iam corrumpit; ab editione 1.65.3 Flatpak non iam prebetur, ſed ex fontibus conſtrui poteſt.</span></li>
</ul>
