---
layout: page
ref: py-words
title: py-words
subtitle: A word-hoord from Latyn into (poſt-)modern Engliſſh and Spaigniſſh and aȝeyn, þat telleþ þe ſhapes of þe wordes
permalink: /me/engynes/py-words/
description: py-words, a word-hoord of Latyn þat telleþ þe ſhapes of þe wordes, maad by Nicolás Vaughan, in alle hiſe ſhapes (wyndowe, heſte-lyne, ende-ſtede, webbe, KRunner and Android), how to ſetten it vp, and hiſe verſiouns.
---

py-words vnbyndeþ (analyses) bowed (inflected) Latyn wordes, and hoole lynes of Latyn, into hir ſhapes (forms) and hir heed-wordes (entries) in þe word-hoord (dictionary), wiþ þe meenynges in (poſt-)modern Engliſſh or in Spaigniſſh, and it fyndeþ þe Latyn for modern Engliſſh or Spaigniſſh wordes. It bigan as a trewe ouerſettynge (translation) into Python of þe *WORDS* of William Whitaker, from þe ſhap in Ada þat is kept at [mk270/whitakers-words](https://github.com/mk270/whitakers-words). Þanne I ſhoop it newe as wonted Python, wiþ þe ſame vnbyndynges, a clerer ſhewynge and his tellynges (data) in XML, and ſiþen haþ þe word-hoord woxen wiþ Lewis and Short, wiþ De Miguel and Echave-Sustaeta for þe Spaigniſſh, and wiþ Lathams word-rewe of þe Middel Elde.

<div class="buttons">
  <a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Open py-words on þe world-nette</a>
  <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Twyn-ſtede</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-words/releases"><i class="fas fa-download" aria-hidden="true"></i> Bokes</a>
</div>

<dl class="facts">
  <dt>Verſioun</dt><dd>3.41 (þe .iiii. day of Decembre, .mmxxvi.)</dd>
  <dt>Craftes</dt><dd>a wyndowe, þe heſte-lyne (command line), þe ende-ſtede (terminal) þat filleþ al þe ſhewe-glas (screen), a leef of þe webbe (web page); alſo in KRunner and on Android</dd>
  <dt>Word-hoord</dt><dd>93,373 heed-wordes, wiþ meenynges in modern Engliſſh and in Spaigniſſh</dd>
  <dt>Face</dt><dd>Engliſſh, Spaigniſſh and Latyn of þe Middel Elde</dd>
  <dt>Nedeþ</dt><dd>Python 3.13 or later; PySide6 for þe wyndowe (wiþouten it, þe elder wyndowe maad wiþ Tk openeþ); no þing elles for þe heſte-lyne, þe ende-ſtede and þe leef of þe webbe (þe ſetteres vp, þe AppImage, þe Flatpak and þe pakkes bryngen what hem nedeþ)</dd>
  <dt>Leue</dt><dd>GNU General Public License, verſioun 3 or later</dd>
  <dt>Welle-writ</dt><dd><a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></dd>
</dl>

## What it ȝeueþ

Write *laudatus*, and py-words ſeiþ what it may be:

<pre><code>laudatus
  laudo, laudare, laudavi, laudatus  verb, 1st conjugation  [XXXAX]
    recommend; praise, approve, extol; call upon, name; deliver eulogy on;
    laudat-us      PRF.PASS.PTCP.NOM.SG.M
    participle + est  3SG.PRF.PASS.IND
</code></pre>

Ech heed-word ſheweþ hiſe heed-deles (principal parts) and his ſpeche-lore (grammar), þe tokenes of his elde, of his ofteneſſe and of his ſpryng wiþinne hokes (brackets), þe meenynge, and euery ſhap þat þe word may take, writen as ſtemme and endynge wiþ þe longe ſteuene-lettres (vowels) merked (*amīc-ōrum*, *am-ābat*). Þe vnbyndynges vſen þe ſhortynges (abbreviations) of þe Leipzig Glossing Rules (`GEN.PL`, `2SG.PRF.ACT.IND`), and in þe wyndowe and on þe leef of þe webbe ech token and ech ſhortynge vnfoldeþ itſelf vnder þe mous. Fore-ſettynges, after-ſettynges and hangynge wordes (prefixes, suffixes, enclitics) ben ſhewed on a lyne by hemſelf, and ſo ben þe ſleiȝtes þat ben nedeful to fynden a word: ſpellynges of þe Middel Elde (*michi*, *ecclesie*, *hystorie*), ſhorted fuldoon tydes (syncopated perfects), two wordes writen as oon. A word wiþ a myſwritynge (typo) is nat loſt: þe ſekynge by lykneſſe (fuzzy search) fondeþ þe ſpellynges þat ben oo lettre awey (*amcius* fyndeþ *amicus*).

Þe ſekynge gooþ eek þat oþer wey, from a word of modern Engliſſh or of Spaigniſſh to þe Latyn. And þe wyndowe, þe ende-ſtede, þe heſte-lyne and þe leef of þe webbe may ſhewe, in ſtede of þe heed-wordes of py-words itſelf, þo of [Logeion](https://logeion.uchicago.edu), þe Latyn word-hoordes of þe lore-hous (University) of Chicago (Lewis and Short, Gaffiot, Georges, Du Cange, þe DMLBS and oþere). Logeion vnbyndeþ nat bowed ſhapes, and þerfore py-words vnbyndeþ þe word firſt and axeþ Logeion for hiſe heed-ſhapes (lemmas).

## Þe craftes

Alle þei deelen þe ſame word-hoord, þe ſame ſettynges and þe ſame tale of ſekynges.

### Þe wyndowe

`words_gui.py` is þe wonted wey to vſen it: a box for to ſeken, þe wey of þe ſekynge (from Latyn into modern Engliſſh or Spaigniſſh, or aȝeyn), þe ſpeche of þe meenynges, and þe fyndynges, where a clik on þe firſte word of a heed-word, or a twyfold clik on any word, ſekeþ it. It haþ a derk wiſe (dark mode), a helpe-bok, ſettynges, and þe two beteres (editors) of þe word-hoord. Siþ verſioun 3.37 þe wyndowe is maad wiþ Qt, by PySide6; where PySide6 lakkeþ, þe elder wyndowe, maad wiþ Tk, openeþ in his ſtede, and men may cheſen eyþer in þe ſettynges.

<figure class="screenshot">
  <img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="Þe wyndowe of py-words in derk wiſe, ſhewynge þe heed-wordes of perspicio" loading="lazy">
  <figcaption>Þe wyndowe, in derk wiſe, wiþ <i>perspicio</i>.</figcaption>
</figure>

### Þe heſte-lyne

`words.py` takeþ þe wordes ȝiuen after it (`python3 words.py rem acu tetigisti`), or redeþ hem oon lyne after anoþer in a ſittynge of axynge and anſwere, where heſtes (commands) ſwiche as `~E` turnen þe wey and `~H` ſheweþ þe helpe. It redeþ eek writtes (files), and what it ſheweþ may be kept in a writ.

<figure class="screenshot">
  <img src="{{ "/images/py-words/cli_en.webp" | relative_url }}" alt="py-words on þe heſte-lyne" loading="lazy">
  <figcaption>Þe heſte-lyne, in a ſittynge of axynge and anſwere.</figcaption>
</figure>

### Þe ende-ſtede, þat filleþ al þe ſhewe-glas

`words_tui.py` is þe wyndowe in an ende-ſtede: a lyne for to ſeken, þe fyndynges byneþe, and þe werk-keyes (function keys) ſhewed on þe laſte lyne (F2 turneþ þe wey, F5 þe ſpeche of þe meenynges, F6 þat of þe face, F8 gooþ ouer to Logeion). It nedeþ no þing but curses, which Python haþ on Linux and macOS.

<figure class="screenshot">
  <img src="{{ "/images/py-words/tui_en.webp" | relative_url }}" alt="py-words in an ende-ſtede þat filleþ al þe ſhewe-glas" loading="lazy">
  <figcaption>Þe ſhap for þe ende-ſtede þat filleþ al þe ſhewe-glas.</figcaption>
</figure>

### Þe leef of þe webbe

`words_web.py` bigynneþ a ſmal ȝiuere (server) of þe webbe on þe rekenere (computer) and openeþ it in þe webbe-redere (browser). Þe leef haþ al þat þe wyndowe haþ, ſaue þe beteres, and ech ſekynge haþ his owene webbe-ſtede (address), ſo þat it may be kept among þe bok-merkes (bookmarks). Þe ſame craft, on a ȝiuere open to alle, is þe word-hoord on þe world-nette (online): [py-words.uniandes.edu.co](https://py-words.uniandes.edu.co/), wiþ a twyn-ſtede (mirror) at [nivaca.pythonanywhere.com](https://nivaca.pythonanywhere.com/). Þere ech comere (visitor) haþ his owene ſettynges and his former ſekynges, kept in þe cookies of his webbe-redere and neuere on þe ȝiuere.

<figure class="screenshot">
  <img src="{{ "/images/py-words/web_en.webp" | relative_url }}" alt="Þe leef of þe webbe of py-words" loading="lazy">
  <figcaption>Þe leef of þe webbe, þe ſame þat is on þe world-nette.</figcaption>
</figure>

### In KRunner (KDE Plasma)

[krunner-py-words](https://github.com/{{ site.github_username }}/krunner-py-words) (verſioun 1.1.4) putteþ þe word-hoord in KRunner, þe ſtartere of craftes (launcher) of KDE Plasma 6. Write `pw` and a Latyn word, or an hool lyne, and þe heed-wordes ſhewen hem as ȝe writen, ech wiþ his ſhap in þe word-hoord, his meenynge and hiſe ſhapes; `pw ~e friend` gooþ from modern Engliſſh or Spaigniſſh into Latyn. Þe keye Enter openeþ þe ſekynge in þe wyndowe of py-words, and oþere dedes eft-writen (copy) þe fyndynges or openen þe ſekynge on þe world-nette. It dwelleþ in mynde (memory) wiþ þe word-hoord yladen, ſo þat ech axynge is ſwift. It folweþ þe ſettynges of py-words, and haþ a ſmal wyndowe of ſettynges of his owene (`pw ?`) for þe fore-ſettynge, þe ſpeches and þe tale of fyndynges. On Fedora, his pakke on [Copr](https://copr.fedorainfracloud.org/coprs/nivaca/krunner-py-words/) bryngeþ py-words wiþ it.

### On Android

[py-words for Android](https://github.com/{{ site.github_username }}/py-words-android) (verſioun 2.17) bereþ py-words itſelf, wiþ his tellynges and a Python 3.13 for to rennen it, ſo þat it werkeþ on þe fer-ſpekere (phone) wiþouten þe world-nette (Internet). A cheſynge-rewe (menu) ſhifteþ þe ſpryng (source) to þe webbe-ſtede on þe world-nette, and aȝeyn; boþe ſhewen þe ſame leef, and whan þe ſpryng is ſhifted þe ſekynge dwelleþ on þe ſhewe-glas. Þe firſte tyme it nedeþ a fewe ſecoundes er þe word-hoord be laden on þe fer-ſpekere, and laſſe afterward. A word or a lyne of Latyn may be ſouȝt from any craft, by merkynge it and cheſynge *Look up in py-words*, or by ſendynge þe writynge to þe craft. Þe craft is writen in Kotlin, wiþ Chaquopy for to rennen Python, and nedeþ Android 10 or later on an ARM tole of 64 bits. It may be ſet vp from hiſe [forþ-ſendynges (releases) on GitHub](https://github.com/{{ site.github_username }}/py-words-android/releases), wiþ [Obtainium](https://github.com/ImranR98/Obtainium), or from myn owene F-Droid hoord (repository), [nivaca.codeberg.page/fdroid](https://nivaca.codeberg.page/fdroid/); alle þre vſen þe ſame ytokned (signed) APK, ſo þat any oon of hem neweþ þat which þe oþere ſette vp.

<figure class="screenshot phone">
  <img src="{{ "/images/py-words/android.webp" | relative_url }}" alt="py-words for Android, wiþ þe vnbyndynge of arma and þe heed-word of þe DMLBS from Logeion" loading="lazy">
  <figcaption>py-words for Android, wiþ Logeion as þe ſpryng.</figcaption>
</figure>

## Speches

Þe craftes ſpeken Engliſſh, Spaigniſſh or Latyn of þe Middel Elde: hir cheſynge-rewes, erendes (messages), helpe and ſettynges, þe beteres and þe biwritynges (comments) of þe writ of ſettynges. Þe ſpeche is choſen wiþ a knop (button) þat ſheweþ his token (EN, ES, LA), and þe cheſynge is kept for euery craft. Þe meenynges ben in modern Engliſſh or in Spaigniſſh; wiþ þe Latyn face þei dwellen in oon of þeſe two. Þe Spaigniſſh meenynges comen from þe Latyn-Spaigniſſh word-hoordes of De Miguel and Echave-Sustaeta whereſo þei han þe word, and þe oþere were ouerſet from þe modern Engliſſh. Oþere ſpeches may be eked, oo writ of XML for ech.

## Þe word-hoord

Þe word-hoord is a writ of XML of 93,373 heed-wordes, wiþ his bowynges (inflections), vnrewly ſhapes, fore- and after-ſettynges and longe ſteuene-lettres in writtes of hir owene. It comeþ from þeſe werkes:

- *WORDS*, by William Whitaker (1936–2010): þe vnbyndynges, þe bowynges and þe firſte heed-wordes.
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish Sources* (1965): meenynges of þe Middel Elde, newe wordes and oþere ſpellynges.
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: heed-wordes beted and eked, in modern Engliſſh and Spaigniſſh.
- C. T. Lewis and C. Short, *A Latin Dictionary* (1879), from þe Perseus Digital Library: 6,653 ſelde wordes, 1,783 names, and þe modern Engliſſh meenynges of 30,601 heed-wordes.
- R. de Miguel and þe Marqués de Morante, *Nuevo diccionario latino-español etimológico* (1867): 25,149 wordes and names, and þe mooſte deel of þe Spaigniſſh meenynges.
- *Collatinus*, by Yves Ouvrard and Philippe Verkerk: þe longe ſteuene-lettres of þe ſtemmes and endynges; þe rewe of þe redynges by how ofte þei fallen, from þe tellynges of þe LASLA (Université de Liège), and þe redynge of a word by þe wordes aboute it.

Two beteres, oon in a wyndowe and oon in þe ende-ſtede, eken, beten and doon awey heed-wordes, and a fondere (checker) fondeþ þe tellynges.

## How to ſetten it vp

Euery forþ-ſendynge is ytokned, and is on [GitHub](https://github.com/{{ site.github_username }}/py-words/releases).

| Ground (system) | How |
|---|---|
| Windows, macOS | a ſettere vp maad on þat ground from þe welle-writ (source code), wiþ `tools/bundle-installer.py` (þe README telleþ how) |
| Linux | a ſettere vp (`.run`), or an AppImage, boþe wiþ hir owene Python |
| Any Linux | þe Flatpak, oo writ on þe rennynge-ground (runtime) of KDE, which Flatpak feccheþ from Flathub: `flatpak install --user py-words-v.VERSION.flatpak`, þanne `flatpak run io.github.nivaca.py-words` (adde `cli`, `tui` or `web` for þe oþere craftes) |
| Fedora | `sudo dnf copr enable nivaca/py-words`, þanne `sudo dnf install py-words` |
| Debian, Ubuntu | an ytokned `.deb` pakke |
| Android | þe craft, from hiſe forþ-ſendynges, Obtainium or F-Droid (ſee aboue) |
| Whereſo is Python 3.13 | þe zip, or an eft-writ (clone) of þe hoord: `python3 words_gui.py` (wiþ PySide6 for þe wyndowe), or `uv run words_gui.py` |

Þe ſetteres vp and þe pakkes eken lynes to þe cheſynge-rewes and an heſte `py-words` (`py-words` openeþ þe wyndowe, `py-words cli amicus` ſekeþ a word). For to vſen it from þe welle-writ þere is no þing to maken: þe ſhryne (folder) is þe craft.

## Writtes þerof

- Þe book of þe brukere (user manual), in PDF: [Engliſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_en.pdf), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_es.pdf), [Latyn of þe Middel Elde](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/MANUAL_la.pdf).
- Þe README, wiþ al at lengþe: [Engliſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-words/blob/main/README_es.md), [Latyn](https://github.com/{{ site.github_username }}/py-words/blob/main/README_la.md).
- [How py-words was maad](https://github.com/{{ site.github_username }}/py-words/blob/main/docs/DESCRIPTION.md), and þe [tale of ſhiftes](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) (changelog).

## Verſiouns

Þe chief ſteppes, from þe firſte verſioun to þis preſent. Þe [tale of ſhiftes](https://github.com/{{ site.github_username }}/py-words/blob/main/CHANGELOG.md) haþ euery verſioun.

<ul class="history">
  <li><span class="when">1.0</span><span>Þe firſte verſioun open to alle: <i>WORDS</i> in Python, from his ſhap in Ada, wiþ his tellynges in XML.</span></li>
  <li><span class="when">1.4–1.6</span><span>Þe vnbyndynges writen wiþ þe ſhortynges of þe Leipzig Glossing Rules; an axynge-wyndowe (dialog) of ſettynges; þe ſekynges kept in mynde from oo ſittynge to anoþer.</span></li>
  <li><span class="when">1.7, 1.8</span><span>Þe ſhap for þe ende-ſtede þat filleþ al þe ſhewe-glas (<code>words_tui.py</code>) and þe leef of þe webbe (<code>words_web.py</code>).</span></li>
  <li><span class="when">2.0, 2.1</span><span>Meenynges in oþere ſpeches þan modern Engliſſh, and al þe word-hoord and þe face in Spaigniſſh.</span></li>
  <li><span class="when">2.2–2.12</span><span>Derk wiſe; þe word-hoord on þe world-nette; a ſekynge by lykneſſe for myſwritynges; a helpe-bok in ech craft; a clerer wyndowe.</span></li>
  <li><span class="when">2.13–2.15<br>Oct. .mmxxvi.</span><span>Þe hoord bigynneþ. Þe word-hoord meten wiþ Echave-Sustaeta and wiþ Lathams word-rewe of þe Middel Elde: 44,380 heed-wordes.</span></li>
  <li><span class="when">3.0<br>.xxiii. Oct.</span><span>Þe longe ſteuene-lettres, from Collatinus; mo ſpellynges of þe Middel Elde; þe leue bicomeþ þe GNU GPL, verſioun 3 or later.</span></li>
  <li><span class="when">3.2<br>.xxv. Oct.</span><span>Lewis and Short and De Miguel eked: 93,370 heed-wordes, wiþ þe Spaigniſſh meenynges writen newe from De Miguel and Echave-Sustaeta.</span></li>
  <li><span class="when">3.5–3.10<br>Nou.</span><span>An AppImage for Linux; þe leef of þe webbe on a ȝiuere open to alle, wiþ þe ſettynges of ech comere in cookies; an ytokned RPM pakke for Fedora.</span></li>
  <li><span class="when">3.17–3.23</span><span>Logeion as an oþer ſpryng, in euery craft.</span></li>
  <li><span class="when">3.26–3.29</span><span>Þe book of þe brukere in Engliſſh, Spaigniſſh and Latyn of þe Middel Elde; a <code>.deb</code> pakke; þe ſpeche of þe face in þe chief wyndowe; ſetteres vp for Windows, macOS and Linux.</span></li>
  <li><span class="when">3.30, 3.31<br>.xxii.–.xxiiii. Nou.</span><span>Euery writ of a forþ-ſendynge ytokned, wiþ hiſe tale-tokenes (checksums); þe weyes to geten þe craft for Android.</span></li>
  <li><span class="when">3.32, 3.33<br>.xxvi.–.xxvii. Nou.</span><span>Logeion yreched aȝeyn from þe ſettere vp for Windows; þe leue for cookies of þe Universidad de los Andes on þe open leef of þe webbe.</span></li>
  <li><span class="when">3.34, 3.35<br>.xxviii. Nou.</span><span>Þe redynges þat fallen mooſt ofte firſt, by þe tellynges of þe LASLA, as Collatinus vſeþ hem; ech word of a lyne red by þe wordes aboute it; þe word-rewe of a writynge; þe heuy ſteuene (stress), ȝif men wol. 93,373 heed-wordes.</span></li>
  <li><span class="when">3.36<br>.ii. Dec.</span><span>Forþ-ſendynges on GitHub oonly; no mo ſetteres vp for Windows and macOS in hem (þei ben maad from þe welle-writ).</span></li>
  <li><span class="when">3.37–3.40<br>.ii.–.iii. Dec.</span><span>Þe wyndowe and þe betere maad wiþ Qt (PySide6), wiþ þe elder ones in Tk kept in waitynge and as a cheſynge in þe ſettynges; an vndertakynge (project) of uv; þe warnynge of cookies on þe open leef ſhewed aȝeyn; a Flatpak aȝeyn.</span></li>
  <li><span class="when">3.41<br>.iiii. Dec.</span><span>Þe token (ID) of þe Flatpak, now <code>io.github.nivaca.py-words</code>, as Flathub axeþ.</span></li>
</ul>
