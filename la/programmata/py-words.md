---
layout: page
ref: py-words
title: py-words
subtitle: Lexicon Latino-Anglico-Latinum et Latino-Hiſpanico-Latinum cum morphologia
permalink: /la/programmata/py-words/
description: py-words, lexicon Latinum cum morphologia a Nicolao Vaughan confectum, in omnibus eius formis (feneſtra, linea mandatorum, terminali, pagina interretiali, KRunner et Android); quomodo inſtituatur, et editiones eius.
---

py-words voces Latinas flexas, et integras lineas Latinas, in formas ſuas et in articulos lexici reſoluit, cum ſignificationibus Anglice vel Hiſpanice redditis, et voces Latinas pro Anglicis vel Hiſpanicis inuenit. Initium eius fuit fidelis tranſlatio programmatis *WORDS* Guillelmi Whitaker in linguam Python, ex verſione Ada que ſeruatur in [mk270/whitakers-words](https://github.com/mk270/whitakers-words). Deinde ipſum vt codicem Python vſitatum denuo diſpoſui, cum eiſdem analyſibus, inuentis clarioribus et datis in XML; et poſtea lexicon creuit ex Lewis et Short, ex De Miguel et Echave-Sustaeta pro parte Hiſpanica, et ex indice verborum medii eui Latham.

<div class="buttons">
  <a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> py-words in rete aperi</a>
  <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Speculum</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-words/releases"><i class="fas fa-download" aria-hidden="true"></i> Faſciculi</a>
</div>

<dl class="facts">
  <dt>Editio</dt><dd>3.41 (die IV menſis Decembris anni MMXXVI)</dd>
  <dt>Programmata</dt><dd>feneſtra, linea mandatorum, terminale totum quadrum occupans, pagina interretialis; etiam in KRunner et in Android</dd>
  <dt>Lexicon</dt><dd>93.373 articuli, cum ſignificationibus Anglicis et Hiſpanicis</dd>
  <dt>Interfacies</dt><dd>Anglica, Hiſpanica et Latina medii eui</dd>
  <dt>Requirit</dt><dd>Python 3.13 aut recentiorem; PySide6 pro feneſtra (ſine eo feneſtra antiquior, per Tk facta, aperitur); nichil amplius pro linea mandatorum, terminali et pagina interretiali (inſtitutores, AppImage, Flatpak et faſciculi ſecum ferunt quod eis opus eſt)</dd>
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

Quiſque articulus oſtendit partes principales et grammaticam, notas etatis, frequentie et fontis inter vncos, ſignificationem, et omnes formas quas vox eſſe poteſt, radice a terminatione diſtincta, vocalibus longis notatis (*amīc-ōrum*, *am-ābat*). Analyſes abbreuiationibus Leipzig Glossing Rules ſcribuntur (`GEN.PL`, `2SG.PRF.ACT.IND`), et in feneſtra et in pagina interretiali quelibet nota et quelibet abbreuiatio, mure ſuper eam poſito, ſe ipſam explicat. Prefixa, ſuffixa et enclitica lineam propriam habent, et ſimiliter artificia quibus opus fuit vt vox inueniretur: orthographie medii eui (*michi*, *ecclesie*, *hystorie*), perfecta ſyncopata, due voces vt vna ſcripte. Vox cum errore ſcripta non perditur: inquiſitio approximata orthographias vna littera diſtantes temptat (*amcius* inuenit *amicus*).

Inquiſitio etiam in partem contrariam procedit, a voce Anglica vel Hiſpanica ad Latinam. Feneſtra autem, terminale, linea mandatorum et pagina interretialis poſſunt, loco articulorum ipſius py-words, articulos [Logeion](https://logeion.uchicago.edu) oſtendere, quod dictionaria Latina Vniuerſitatis Chicagienſis complectitur (Lewis et Short, Gaffiot, Georges, Du Cange, DMLBS et alia). Logeion formas flexas non reſoluit; ideo py-words vocem primo reſoluit, et a Logeion lemmata eius petit.

## Programmata

Omnia eodem lexico, eiſdem optionibus et eadem hiſtoria inquiſitionum vtuntur.

### Feneſtra

`words_gui.py` via vſitata eſt qua programma adhibetur: area inquiſitionis, directio (a Latino in Anglicum vel Hiſpanicum, vel e contrario), lingua ſignificationum, et inuenta, in quibus ictus muris in prima voce articuli, vel duplex ictus in quacumque voce, eam querit. Modum obſcurum habet, ductum auxilii, optiones et duos editores lexici. Ab editione 3.37 feneſtra per Qt facta eſt, ope PySide6; vbi PySide6 deeſt, feneſtra antiquior, per Tk facta, eius loco aperitur, et in optionibus vtralibet eligi poteſt.

<figure class="screenshot">
  <img src="{{ "/images/py-words/gui_la.webp" | relative_url }}" alt="Feneſtra py-words in modo obſcuro, articulos vocis perspicio oſtendens" loading="lazy">
  <figcaption>Feneſtra, in modo obſcuro, <i>perspicio</i> queſito.</figcaption>
</figure>

### Linea mandatorum

`words.py` voces vt argumenta accipit (`python3 words.py rem acu tetigisti`), vel eas lineam poſt lineam in modo interlocutorio legit, vbi mandata vt `~E` directionem mutant et `~H` auxilium oſtendit. Faſciculos quoque legit, et inuenta eius in faſciculo ſeruari poſſunt.

<figure class="screenshot">
  <img src="{{ "/images/py-words/cli_la.webp" | relative_url }}" alt="py-words in linea mandatorum" loading="lazy">
  <figcaption>Linea mandatorum, in modo interlocutorio.</figcaption>
</figure>

### Terminale, totum quadrum occupans

`words_tui.py` eſt feneſtra in terminali: linea ad querendum, inuenta infra, et claues functionum in vltima linea oſtenſe (F2 directionem mutat, F5 linguam ſignificationum, F6 linguam interfaciei, F8 ad Logeion tranſit). Nichil requirit niſi curses, quam bibliothecam Python in Linux et macOS habet.

<figure class="screenshot">
  <img src="{{ "/images/py-words/tui_la.webp" | relative_url }}" alt="py-words in terminali, totum quadrum occupans" loading="lazy">
  <figcaption>Verſio terminalis totum quadrum occupans.</figcaption>
</figure>

### Pagina interretialis

`words_web.py` paruum ſeruitrum interretiale in computatro incipit et nauigatrum ad id aperit. Pagina omnia habet que feneſtra, editoribus exceptis, et quelibet inquiſitio ſuam inſcriptionem habet, ita vt inter ſignacula ſeruari poſſit. Idem programma, in ſeruitro publico, eſt lexicon in rete: [py-words.uniandes.edu.co](https://py-words.uniandes.edu.co/), cum ſpeculo ad [nivaca.pythonanywhere.com](https://nivaca.pythonanywhere.com/). Ibi quiſque viſitator ſuas optiones et inquiſitiones priores habet, in cruſtulis (cookies) nauigatri ſui ſeruatas, numquam in ſeruitro.

<figure class="screenshot">
  <img src="{{ "/images/py-words/web_la.webp" | relative_url }}" alt="Pagina interretialis py-words" loading="lazy">
  <figcaption>Pagina interretialis, eadem que in rete eſt.</figcaption>
</figure>

### In KRunner (KDE Plasma)

[krunner-py-words](https://github.com/{{ site.github_username }}/krunner-py-words) (editio 1.1.3) lexicon in KRunner ponit, inſtrumentum quo in KDE Plasma 6 programmata aperiuntur. Scribe `pw` et vocem Latinam, vel integram lineam, et articuli dum ſcribis apparent, quiſque cum lemmate, ſignificatione et formis ſuis; `pw ~e friend` ab Anglico vel Hiſpanico in Latinum procedit. Clauis Enter inquiſitionem in feneſtra py-words aperit, et alie actiones inuenta exſcribunt vel inquiſitionem in rete aperiunt. Programma, lexico onerato, in memoria manet, ita vt quelibet inquiſitio celeris ſit. Optiones py-words ſequitur, et paruam feneſtram optionum propriam habet (`pw ?`), pro prefixo, linguis et numero inuentorum. In Fedora, faſciculus eius in [Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/) py-words ſecum affert.

### In Android

[py-words pro Android](https://github.com/{{ site.github_username }}/py-words-android) (editio 2.17) ipſum py-words in ſe continet, cum datis eius et Python 3.13 quo currit, ita vt in telephono ſine rete operetur. Per tabellam fons a telephono ad ſitum in rete transfertur, et rurſus ad telephonum; vterque eandem paginam oſtendit, et mutato fonte inquiſitio in quadro manet. Prima vice lexicon in telephono paucis momentis oneratur, poſtea celerius. Vox vel linea Latina ex quolibet programmate queri poteſt, eam eligendo et *Look up in py-words* premendo, vel textum cum programmate communicando. Programma lingua Kotlin ſcriptum eſt, cum Chaquopy, per quod Python currit, et Android 10 aut recentiorem in inſtrumento ARM 64 bitorum requirit. Inſtitui poteſt ex [editionibus eius in GitHub](https://github.com/{{ site.github_username }}/py-words-android/releases), per [Obtainium](https://github.com/ImranR98/Obtainium), vel ex meo repoſitorio F-Droid, [nivaca.codeberg.page/fdroid](https://nivaca.codeberg.page/fdroid/); omnes tres vie eodem faſciculo APK obſignato vtuntur, ita vt quelibet renouet quod per ceteras inſtitutum eſt.

<figure class="screenshot phone">
  <img src="{{ "/images/py-words/android.webp" | relative_url }}" alt="py-words pro Android, cum analyſi vocis arma et articulo DMLBS ex Logeion" loading="lazy">
  <figcaption>py-words pro Android, cum Logeion vt fonte.</figcaption>
</figure>

## Lingue

Programmata Anglice, Hiſpanice vel Latine medii eui loquuntur: tabelle, nuntii, auxilium et optiones eorum, editores, et commentarii faſciculi configurationis. Lingua eligitur per bullam que notam eius oſtendit (EN, ES, LA), et electio pro omnibus programmatibus ſeruatur. Significationes ſunt Anglice vel Hiſpanice; cum interfacie Latina in altera harum duarum manent. Significationes Hiſpanice ex dictionariis Latino-Hiſpanicis De Miguel et Echave-Sustaeta ſumuntur vbicumque vocem habent, et cetere ex Anglico tranſlate ſunt. Alie lingue addi poſſunt, ſingulis faſciculis XML.

## Lexicon

Lexicon eſt faſciculus XML 93.373 articulorum, cuius flexiones, forme irregulares, affixa et vocales longe in faſciculis propriis ſeruantur. Ex his operibus venit:

- *WORDS*, auctore Guillelmo Whitaker (1936–2010): analyſes, flexiones et articuli originales.
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish Sources* (1965): ſenſus medii eui, voces noue et orthographie varie.
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: articuli correcti et additi, Anglice et Hiſpanice.
- C. T. Lewis et C. Short, *A Latin Dictionary* (1879), ex Perseus Digital Library: 6.653 voces rare, 1.783 nomina propria, et definitiones Anglice 30.601 articulorum.
- R. de Miguel et marchio de Morante, *Nuevo diccionario latino-español etimológico* (1867): 25.149 voces et nomina propria, et plereque ſignificationes Hiſpanice.
- *Collatinus*, auctoribus Yves Ouvrard et Philippe Verkerk: vocales longe radicum et terminationum; ordo lectionum ſecundum frequentiam, ex numeris LASLA (Université de Liège), et lectio in contextu.

Duo editores, alter in feneſtra, alter in terminali, articulos addunt, corrigunt et delent, et examinator data probat.

## Quomodo inſtituatur

Omnes editiones obſignate ſunt, et in [GitHub](https://github.com/{{ site.github_username }}/py-words/releases) inueniuntur.

| Syſtema | Quomodo |
|---|---|
| Windows, macOS | inſtitutor in ipſo ſyſtemate ex fontibus factus, per `tools/bundle-installer.py` (README docet quomodo) |
| Linux | inſtitutor (`.run`), vel AppImage, ambo cum proprio Python |
| Quodlibet ſyſtema Linux | Flatpak, vnus faſciculus ſuper runtime KDE, quod Flatpak ex Flathub petit: `flatpak install --user py-words-v.VERSION.flatpak`, deinde `flatpak run io.github.nivaca.py-words` (addito `cli`, `tui` vel `web` pro ceteris programmatibus) |
| Fedora | `sudo dnf copr enable nivaca/py-words`, deinde `sudo dnf install py-words` |
| Debian, Ubuntu | faſciculus `.deb` obſignatus |
| Android | programma, ex editionibus eius, per Obtainium vel ex F-Droid (vide ſupra) |
| Vbicumque eſt Python 3.13 | faſciculus zip, vel exemplar repoſitorii: `python3 words_gui.py` (cum PySide6 pro feneſtra), vel `uv run words_gui.py` |

Inſtitutores et faſciculi locos in tabella applicationum et mandatum `py-words` addunt (`py-words` feneſtram aperit, `py-words cli amicus` vocem querit). Vt programma ex fontibus adhibeatur, nichil conſtruendum eſt: capſula ipſa eſt programma.

## De programmate ſcripta

- Manuale vſuarii, in forma PDF: [Latine medii eui](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_la.pdf), [Anglice](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_en.pdf), [Hiſpanice](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_es.pdf).
- README, vbi omnia fuſius exponuntur: [Latine](https://github.com/{{ site.github_username }}/py-words/blob/main/README_la.md), [Anglice](https://github.com/{{ site.github_username }}/py-words/blob/main/README.md), [Hiſpanice](https://github.com/{{ site.github_username }}/py-words/blob/main/README_es.md).
- [Quomodo py-words factum ſit](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/DESCRIPTION.md) (Anglice), et [index mutationum](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md).

## Editiones

Precipui gradus, a prima editione vſque ad preſentem. [Index mutationum](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) omnes editiones habet.

<ul class="history">
  <li><span class="when">1.0</span><span>Prima editio publica: <i>WORDS</i> in Python, ex verſione eius Ada, cum datis in XML.</span></li>
  <li><span class="when">1.4–1.6</span><span>Analyſes abbreuiationibus Leipzig Glossing Rules ſcripte; dialogus optionum; inquiſitiones ab vna ſeſſione in aliam memorie mandate.</span></li>
  <li><span class="when">1.7, 1.8</span><span>Verſio terminalis totum quadrum occupans (<code>words_tui.py</code>) et pagina interretialis (<code>words_web.py</code>).</span></li>
  <li><span class="when">2.0, 2.1</span><span>Significationes in aliis linguis quam Anglica, et totum lexicon et interfacies Hiſpanice.</span></li>
  <li><span class="when">2.2–2.12</span><span>Modus obſcurus; lexicon in rete; inquiſitio approximata pro erroribus ſcribendi; ductus auxilii in quolibet programmate; feneſtra clarior.</span></li>
  <li><span class="when">2.13–2.15<br>Oct. MMXXVI</span><span>Initium repoſitorii. Lexicon cum Echave-Sustaeta et cum indice verborum medii eui Latham collatum: 44.380 articuli.</span></li>
  <li><span class="when">3.0<br>XXIII Oct.</span><span>Vocales longe, ex Collatino; plures orthographie medii eui; licentia nunc GNU GPL, verſio 3 aut poſterior.</span></li>
  <li><span class="when">3.2<br>XXV Oct.</span><span>Lewis et Short et De Miguel additi: 93.370 articuli, ſignificationibus Hiſpanicis ex De Miguel et Echave-Sustaeta denuo ſcriptis.</span></li>
  <li><span class="when">3.5–3.10<br>Nou.</span><span>AppImage pro Linux; pagina interretialis in ſeruitro publico, optionibus cuiuſque viſitatoris in cruſtulis ſeruatis; faſciculus RPM obſignatus pro Fedora.</span></li>
  <li><span class="when">3.17–3.23</span><span>Logeion vt alter fons, in omni programmate.</span></li>
  <li><span class="when">3.26–3.29</span><span>Manuale Anglice, Hiſpanice et Latine medii eui; faſciculus <code>.deb</code>; lingua interfaciei in feneſtra principali; inſtitutores pro Windows, macOS et Linux.</span></li>
  <li><span class="when">3.30, 3.31<br>XXII–XXIV Nou.</span><span>Omnes cuiuſque editionis faſciculi obſignati, cum ſummis probatoriis ſuis; vie ad programma pro Android habendum.</span></li>
  <li><span class="when">3.32, 3.33<br>XXVI–XXVII Nou.</span><span>Aditus ad Logeion ex inſtitutore pro Windows reſtitutus; in pagina interretiali publica conſenſus de cruſtulis Vniuerſitatis de los Andes.</span></li>
  <li><span class="when">3.34, 3.35<br>XXVIII Nou.</span><span>Lectiones vſitatiſſime primo loco, ex numeris LASLA, vt eis Collatinus vtitur; ſingula verba linee in contextu ſuo lecta; vocabularium textus; accentus, ſi placet. 93.373 articuli.</span></li>
  <li><span class="when">3.36<br>II Dec.</span><span>Editiones in GitHub tantum, iam ſine inſtitutoribus pro Windows et macOS (ex fontibus conſtruendis).</span></li>
  <li><span class="when">3.37–3.40<br>II–III Dec.</span><span>Feneſtra et editor per Qt (PySide6) facta, antiquioribus per Tk factis vt ſubſidio et vt optione ſeruatis; inceptum (project) uv; monitum de cruſtulis (cookies) pagine publice iterum viſibile; Flatpak iterum.</span></li>
  <li><span class="when">3.41<br>IV Dec.</span><span>Nomen proprium (ID) Flatpak, nunc <code>io.github.nivaca.py-words</code>, vt Flathub poſtulat.</span></li>
</ul>
