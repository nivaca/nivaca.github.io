---
layout: page
ref: py-words
title: py-words
subtitle: A dictionarie fro Latyn into (poſt-)modern Engliſſh and Spaigniſſh and aȝeyn, þat telleþ þe formes of þe wordes
permalink: /me/engynes/py-words/
description: py-words, a dictionarie of Latyn þat telleþ þe formes of þe wordes, maad by Nicolás Vaughan, in alle hiſe ſhapes (wyndowe, þe lyne of comaundementz, terminal, web, KRunner and Android), how to ſetten it vp, and hiſe verſiouns.
---

py-words analyſeþ declyned Latyn wordes, and hoole lynes of Latyn, into hir formes and hir entrees of þe dictionarie, wiþ þe ſignifiaunces in (poſt-)modern Engliſſh or in Spaigniſſh, and it fyndeþ þe Latyn for modern Engliſſh or Spaigniſſh wordes. It bigan as a trewe tranſlacioun into Python of þe *WORDS* of William Whitaker, fro þe verſioun in Ada þat is kept at [mk270/whitakers-words](https://github.com/mk270/whitakers-words). Þanne I ſhoop it newe as comune Python, wiþ þe ſame analyſes, a clerer ſhewynge and his data in XML, and ſiþ þanne þe dictionarie haþ woxen wiþ Lewis and Short, wiþ De Miguel and Echave-Sustaeta for þe Spaigniſſh, and wiþ Lathams liſte of wordes of þe Middel Age.

<div class="buttons">
  <a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Open py-words on þe net</a>
  <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirour</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-words/releases"><i class="fas fa-download" aria-hidden="true"></i> Drawen doun</a>
</div>

<dl class="facts">
  <dt>Verſioun</dt><dd>3.41 (þe .iiii. day of Decembre, .mmxxvi.)</dd>
  <dt>Engynes</dt><dd>a wyndowe, þe lyne of comaundementz, þe terminal þat filleþ al þe ſcreene, a page of þe web; alſo in KRunner and on Android</dd>
  <dt>Dictionarie</dt><dd>93,373 entrees, wiþ ſignifiaunces in (poſt-)modern Engliſſh and in Spaigniſſh</dd>
  <dt>Interface</dt><dd>Engliſſh, Spaigniſſh and Latyn of þe Middel Age</dd>
  <dt>Nedeþ</dt><dd>Python 3.13 or later; PySide6 for þe wyndowe (wiþouten it, þe elder wyndowe maad wiþ Tk openeþ); noþyng elles for þe lyne of comaundementz, þe terminal and þe page of þe web (þe ſetteres vp, þe AppImage, þe Flatpak and þe pakkes bryngen what hem nedeþ)</dd>
  <dt>Licence</dt><dd>GNU General Public License, verſioun 3 or later</dd>
  <dt>Code</dt><dd><a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></dd>
</dl>

## What it ȝeueþ

Wryte *laudatus*, and py-words ſeiþ what it may be:

<pre><code>laudatus
  laudo, laudare, laudavi, laudatus  verb, 1st conjugation  [XXXAX]
    recommend; praise, approve, extol; call upon, name; deliver eulogy on;
    laudat-us      PRF.PASS.PTCP.NOM.SG.M
    participle + est  3SG.PRF.PASS.IND
</code></pre>

Ech entree ſheweþ hiſe principal parties and his gramere, þe notes of his age, of his frequence and of his ſource wiþinne brakettes, þe ſignifiaunce, and euery forme þat þe word may be, writen as ſtemme and endynge wiþ þe longe vowels marked (*amīc-ōrum*, *am-ābat*). Þe analyſes vſen þe abreuiaciouns of þe Leipzig Glossing Rules (`GEN.PL`, `2SG.PRF.ACT.IND`), and in þe wyndowe and on þe page of þe web ech note and ech abreuiacioun expowneþ itſelf vnder þe mous. Prefixes, ſuffixes and enclitikes ben ſhewed on a lyne by hemſelf, and ſo ben þe ſleiȝtes þat ben nedeful to fynden a word: ſpellynges of þe Middel Age (*michi*, *ecclesie*, *hystorie*), perfites ſyncopate, two wordes writen as oon. A word wiþ a myſwritynge is nat loſt: þe ſekynge by lykneſſe aſſayeþ þe ſpellynges þat ben oo lettre awey (*amcius* fyndeþ *amicus*).

Þe ſekynge gooþ eek þat oþer wey, fro a word of (poſt-)modern Engliſſh or of Spaigniſſh to þe Latyn. And þe wyndowe, þe terminal, þe lyne of comaundementz and þe page of þe web may ſhewe, in ſtede of þe entrees of py-words itſelf, þo of [Logeion](https://logeion.uchicago.edu), þe Latyn dictionaries of þe Vniuerſitee of Chicago (Lewis and Short, Gaffiot, Georges, Du Cange, þe DMLBS and oþere). Logeion analyſeþ nat declyned formes, and þerfore py-words analyſeþ þe word firſt and axeþ Logeion for hiſe lemmes.

## Þe engynes

Alle þei han in commune þe ſame dictionarie, þe ſame ſettynges and þe ſame hiſtorie of ſekynges.

### Þe wyndowe

`words_gui.py` is þe vſuel wey to vſen it: a box for to ſeken, þe direccioun (fro Latyn into (poſt-)modern Engliſſh or Spaigniſſh, or aȝeyn), þe langage of þe ſignifiaunces, and þe fyndynges, where a clik on þe firſte word of an entree, or a double clik on any word, ſekeþ it. It haþ a derk mode, a gyde of help, ſettynges, and þe two editours of þe dictionarie. Siþ verſioun 3.37 þe wyndowe is maad wiþ Qt, by PySide6; where PySide6 lakkeþ, þe elder wyndowe, maad wiþ Tk, openeþ in his ſtede, and þe ſettynges may cheſe eyþer.

<figure class="screenshot">
  <img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="Þe wyndowe of py-words in derk mode, ſhewynge þe entrees of perspicio" loading="lazy">
  <figcaption>Þe wyndowe, in derk mode, wiþ <i>perspicio</i>.</figcaption>
</figure>

### Þe lyne of comaundementz

`words.py` takeþ þe wordes as argumentz (`python3 words.py rem acu tetigisti`), or redeþ hem oon lyne after anoþer in a ſeſſioun of queſtioun and anſwere, where comaundementz ſwich as `~E` chaungen þe direccioun and `~H` ſheweþ þe help. It redeþ eek files, and what it ſheweþ may be kept in a file.

<figure class="screenshot">
  <img src="{{ "/images/py-words/cli_en.webp" | relative_url }}" alt="py-words on þe lyne of comaundementz" loading="lazy">
  <figcaption>Þe lyne of comaundementz, in a ſeſſioun of queſtioun and anſwere.</figcaption>
</figure>

### Þe terminal, þat filleþ al þe ſcreene

`words_tui.py` is þe wyndowe in a terminal: a lyne for to ſeken, þe fyndynges byneþe, and þe keyes of funccioun ſhewed on þe laſte lyne (F2 chaungeþ þe direccioun, F5 þe langage of þe ſignifiaunces, F6 þat of þe interface, F8 paſſeþ to Logeion). It nedeþ noþyng but curses, which Python haþ on Linux and macOS.

<figure class="screenshot">
  <img src="{{ "/images/py-words/tui_en.webp" | relative_url }}" alt="py-words in a terminal þat filleþ al þe ſcreene" loading="lazy">
  <figcaption>Þe verſioun for þe terminal þat filleþ al þe ſcreene.</figcaption>
</figure>

### Þe page of þe web

`words_web.py` bigynneþ a ſmal ſeruour of þe web on þe computour and openeþ þe browſer at it. Þe page haþ al þat þe wyndowe haþ, ſaue þe editours, and ech ſekynge haþ his owene addreſſe, ſo þat it may be kept among þe merkes. Þe ſame engyn, on a commune ſeruour, is þe dictionarie on þe net: [py-words.uniandes.edu.co](https://py-words.uniandes.edu.co/), wiþ a mirour at [nivaca.pythonanywhere.com](https://nivaca.pythonanywhere.com/). Þere ech viſitour haþ his owene ſettynges and his former ſekynges, kept in þe cookies of his browſer and neuere on þe ſeruour.

<figure class="screenshot">
  <img src="{{ "/images/py-words/web_en.webp" | relative_url }}" alt="Þe page of þe web of py-words" loading="lazy">
  <figcaption>Þe page of þe web, þe ſame þat is on þe net.</figcaption>
</figure>

### In KRunner (KDE Plasma)

[krunner-py-words](https://github.com/{{ site.github_username }}/krunner-py-words) (verſioun 1.1.3) putteþ þe dictionarie in KRunner, þat ſtarteþ engynes in KDE Plasma 6. Wryte `pw` and a Latyn word, or an hool lyne, and þe entrees apperen as ȝe wryten, ech wiþ his forme of þe dictionarie, his ſignifiaunce and hiſe formes; `pw ~e friend` gooþ fro (poſt-)modern Engliſſh or Spaigniſſh into Latyn. Þe keye Enter openeþ þe ſekynge in þe wyndowe of py-words, and oþere acciouns copien þe fyndynges or openen þe ſekynge on þe net. It dwelleþ in memorie wiþ þe dictionarie ycharged, ſo þat ech queſtioun is ſwift. It foloweþ þe ſettynges of py-words, and haþ a ſmal wyndowe of ſettynges of his owene (`pw ?`) for þe prefix, þe langages and þe nombre of fyndynges. On Fedora, his pakke on [Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/) bryngeþ py-words wiþ it.

### On Android

[py-words for Android](https://github.com/{{ site.github_username }}/py-words-android) (verſioun 2.17) bereþ py-words itſelf, wiþ his data and a Python 3.13 to rennen it, ſo þat it werkeþ on þe telephoun wiþouten þe Internet. A rolle chaungeþ þe ſource to þe ſite on þe net, and aȝeyn; boþe ſhewen þe ſame page, and whan þe ſource is chaunged þe ſekynge dwelleþ on þe ſcreene. Þe firſte tyme, þe dictionarie takeþ a fewe ſecoundes to chargen on þe telephoun, and laſſe afterward. A word or a lyne of Latyn may be ſouȝt fro any engyn, by markynge it and cheſynge *Look up in py-words*, or by ſendynge þe text to þe engyn. Þe engyn is writen in Kotlin, wiþ Chaquopy to rennen Python, and nedeþ Android 10 or later on an ARM inſtrument of 64 bits. It may be ſet vp fro hiſe [ediciouns on GitHub](https://github.com/{{ site.github_username }}/py-words-android/releases), wiþ [Obtainium](https://github.com/ImranR98/Obtainium), or fro myn owene F-Droid repoſitorie, [nivaca.codeberg.page/fdroid](https://nivaca.codeberg.page/fdroid/); alle þre vſen þe ſame ſeeled APK, ſo þat any oon of hem reneweþ þat which þe oþere ſette vp.

<figure class="screenshot phone">
  <img src="{{ "/images/py-words/android.webp" | relative_url }}" alt="py-words for Android, wiþ þe analyſe of arma and þe entree of þe DMLBS fro Logeion" loading="lazy">
  <figcaption>py-words for Android, wiþ Logeion as þe ſource.</figcaption>
</figure>

## Langages

Þe engynes ſpeken Engliſſh, Spaigniſſh or Latyn of þe Middel Age: hir rolles, meſſages, help and ſettynges, þe editours and þe gloſes of þe file of ſettynges. Þe langage is choſen wiþ a botoun þat ſheweþ his code (EN, ES, LA), and þe choys is kept for euery engyn. Þe ſignifiaunces ben in (poſt-)modern Engliſſh or in Spaigniſſh; wiþ þe Latyn interface þei dwellen in oon of þeſe two. Þe Spaigniſſh ſignifiaunces comen fro þe Latyn-Spaigniſſh dictionaries of De Miguel and Echave-Sustaeta whereſo þei han þe word, and þe remenaunt were tranſlated fro þe Engliſſh. Oþere langages may be added, oo file of XML for ech.

## Þe dictionarie

Þe dictionarie is a file of XML of 93,373 entrees, wiþ his declynynges, irregular formes, affixes and longe vowels in files of hir owene. It comeþ fro þeſe werkes:

- *WORDS*, by William Whitaker (1936–2010): þe analyſes, þe declynynges and þe original entrees.
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish Sources* (1965): ſenſes of þe Middel Age, newe wordes and variaunt ſpellynges.
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: entrees amended and added, in modern Engliſſh and Spaigniſſh.
- C. T. Lewis and C. Short, *A Latin Dictionary* (1879), fro þe Perseus Digital Library: 6,653 rare wordes, 1,783 names, and þe modern Engliſſh diffinicions of 30,601 entrees.
- R. de Miguel and þe Marqués de Morante, *Nuevo diccionario latino-español etimológico* (1867): 25,149 wordes and names, and þe mooſte part of þe Spaigniſſh ſignifiaunces.
- *Collatinus*, by Yves Ouvrard and Philippe Verkerk: þe longe vowels of þe ſtemmes and endynges; þe ordre of þe redynges by how ofte þei fallen, fro þe rekenynges of þe LASLA (Université de Liège), and þe redynge of a word by þe wordes aboute it.

Two editours, oon in a wyndowe and oon in þe terminal, adden, amenden and doon awey entrees, and an examynour preueþ þe data.

## How to ſetten it vp

Euery edicioun is ſeeled, and is on [GitHub](https://github.com/{{ site.github_username }}/py-words/releases).

| Syſteme | How |
|---|---|
| Windows, macOS | a ſettere vp maad on þat ſyſteme fro þe ſources, wiþ `tools/bundle-installer.py` (þe README telleþ how) |
| Linux | a ſettere vp (`.run`), or an AppImage, boþe wiþ hir owene Python |
| Any Linux | þe Flatpak, oo file on þe runtime of KDE, which Flatpak feccheþ fro Flathub: `flatpak install --user py-words-v.VERSION.flatpak`, þanne `flatpak run io.github.nivaca.py-words` (adde `cli`, `tui` or `web` for þe oþere engynes) |
| Fedora | `sudo dnf copr enable nivaca/py-words`, þanne `sudo dnf install py-words` |
| Debian, Ubuntu | a ſeeled `.deb` pakke |
| Android | þe engyn, fro hiſe ediciouns, Obtainium or F-Droid (ſe aboue) |
| Whereſo is Python 3.13 | þe zip, or a copie of þe repoſitorie: `python3 words_gui.py` (wiþ PySide6 for þe wyndowe), or `uv run words_gui.py` |

Þe ſetteres vp and þe pakkes adden entrees to þe rolles and a comaundement `py-words` (`py-words` openeþ þe wyndowe, `py-words cli amicus` ſekeþ a word). To vſen it fro þe ſources þer is noþyng to maken: þe folder is þe engyn.

## Writtes þerof

- Þe book of þe vſere, in PDF: [Engliſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_en.pdf), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_es.pdf), [Latyn of þe Middel Age](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_la.pdf).
- Þe README, wiþ al at lengþe: [Engliſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/README_es.md), [Latyn](https://github.com/{{ site.github_username }}/py-words/blob/main/README_la.md).
- [How py-words was maad](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/DESCRIPTION.md), and þe [regiſtre of chaunges](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md).

## Verſiouns

Þe chief ſteppes, fro þe firſte verſioun to þis preſent oon. Þe [regiſtre of chaunges](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) haþ euery verſioun.

<ul class="history">
  <li><span class="when">1.0</span><span>Þe firſte commune verſioun: <i>WORDS</i> in Python, fro his verſioun in Ada, wiþ his data in XML.</span></li>
  <li><span class="when">1.4–1.6</span><span>Þe analyſes writen wiþ þe abreuiaciouns of þe Leipzig Glossing Rules; a dialoge of ſettynges; þe ſekynges remembred fro oo ſeſſioun to anoþer.</span></li>
  <li><span class="when">1.7, 1.8</span><span>Þe verſioun for þe terminal þat filleþ al þe ſcreene (<code>words_tui.py</code>) and þe page of þe web (<code>words_web.py</code>).</span></li>
  <li><span class="when">2.0, 2.1</span><span>Signifiaunces in oþere langages þan (poſt-)modern Engliſſh, and al þe dictionarie and þe interface in Spaigniſſh.</span></li>
  <li><span class="when">2.2–2.12</span><span>Derk mode; þe dictionarie on þe net; a ſekynge by lykneſſe for myſwritynges; a gyde of help in ech engyn; a clerer wyndowe.</span></li>
  <li><span class="when">2.13–2.15<br>Oct. .mmxxvi.</span><span>Þe repoſitorie bigynneþ. Þe dictionarie compared wiþ Echave-Sustaeta and wiþ Lathams liſte of wordes of þe Middel Age: 44,380 entrees.</span></li>
  <li><span class="when">3.0<br>.xxiii. Oct.</span><span>Þe longe vowels, fro Collatinus; mo ſpellynges of þe Middel Age; þe licence bicomeþ þe GNU GPL, verſioun 3 or later.</span></li>
  <li><span class="when">3.2<br>.xxv. Oct.</span><span>Lewis and Short and De Miguel added: 93,370 entrees, wiþ þe Spaigniſſh ſignifiaunces writen newe fro De Miguel and Echave-Sustaeta.</span></li>
  <li><span class="when">3.5–3.10<br>Nou.</span><span>An AppImage for Linux; þe page of þe web on a commune ſeruour, wiþ þe ſettynges of ech viſitour in cookies; a ſeeled RPM pakke for Fedora.</span></li>
  <li><span class="when">3.17–3.23</span><span>Logeion as a ſecounde ſource, in euery engyn.</span></li>
  <li><span class="when">3.26–3.29</span><span>Þe book of þe vſere in Engliſſh, Spaigniſſh and Latyn of þe Middel Age; a <code>.deb</code> pakke; þe langage of þe interface in þe principal wyndowe; ſetteres vp for Windows, macOS and Linux.</span></li>
  <li><span class="when">3.30, 3.31<br>.xxii.–.xxiiii. Nou.</span><span>Euery file of an edicioun ſeeled, wiþ hiſe ſommes of preuynge; þe weyes to geten þe engyn for Android.</span></li>
  <li><span class="when">3.32, 3.33<br>.xxvi.–.xxvii. Nou.</span><span>Logeion yreched aȝeyn fro þe ſettere vp for Windows; þe aſſent to cookies of þe Universidad de los Andes on þe commune page of þe web.</span></li>
  <li><span class="when">3.34, 3.35<br>.xxviii. Nou.</span><span>Þe mooſte vſuel redynges firſt, by þe rekenynges of þe LASLA, as Collatinus vſeþ hem; ech word of a lyne red by þe wordes aboute it; þe liſte of þe wordes of a text; þe accent, ȝif men wol. 93,373 entrees.</span></li>
  <li><span class="when">3.36<br>.ii. Dec.</span><span>Ediciouns on GitHub oonly; no mo ſetteres vp for Windows and macOS in hem (þei ben maad fro þe ſources).</span></li>
  <li><span class="when">3.37–3.40<br>.ii.–.iii. Dec.</span><span>Þe wyndowe and þe editour maad wiþ Qt (PySide6), wiþ þe elder oones in Tk kept in ſtore and as a choys in þe ſettynges; an empriſe (project) of uv; þe baner of cookies of þe commune page ſhewed aȝeyn; a Flatpak aȝeyn.</span></li>
  <li><span class="when">3.41<br>.iiii. Dec.</span><span>Þe ID of þe Flatpak, now <code>io.github.nivaca.py-words</code>, as Flathub axeþ.</span></li>
</ul>
