---
layout: page
ref: py-words
title: py-words
subtitle: Lexicon Latino-Anglico-Latinum et Latino-Hiſpanico-Latinum, cum formarum reſolutione
permalink: /la/programmata/py-words/
description: py-words, lexicon Latinum formas vocum reſoluens, a Nicolao Vaughan confectum, omnibus formis quibus prebetur (feneſtra, linea mandatorum, feneſtra litteraria, pagina retis, KRunner et Android); quomodo inſtituatur, et editiones eius.
---

py-words voces Latinas flexas, et integras lineas Latinas, in formas ſuas et in articulos lexici reſoluit, ſignificationibus Anglice vel Hiſpanice redditis, et voces Latinas Anglicis vel Hiſpanicis reſpondentes inuenit. Ortum eſt ex programmate *WORDS* Guillelmi Whitaker, fideliter in linguam Python tranſlato ex verſione Ada que in [mk270/whitakers-words](https://github.com/mk270/whitakers-words) ſeruatur. Deinde illud more Python vſitato denuo compoſui, eiſdem reſolutionibus ſeruatis, inuentis clarius propoſitis, datis in XML poſitis; lexicon autem ex eo tempore auctum eſt ex Lewis et Short, ex De Miguel et Echave-Sustaeta pro parte Hiſpanica, ex indice verborum medii eui Latham, et ex vocibus raris ac medii eui que in Victionario inueniuntur.

<div class="buttons">
  <a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> py-words in rete aperi</a>
  <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Speculum</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-words/releases"><i class="fas fa-download" aria-hidden="true"></i> Libri</a>
</div>

<dl class="facts">
  <dt>Editio</dt><dd>3.49 (die XXVIII menſis Decembris anni MMXXVI)</dd>
  <dt>Programmata</dt><dd>feneſtra, linea mandatorum, feneſtra litteraria totum quadrum occupans, pagina retis; etiam in KRunner et in Android</dd>
  <dt>Lexicon</dt><dd>93.373 articuli, cum ſignificationibus Anglicis et Hiſpanicis</dd>
  <dt>Facies</dt><dd>Anglica, Hiſpanica et Latina medii eui</dd>
  <dt>Requirit</dt><dd>Python 3.13 aut recentiorem; PySide6 pro feneſtra (ſine eo feneſtra antiquior, per Tk facta, aperitur); nichil amplius pro linea mandatorum, feneſtra litteraria et pagina retis (inſtitutores, AppImage, Flatpak et faſciculi ſecum ferunt quod eis opus eſt)</dd>
  <dt>Licentia</dt><dd>GNU General Public License, verſio 3 aut poſterior</dd>
  <dt>Fontes</dt><dd>in <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></dd>
</dl>

## Quid prebeat

Scribe *laudatus*, et py-words dicit quid eſſe poſſit:

<pre><code>laudatus
  laudo, laudare, laudavi, laudatus  verb, 1st conjugation  [XXXAX]
    recommend; praise, approve, extol; call upon, name; deliver eulogy on;
    laudat-us      PRF.PASS.PTCP.NOM.SG.M
    participle + est  3SG.PRF.PASS.IND
</code></pre>

Quiſque articulus oſtendit partes principales et grammaticam, notas etatis, frequentie et fontis inter vncos, ſignificationem, et omnes formas quas vox eſſe poteſt, radice a terminatione diſtincta, vocalibus longis notatis (*amīc-ōrum*, *am-ābat*). Reſolutiones abbreuiationibus ſcribuntur quas Leipzig Glossing Rules preſcribunt (`GEN.PL`, `2SG.PRF.ACT.IND`), et in feneſtra et in pagina retis quelibet nota et quelibet abbreuiatio, mure ſuper eam poſito, ſe ipſam explicat. Prefixa, ſuffixa et enclitica ſuis queque lineis oſtenduntur, itemque artificia quibus opus fuit ad vocem inueniendam: orthographie medii eui (*michi*, *ecclesie*, *hystorie*), perfecta ſyncopata, due voces vt vna ſcripte. Vox mendoſe ſcripta non perit: inquiſitio approximata orthographias vna littera diſtantes temptat (*amcius* inuenit *amicus*).

Inquiſitio etiam in partem contrariam procedit, a voce Anglica vel Hiſpanica ad Latinam. Feneſtra autem, feneſtra litteraria, linea mandatorum et pagina retis poſſunt, loco articulorum ipſius py-words, articulos [Logeion](https://logeion.uchicago.edu) oſtendere, quod dictionaria Latina Vniuerſitatis Chicagienſis complectitur (Lewis et Short, Gaffiot, Georges, Du Cange, DMLBS et alia). Logeion formas flexas non reſoluit; quare py-words vocem prius reſoluit, deinde lemmata eius a Logeion petit. Inuenta etiam ad articulos vnius ex dictionariis ex quibus py-words conflatum eſt reſtringi poſſunt (WORDS, Latham, Lewis et Short et Victionarium Anglice; De Miguel, Echave-Sustaeta et Victionarium Hiſpanice), cum ipſius dictionarii ſignificationibus.

## Programmata

Omnia eodem lexico, eiſdem optionibus et eadem hiſtoria inquiſitionum vtuntur.

### Feneſtra

`words_gui.py` via vſitata eſt qua programma adhibetur: area inquiſitionis, directio (a Latino in Anglicum vel Hiſpanicum, vel e contrario), lingua ſignificationum, et inuenta, in quibus ictus muris in prima voce articuli, vel duplex ictus in quacumque voce, eam querit. Modum obſcurum habet, ductum auxilii, optiones et duos editores lexici. Ab editione 3.37 feneſtra per Qt facta eſt, ope PySide6; vbi PySide6 deeſt, feneſtra antiquior, per Tk facta, eius loco aperitur, et in optionibus vtralibet eligi poteſt.

<figure class="screenshot">
  <img src="{{ "/images/py-words/gui_la.webp" | relative_url }}" alt="Feneſtra py-words in modo obſcuro, articulos vocis perspicio oſtendens" loading="lazy">
  <figcaption>Feneſtra, in modo obſcuro, <i>perspicio</i> queſito.</figcaption>
</figure>

### Linea mandatorum

`words.py` voces vt argumenta accipit (`python3 words.py rem acu tetigisti`), vel eas lineam poſt lineam in modo interlocutorio legit, vbi mandata qualia ſunt `~E` directionem mutant et `~H` auxilium oſtendit. Volumina quoque legit, et inuenta eius in volumine ſeruari poſſunt.

<figure class="screenshot">
  <img src="{{ "/images/py-words/cli_la.webp" | relative_url }}" alt="py-words in linea mandatorum" loading="lazy">
  <figcaption>Linea mandatorum, in modo interlocutorio.</figcaption>
</figure>

### Feneſtra litteraria, totum quadrum occupans

`words_tui.py` eſt feneſtra intra feneſtram litterariam: linea ad querendum, inuenta infra, et claues functionum in vltima linea oſtenſe (F2 directionem mutat, F5 linguam ſignificationum, F6 linguam faciei, F8 ad Logeion tranſit). Nichil requirit niſi curses, quam bibliothecam Python in Linux et macOS habet.

<figure class="screenshot">
  <img src="{{ "/images/py-words/tui_la.webp" | relative_url }}" alt="py-words in feneſtra litteraria, totum quadrum occupans" loading="lazy">
  <figcaption>Verſio litteraria totum quadrum occupans.</figcaption>
</figure>

### Pagina retis

`words_web.py` in machina computatrice paruum miniſtrum retis excitat, et paginam eius in nauigatro aperit. Pagina omnia habet que feneſtra, editoribus exceptis, et quelibet inquiſitio ſuam inſcriptionem habet, ita vt inter ſignacula ſeruari poſſit. Idem programma, apud miniſtrum publicum, eſt lexicon in rete orbis terrarum: [py-words.uniandes.edu.co](https://py-words.uniandes.edu.co/), cum ſpeculo ad [nivaca.pythonanywhere.com](https://nivaca.pythonanywhere.com/). Ibi quiſque viſitator ſuas optiones et inquiſitiones priores habet, in cruſtulis nauigatri ſui ſeruatas, numquam apud miniſtrum.

<figure class="screenshot">
  <img src="{{ "/images/py-words/web_la.webp" | relative_url }}" alt="Pagina retis py-words" loading="lazy">
  <figcaption>Pagina retis, eadem que in rete eſt.</figcaption>
</figure>

### In KRunner (KDE Plasma)

[krunner-py-words](https://github.com/{{ site.github_username }}/krunner-py-words) (editio 1.1.4) lexicon in KRunner ponit, inſtrumento quo in KDE Plasma 6 programmata excitantur. Scribe `pw` et vocem Latinam, vel integram lineam, et articuli dum ſcribis apparent, quiſque cum lemmate, ſignificatione et formis ſuis; `pw ~e friend` ab Anglico vel Hiſpanico in Latinum procedit. Clauis Enter inquiſitionem in feneſtra py-words aperit; alie actiones inuenta exſcribunt vel inquiſitionem in rete aperiunt. Lexico ſemel onerato, programma in memoria manet, ita vt quelibet inquiſitio celeriter fiat. Optiones py-words ſequitur, et paruam feneſtram optionum propriam habet (`pw ?`), in qua prefixum, lingue et numerus inuentorum ſtatuuntur. In Fedora, faſciculus eius in [Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/) py-words ſecum affert.

### In Android

[py-words pro Android](https://github.com/{{ site.github_username }}/py-words-android) (editio 2.27) ipſum py-words in ſe continet, cum datis eius et Python 3.13, quo id agitur, ita vt in inſtrumento longinquiloquo ſine rete operetur. Per tabellam fons a longinquiloquo ad ſitum in rete transfertur, et rurſus ad longinquiloquum; vterque eandem paginam oſtendit, et mutato fonte inquiſitio in quadro manet. Prima vice lexicon in longinquiloquo paucis ſecundis oneratur, poſtea celerius. Vox vel linea Latina ex quolibet programmate queri poteſt, eam eligendo et *Look up in py-words* premendo, vel textum cum programmate communicando. Programma lingua Kotlin ſcriptum eſt, adhibito Chaquopy, quo Python agitur, et Android 10 aut recentiorem in inſtrumento ARM 64 bitorum requirit. Inſtitui poteſt ex [editionibus eius in GitHub](https://github.com/{{ site.github_username }}/py-words-android/releases), per [Obtainium](https://github.com/ImranR98/Obtainium), vel ex meo repoſitorio F-Droid, [nicolasvaughan.org/fdroid](https://nicolasvaughan.org/fdroid/); omnes tres vie eodem faſciculo APK obſignato vtuntur, ita vt quelibet renouet quod per ceteras inſtitutum eſt.

<figure class="screenshot phone">
  <img src="{{ "/images/py-words/android.webp" | relative_url }}" alt="py-words pro Android, cum reſolutione vocis arma et articulo DMLBS ex Logeion" loading="lazy">
  <figcaption>py-words pro Android, cum Logeion vt fonte.</figcaption>
</figure>

## Lingue

Programmata Anglice, Hiſpanice vel Latine medii eui loquuntur: tabelle, nuntii, auxilium et optiones eorum, editores, et commentarii voluminis optionum. Lingua eligitur per bullam que notam eius oſtendit (EN, ES, LA), et electio omnibus programmatis communis ſeruatur. Significationes Anglice vel Hiſpanice redduntur; facie Latina adhibita, in alterutra harum manent. Significationes Hiſpanice ex dictionariis Latino-Hiſpanicis De Miguel et Echave-Sustaeta, et ex Victionario Hiſpanico, ſumuntur, vbicumque ea vocem habent; cetere ex Anglicis tranſlate ſunt. Alie lingue addi poſſunt, ſingule ſingulis voluminibus XML.

## Lexicon

Lexicon eſt volumen XML 94.876 articulorum, cuius flexiones, forme irregulares, affixa et vocales longe in voluminibus propriis ſeruantur. Ex his operibus conflatum eſt:

- *WORDS*, auctore Guillelmo Whitaker (1936–2010): reſolutiones, flexiones et articuli originales.
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish Sources* (1965): ſenſus medii eui, voces noue et orthographie varie.
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: articuli correcti et additi, Anglice et Hiſpanice.
- C. T. Lewis et C. Short, *A Latin Dictionary* (1879), ex Perseus Digital Library: 6.653 voces rare, 1.783 nomina propria, et definitiones Anglice 30.601 articulorum.
- R. de Miguel et marchio de Morante, *Nuevo diccionario latino-español etimológico* (1867): 25.149 voces et nomina propria, et plereque ſignificationes Hiſpanice.
- Victionarium Anglicum (CC BY-SA 4.0), prout wiktextract (kaikki.org) id excerpſit: 1.503 voces rare, medii eui et Latinitatis recentioris, cum ſignificationibus ſuis; et Victionarium Hiſpanicum: ſignificationes Hiſpanice 267 articulorum.
- *Collatinus*, auctoribus Yves Ouvrard et Philippe Verkerk: vocales longe radicum et terminationum; ordo lectionum ſecundum frequentiam, ex numeris LASLA (Université de Liège), et lectio in contextu.

Duo editores, alter in feneſtra, alter in feneſtra litteraria, articulos addunt, corrigunt et delent, et examinator data probat.

## Quomodo inſtituatur

Omnes editiones obſignate ſunt, et in [GitHub](https://github.com/{{ site.github_username }}/py-words/releases) inueniuntur.

| Regimen | Quomodo |
|---|---|
| Windows, macOS | inſtitutor in ipſo regimine ex fontibus factus, per `tools/bundle-installer.py` (README docet quomodo) |
| Linux | inſtitutor (`.run`), vel AppImage, ambo cum proprio Python |
| Quodlibet regimen Linux | Flatpak ex fontibus factum, per `tools/bundle-flatpak.py` (README docet quomodo; editio 3.49 vltima id habuit), quod fundamento communi KDE innititur, ab ipſo Flatpak ex Flathub petito; deinde `flatpak run io.github.nivaca.py-words` (addito `cli`, `tui` vel `web` ad cetera programmata) |
| Fedora | `sudo dnf copr enable nivaca/py-words`, deinde `sudo dnf install py-words` |
| Debian, Ubuntu | faſciculus `.deb` obſignatus |
| Android | programma, ex editionibus eius, per Obtainium vel ex F-Droid (vide ſupra) |
| Vbicumque eſt Python 3.13 | faſciculus zip, vel exemplar repoſitorii: `python3 words_gui.py` (cum PySide6 pro feneſtra), vel `uv run words_gui.py` |

Inſtitutores et faſciculi locos in tabella programmatum et mandatum `py-words` addunt (`py-words` feneſtram aperit, `py-words cli amicus` vocem querit). Vt programma ex fontibus adhibeatur, nichil conſtruendum eſt: capſa ipſa eſt programma.

## De programmate ſcripta

- Manuale vſuarii, in forma PDF: [Latine medii eui](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_la.pdf), [Anglice](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_en.pdf), [Hiſpanice](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_es.pdf).
- README, vbi omnia fuſius exponuntur: [Latine](https://github.com/{{ site.github_username }}/py-words/blob/main/README_la.md), [Anglice](https://github.com/{{ site.github_username }}/py-words/blob/main/README.md), [Hiſpanice](https://github.com/{{ site.github_username }}/py-words/blob/main/README_es.md).
- [Quomodo py-words factum ſit](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/DESCRIPTION.md) (Anglice), et [index mutationum](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md).

## Editiones

Precipui gradus, a prima editione vſque ad preſentem. [Index mutationum](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) omnes editiones habet.

<ul class="history">
  <li><span class="when">1.0</span><span>Prima editio publica: <i>WORDS</i> in Python, ex verſione eius Ada, cum datis in XML.</span></li>
  <li><span class="when">1.4–1.6</span><span>Reſolutiones abbreuiationibus Leipzig Glossing Rules ſcripte; feneſtrella optionum; inquiſitiones ab vna ſeſſione in aliam memorie mandate.</span></li>
  <li><span class="when">1.7, 1.8</span><span>Verſio litteraria totum quadrum occupans (<code>words_tui.py</code>) et pagina retis (<code>words_web.py</code>).</span></li>
  <li><span class="when">2.0, 2.1</span><span>Significationes aliis linguis quam Anglica reddite; totum lexicon et facies Hiſpanice.</span></li>
  <li><span class="when">2.2–2.12</span><span>Modus obſcurus; lexicon in rete; inquiſitio approximata ad mendas ſcribendi; ductus auxilii in quolibet programmate; feneſtra clarior.</span></li>
  <li><span class="when">2.13–2.15<br>Oct. MMXXVI</span><span>Initium repoſitorii. Lexicon cum Echave-Sustaeta et cum indice verborum medii eui Latham collatum: 44.380 articuli.</span></li>
  <li><span class="when">3.0<br>XXIII Oct.</span><span>Vocales longe, ex Collatino; plures orthographie medii eui; licentia nunc GNU GPL, verſio 3 aut poſterior.</span></li>
  <li><span class="when">3.2<br>XXV Oct.</span><span>Lewis et Short et De Miguel additi: 93.370 articuli, ſignificationibus Hiſpanicis ex De Miguel et Echave-Sustaeta denuo ſcriptis.</span></li>
  <li><span class="when">3.5–3.10<br>Nou.</span><span>AppImage pro Linux; pagina retis apud miniſtrum publicum, optionibus cuiuſque viſitatoris in cruſtulis ſeruatis; faſciculus RPM obſignatus pro Fedora.</span></li>
  <li><span class="when">3.17–3.23</span><span>Logeion alter fons, in omni programmate.</span></li>
  <li><span class="when">3.26–3.29</span><span>Manuale Anglice, Hiſpanice et Latine medii eui; faſciculus <code>.deb</code>; lingua faciei in feneſtra principali eligenda; inſtitutores pro Windows, macOS et Linux.</span></li>
  <li><span class="when">3.30, 3.31<br>XXII–XXIV Nou.</span><span>Omnia cuiuſque editionis volumina obſignata, cum ſummis probatoriis ſuis; vie ad programma pro Android habendum.</span></li>
  <li><span class="when">3.32, 3.33<br>XXVI–XXVII Nou.</span><span>Aditus ad Logeion ex inſtitutore pro Windows reſtitutus; in pagina retis publica conſenſus de cruſtulis Vniuerſitatis de los Andes.</span></li>
  <li><span class="when">3.34, 3.35<br>XXVIII Nou.</span><span>Lectiones vſitatiſſime primo loco, ex numeris LASLA, vt eis Collatinus vtitur; ſingula verba linee in contextu ſuo lecta; vocabularium textus; accentus, ſi placet. 93.373 articuli.</span></li>
  <li><span class="when">3.36<br>II Dec.</span><span>Editiones in GitHub tantum, iam ſine inſtitutoribus pro Windows et macOS (ex fontibus conſtruendis).</span></li>
  <li><span class="when">3.37–3.40<br>II–III Dec.</span><span>Feneſtra et editor per Qt (PySide6) facta, antiquioribus per Tk factis vt ſubſidio et vt optione ſeruatis; inceptum uv; monitum de cruſtulis pagine publice iterum oſtenſum; Flatpak reſtitutum.</span></li>
  <li><span class="when">3.41<br>IV Dec.</span><span>Nomen proprium Flatpak, nunc <code>io.github.nivaca.py-words</code>, vt Flathub poſtulat.</span></li>
  <li><span class="when">3.42<br>X Dec.</span><span>Articuli Logeion facilius leguntur: DMLBS verſuum diuiſiones ſuas ſeruat, ſingulis ſignificationibus ſeorſum poſitis et teſtimoniis ſubiectis, et ſinguli articuli Du Cange ſingulas paragraphos efficiunt.</span></li>
  <li><span class="when">3.43<br>X Dec.</span><span>Feneſtra in occulto currens manere poteſt, cum inſigni in area notitiarum, et tum ſtatim aperitur; in PythonAnywhere, vnde Logeion attingi non poteſt, nexus ad eandem inquiſitionem in py-words.uniandes.edu.co.</span></li>
  <li><span class="when">3.44–3.45<br>XV Dec.</span><span>Quattuor pagine Logeion ſimul petuntur, et inquiſitio interrumpi poteſt; View &gt; Back et Forward in feneſtra, que magnitudine ſua vltima aperitur; pagina retis in inſtrumento longinquiloquo facilior et decies celerior; Help &gt; What's new…, cum notis cuiuſque editionis in lingua faciei.</span></li>
  <li><span class="when">3.46–3.47<br>XVII Dec.</span><span>AppImage et inſtitutor pro Linux feneſtram aperiunt etiam in ſyſtematibus quibus bibliothece X11 a Qt requiſite deſunt, vt in Ubuntu 22.04 nouiter inſtituto.</span></li>
  <li><span class="when">3.48–3.49<br>XXVIII Dec.</span><span>1.503 voces rare, medii eui et Latinitatis recentioris ex Victionario Anglico, et ſignificationes Hiſpanice ex Hiſpanico: 94.876 articuli; inuenta ad articulos vnius dictionarii, cum ſignificationibus eius, reſtringi poſſunt.</span></li>
  <li><span class="when">3.50<br>XXXI Dec.</span><span>Editiones Flatpak non iam habent (vltimum eſt in 3.49); ex fontibus conſtrui poteſt.</span></li>
</ul>
