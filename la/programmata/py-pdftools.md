---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Documenta PDF uno programmate annotare, expungere, foliare, imponere et per OCR legere
permalink: /la/programmata/py-pdftools/
description: py-pdftools, programma a Nicolao Vaughan scriptum ad documenta PDF annotanda, expungenda, folianda, imponenda et per OCR legenda; modi eius, linea mandatorum, quomodo instituatur, et editiones eius.
---

py-pdftools documenta PDF tractat. Ea annotat et expungit, titulos paginarum, capita et calces, signa aquatica et ordinem paginarum mutat, ad impressionem imponit, textum paginarum in imagines translatarum legit, et ipsum textum imaginesque earum mutat. Fenestram et lineam mandatorum habet, que ambe Anglice et Hispanice loquuntur, et in Linux, Windows et macOS currit.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Fasciculi</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Manuale</a>
</div>

<dl class="facts">
  <dt>Editio</dt><dd>1.51.0 (die V mensis Decembris anni MMXXVI)</dd>
  <dt>Programmata</dt><dd>fenestra (<code>py-pdftools-gui</code>) et linea mandatorum (<code>py-pdftools</code>)</dd>
  <dt>Interfacies</dt><dd>Anglica et Hispanica</dd>
  <dt>Scriptum</dt><dd>lingua Python, cum PyMuPDF, pikepdf, reportlab et PySide6 (Qt)</dd>
  <dt>Requirit</dt><dd>Python 3.14 aut recentiorem (AppImage, Flatpak, fasciculi et institutores pro Windows et macOS facti secum ferunt quod eis opus est); Ghostscript ad PDF/A et PDF/X, tesseract ad OCR, pyHanko ad subscriptiones digitales</dd>
  <dt>Licentia</dt><dd>GNU General Public License, versio 3 aut posterior</dd>
  <dt>Fontes</dt><dd>in <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## Unde ortum sit

py-pdftools ex sex programmatibus crevit que antea scripseram, singulis ad unum genus laboris in documentis PDF destinatis. Iuxta se invicem creverant, et multa communia habebant: translationem interfaciei, configurationem, conversionem in PDF/A et PDF/X, confectionem fasciculorum. Idem preterea documentum sepe per plura eorum transibat: annotabatur, deinde expungebatur, deinde titulis paginarum instruebatur, deinde ad impressionem imponebatur. Itaque ea mense Novembri anni MMXXVI in unum coegi. Codex eorum in py-pdftools exscriptus est, quod ideo ea instituta non requirit; singula autem ut erant manent, quodque cum repositorio suo.

| Programma | Quid in py-pdftools factum sit |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | modus Annotare (Annotate), et ipsa fenestra: pagine, imaguncule et tabule laterales eius |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | modus Expungere (Redact) |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | modus Foliare (Foliate), et mandata `labels`, `view`, `header-footer`, `watermark` et `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | modus Imponere (Impose), et mandata sub `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | modus OCR, et mandatum `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Instrumenta > Index vocum (Tools > Word index), et mandatum `find-words` |

Septimum, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), totum receptum est: exemplaria PDF/A et PDF/X facit, nec iam seorsum instituitur. Documenta per priora programmata facta ut antea leguntur.

## Modi

Series bullarum in summa fenestra (vel Ctrl+1 usque ad Ctrl+6) eligit quid fenestra faciat. Quisque modus suam tabularum instrumentorum et tabularum lateralium dispositionem servat, etiam cum programma iterum aperitur, et una est historia omnium: mandatum Revocare (Undo) omnia que in documento facta sunt, in quolibet modo, retro percurrit.

- **Legere** (Read): pagine et imaguncule earum, cum instrumentis ad querendum, ad paginas percurrendas et ad amplificandum.
- **OCR**: tesseract textum paginarum in imagines translatarum legit, qui in documento scribitur, invisibilis, sub imaginibus paginarum, ut inveniri, exscribi et notari possit. Voces de quibus tesseract dubitavit iuxta imagines suas ostenduntur, ut prius corrigantur. Pagine transverse aut inverse translate erigi possunt, et notitie linguarum accuratiores quibus tesseract utitur per ipsum programma e rete trahuntur.
- **Expungere**: quadra super ea que tollenda sunt, vel manu ducta, vel super textum posita, vel per inquisitionem inventa, cum notis expunctionis. Ut signa expunctionis ipsius PDF servantur, et nichil tollitur donec mandatum Apply redactions ea que sub eis sunt in ipso documento aperto tollat, una interrogatione facta; deinde probatur num sub aliquo quadro textus adhuc legi possit, et mandatum Undo omnia restituit priusquam documentum servetur. Mandatum Quere textum tectum (Find covered text) textum querit qui solum expunctus videtur, sed in fasciculo sub quadro nigro vel imagine adhuc latet.
- **Annotare**: illuminationes, note, quadra textus, figure, delineationes, nexus et sigilla (sive usitata, sive propria ex imagine vel pagina facta), ut annotationes PDF usitate scripta, cum tabula laterali que eas enumerat, querit, cribrat et ordinat.
- **Foliare**: tituli paginarum (numeri Romani, numeri foliorum, prefixa), capita et calces cum numeris Bates, signa aquatica, aspectus documenti cum aperitur, et ordo paginarum, que omnia statim ac fiunt ostenduntur.
- **Imponere**: libelli, plures pagine in una facie, dispositiones repetite, margines excedentes et note sectionis, series et directoria vigilata, que omnia, antequam serventur vel adhibeantur, inspici possunt.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in modo Annotare" loading="lazy">
  <figcaption>Modus Annotare.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_en.webp" | relative_url }}" alt="py-pdftools in modo Expungere, cum quadro super lineam" loading="lazy">
  <figcaption>Modus Expungere: quadrum super lineam, quod in omnibus paginis a secunda deinceps ponitur.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_en.webp" | relative_url }}" alt="py-pdftools in modo Foliare, cum intervallis titulorum paginarum" loading="lazy">
  <figcaption>Modus Foliare: nullus titulus in frontispicio, deinde 1, 2, 3, et titulus in calce pagine.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_en.webp" | relative_url }}" alt="py-pdftools in modo Imponere, libellum conficiens" loading="lazy">
  <figcaption>Modus Imponere: libellus.</figcaption>
</figure>

## Ultra sex programmata

py-pdftools multa quoque facit que nullum ex prioribus programmatibus faciebat:

- formulas implet, numeris et diebus earum probatis et summis sine JavaScript computatis, et valores earum exportat et importat (JSON, CSV, XFDF, FDF);
- documenta subscriptione digitali obsignat, per testimonium digitale, sive visibiliter sive non, et subscriptiones eorum probat: num queque integra et valida sit, quis subscripserit, et quid post eam mutatum sit;
- documenta verbis arcanis munit, cifris AES-256 clausa;
- signacula et nexus tractat, et fasciculos adiunctos enumerat, aperit et addit;
- fasciculos, vel quasdam eorum paginas, in unum coniungit, documenta PDF ex imaginibus conficit, documenta dividit (post certum numerum paginarum, ad eorum signacula, vel secundum magnitudinem), et paginas in reticulo magnarum imaguncularum ordinat;
- paginas ut imagines, imagines documenti, vel textum eius (Markdown, HTML vel textum simplicem) exportat, et exemplaria minora facit, vel exemplaria in alia versione PDF;
- duo documenta PDF paginatim comparat, et eosdem gradus (OCR, caput pagine, signum aquaticum, magnitudinem minorem, PDF/A) in multis fasciculis simul exsequitur;
- ipsam paginam mutat: textus, imagines et delineationes eius moveri, maiores minoresve fieri, colore mutari, deleri vel commutari possunt, et Edit text verba rescribit eadem forma litterarum, magnitudine et colore ipsius textus;
- paginas, titulis suis designatas, invenit in quibus singule voces alicuius indicis apparent, easque in lineis ad indicem libri paratis reddit.

Fenestra documenta in schedulis aperit, duo iuxta se ostendere potest, et inquisitionem celerem habet que ad quamque litteram scriptam invenit. In occulto currens manere potest, cum icone in area systematis, ut documenta statim aperiantur.

Ab editione 1.43.0, File &gt; Open online PDF documentum PDF ex inscriptione sua in rete deducit et aperit, prius per ClamAV inspectum si Settings &gt; Documents id postulat. Extensio Firefox, «Open in py-pdftools», indici nexuum addit *Open link in py-pdftools* et bullam que PDF in tabula ostensum aperit. Extensio inscriptionem documenti PDF programmati py-pdftools tradit, cuius fenestra id deducit; tantum si situs PDF nisi per navigatrum non prebet (cum nomine suo ingrediendum est), Firefox ipse documentum deducit, cum crustulis (cookies) situs, et id parvo ponti tradit qui cum programmate instituitur et id in fenestra aperit. Optio extensionis, *Open every PDF in py-pdftools*, ibi aperit omne PDF quod tabula mox ostensura est, preter ea situum qui in pagina optionum eius enumerantur (singuli in singulis lineis, cum `*` pro qualibet nominis parte, ut `*annas*`), que Firefox ipse ostendit. Extensio cum quaque editione prebetur, a Mozilla obsignata; cum Firefox ex fasciculis distributionis vel a Mozilla prebito operatur, non cum Snap vel Flatpak, que programmata extra capsam suam incipere non possunt.

## Linea mandatorum

Mandata in genera distribuuntur, et `py-pdftools COMMAND -h` quodque explicat:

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

`py-pdftools pdf2iso` est ipsa linea mandatorum programmatis pdf2iso, et `py-pdftools completion bash|fish|zsh` scriptum completionis pro testa (shell) imprimit.

## Quomodo instituatur

Omnes editiones in [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases) inveniuntur. Omnis fasciculus et omnis nota (tag) eadem clave obsignantur, et quelibet editio summas probatorias fasciculorum suorum habet.

| Systema | Quomodo |
|---|---|
| Windows, macOS | institutor in ipso systemate ex fontibus factus, per `tools/bundle-installer.py` (README docet quomodo) |
| Fedora 45 et posteriores | `sudo dnf copr enable nivaca/py-pdftools`, deinde `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 et posteriores | fasciculus `.deb` alicuius editionis, vel meum repositorium APT obsignatum, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Quodlibet systema Linux | AppImage, quod proprium Python, Qt et bibliothecas secum fert |
| Quodlibet systema Linux | Flatpak, unus fasciculus super runtime Freedesktop, quod Flatpak ex Flathub petit: `flatpak install --user py-pdftools-VERSIO-x86_64.flatpak`, deinde `flatpak run io.github.nivaca.py-pdftools` (ex capsa sua LaTeX, Tesseract, Ghostscript aliaque programmata extra eam instituta non attingit) |
| Linux, macOS, Windows | scripta instituendi in fontibus (`install/install.sh`, `install\install.bat`), cum Python 3.14 aut recentiore |
| Ex fontibus | `uv run py-pdftools-gui`, cum [uv](https://docs.astral.sh/uv/) |

## De programmate scripta

- Manuale usuarii, in forma PDF, cum imaginibus fenestre et dialogorum eius: [Anglice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf), [Hispanice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf).
- README: [Anglice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md), [Hispanice](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md).
- [Quomodo py-pdftools factum sit](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPTION.md) (Anglice), et [index mutationum](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md).

## Editiones

py-pdftools recens est: prima eius editio die XIX mensis Novembris anni MMXXVI prodiit. Hic precipui gradus ex eo tempore; [index mutationum](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG.md) omnes editiones habet.

<ul class="history">
  <li><span class="when">0.1.0<br>XIX Nov.</span><span>py-annotate, py-redact, py-foliation et py-imposition in una fenestra et una linea mandatorum, Anglice et Hispanice.</span></li>
  <li><span class="when">0.2.0</span><span>Quinque modi, ordine laboris in documento (Legere, Expungere, Annotare, Foliare, Imponere), quisque cum sua fenestre dispositione; pdf2iso receptum.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>XX Nov.</span><span>OCR, ex py-pdfocr, et deinde modus OCR; electio textus; cursus in occulto.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>XX Nov.</span><span>Signacula, nexus, schedule et aspectus divisus; inquisitio textus tecti; verba arcana; fasciculorum coniunctio et documenta PDF ex imaginibus; exemplaria minora, formule et subscriptiones digitales.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>XXI Nov.</span><span>Tabelle in genera distribute; initium celerius, programmate cum sessione incepto; navigatio per paginas et proprietates documenti.</span></li>
  <li><span class="when">1.8.0</span><span>Index vocum, ex pdf-word-finder: sextum programma.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>XXIII Nov.</span><span>Fasciculi adiuncti; tabella Instrumenta, cum ordinatore paginarum, gradibus in pluribus fasciculis exsecutis et historia mutationum; sigilla propria; inquisitio dum scribitur.</span></li>
  <li><span class="when">1.13.0</span><span>Tabella Quere (Find), cum omni inquisitione, in omni modo.</span></li>
  <li><span class="when">1.14.0<br>XXIV Nov.</span><span>Documenta subscriptione digitali obsignata, tribus gradibus simplicibus, cum testimonio digitali in dialogo facto si nullum adest.</span></li>
  <li><span class="when">1.15.0<br>XXIV Nov.</span><span>Omnis inquisitio tam celeris quam inquisitio dum scribitur: quaque pagina semel lecta, in unum indicem documenti.</span></li>
  <li><span class="when">1.16.0<br>XXV Nov.</span><span>Institutores pro Windows et macOS quibus nichil aliud opus est; tabella Annotare (Annotate) in tabellas minores divisa; signum commentariorum; annotationes legibiles in paginis magnis in imagines translatis.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>XXV Nov.</span><span>Exemplaria cum paginis in imagines translatis; Ctrl+W documentum claudit, non programma; exemplaria minora que omnes colores servant; textus voce systematis recitatus; quattuor nove colorum species (themes) et icones eligende.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>XXVI–XXVII Nov.</span><span>Annotationes, si placet, in documento proprio iuxta PDF servate, quod tunc sicut erat manet; note Skim importate; annotationes pagine infixe (Flatten annotations), commentariis in margine scriptis; pagine in PDF novum transcripte vel transposite; pagine celerius picte et iterum ostense.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>XXVII–XXVIII Nov.</span><span>Per Pandoc, annotationes et textus paginarum ut documenta Word, ODT, EPUB, HTML vel LaTeX exportata, et PDF nova ex talibus documentis facta; annotationes pro Skim exportate; pagine per MuPDF, PDFium vel Poppler picte; exemplaria que in rete citius ostenduntur (linearized).</span></li>
  <li><span class="when">1.26.0–1.27.1<br>XXVIII–XXIX Nov.</span><span>Nove vie documenti claviatura percurrendi (signum loci, divisio per dimidium, nexus per litteras suas); textus selectus in rete quesitus; instrumentum Imago partis (Picture of an area); pagine in ipso documento recise, et aliud PDF super eas vel sub eis positum; fascia legendi (Reading bar); EPUB, MOBI, FB2, CBZ et XPS ut PDF aperta; pagina auxilii pro singulis paginis optionum.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>XXIX Nov.</span><span>Tabule ut Markdown vel CSV exportate; OCR cum verbis propriis, et cum paginis prius directis et purgatis; verba male scripta in notis sublineata; SyncTeX cum LaTeX; pagine textus in imagines translate, colore nigro et albo tantum servate, quinquies vel decies minores; probatio accessibilitatis; textus, imagines et delineationes ipsius pagine mote et mutate; interrogationes de textu selecto ad machinam linguisticam (language model) in computatro proprio; PDF ex instrumento quod paginas in imagines transfert (scanner).</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>XXIX Nov.</span><span>Restituere (Revert); tres, quattuor vel sex pagine iuxta posite; formula LaTeX ut sigillum; textus pagine per columnas lectus; Recitare (Read aloud) sublatum; institutores Python 3.14 adhibent si adest.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>XXIX Nov.</span><span>Textus OCR Grece, Cyrillice, Hebraice aut Arabice scriptus servatus, non iam ut puncta repositus; tabula sinistra margine eius tracto clausa; celerius cum milibus annotationum et in comparando; signacula ut documentum textus servata et ex eo relecta; pagine in imagines translate quarum textus OCR prior vitiosus erat iterum lecte; commentaria propria, dextra muris clave pressa, in pagina posita; pagina indicis ex signaculis facta; Auxilium &gt; Nova (What's new).</span></li>
  <li><span class="when">1.32.0–1.34.0<br>XXIX–XXX Nov.</span><span>Verba numerata; imagines et earum subtilitas (resolution); exemplar cum campis formularii clausis vel apertis, aut sine subscriptionibus; File &gt; This file (documentum PDF capse sequens vel precedens, nomen mutatum, in purgamenta missum); pagine a dextra ad sinistram; claves cuiusque mandati in Settings &gt; Shortcuts; LaTeX, Pandoc et cetera programmata reperta cum programma ex indice mense incipit, et in Settings &gt; Programs statuta; plura documenta simul aperta, in schedulis; digitis contractis amplificatio; Undo dicit quid retractet, et nuntius quod deletum est restituit; manuale intra programma (Shift+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>XXX Nov.</span><span>Fenestre exemplorum et exportationum que electa sunt meminerunt; tabula instrumentorum Color et latitudo (Colour and width) in Annotate; View &gt; Full screen for reading (Ctrl+F11), instrumentis ad manum; amplificatio in toto quadro clavis F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>XXX Nov.</span><span>Programma post File &gt; Quit in tabula notificationum (tray) exspectat, nisi aliter statuitur; amplificatio lenior; pagine in imaginibus minutis tracte, et inter documenta exscripte; opera longa quantum processerint ostendunt, et abrumpi possunt.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>I Dec.</span><span>Puncta, dum delineatur, ad loca propinqua attracta (Snap while drawing); clavis lateralis calami ut instrumentum; claves tabularum instrumentorum Shift et tractu mote; claritas, contentio et gamma pro paginis pallidis; exemplaria in coloribus legendi, vel omnibus litterarum formis insertis; Watch a folder; View &gt; Zoom &gt; Read by columns (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>I–II Dec.</span><span>Edit text formam litterarum, magnitudinem et colorem ipsius textus servat, intra margines; plura signacula simul electa; claves Okular, Skim, Evince, Papers vel SumatraPDF; documenta in modo Read aperta; novem colorum species (themes) addite; prima pagina celerius; editiones iam sine institutoribus pro Windows et macOS, et in GitHub tantum; documenta multis nexibus instructa celerius aperta.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>II Dec.</span><span>File &gt; Open online PDF, et extensio Firefox «Open in py-pdftools», que omnia PDF in programmate aperire potest; Help &gt; Find a command in omnibus modis quaerit; monitum cum documentum se PDF/A, PDF/X, PDF/UA vel PDF/E sequi profitetur; Rename… etiam in tabella tabule documenti.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>II–III Dec.</span><span>Situs qui semper Firefox relinquuntur, in optionibus extensionis; Flatpak cum quaque editione.</span></li>
  <li><span class="when">1.48.0<br>IV Dec.</span><span>Textus singulis litteris electus et notatus; columna Alt et tractu notata; Highlight (illuminatio) cum commentario suo uno gradu; nota in alium textum translata; nova statuta prefinita (defaults: programma in occulto currens, ultima sessio rursus aperta, schedule).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>IV–V Dec.</span><span>Documenta prelo destinata (PDF/X) annotationes seorsum servantia, et interrogatio antequam pagine eorum mutentur; Apply redactions, mandatum quod textum sub signis in ipso documento aperto tollit, cum Undo; numeratio retrograda antequam extensio Firefox PDF aperiat; PDF ex instrumento quod paginas in imagines transfert (scanner) factum, sublatum.</span></li>
</ul>
