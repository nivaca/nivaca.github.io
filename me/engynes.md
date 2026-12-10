---
layout: page
ref: coding
title: Craftes
permalink: /me/engynes/
description: Craftes, ſcriptes and toles for to maken craftes, by Nicolás Vaughan.
---

I write craftes (programs) mooſt in [Python](https://www.python.org/): toles for þe heſte-lyne (command line), craftes in wyndowes on þe deſke wiþ PySide6 (Qt), eekynges (plugins) for KDE Plasma, and a fewe craftes for Android in Kotlin. Þe mooſte deel of hem ſprong of myn owene ſwynk wiþ Latyn writynges, TEI-XML, PDF writtes and glee (music). Þe welle-writ (code) is on [GitHub](https://github.com/{{ site.github_username }}); þe ſpeches and toles þat I werke wiþ han [a leef of hir owene]({{ "/me/engynes/toles/" | relative_url }}).

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Heed werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: a Latyn word-hoord (dictionary) wiþ word-ſhapynge (morphology)</a></h2>
    <p class="project-role">v3.41 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in an ende-ſtede þat filleþ al þe ſhewe-glas">TUI</abbr> · <abbr title="on þe heſte-lyne">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/me/engynes/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="Þe wyndowe of py-words in derk wiſe, ſhewynge þe heed-wordes of perspicio" loading="lazy"></a>
    <p><b>py-words</b> is a word-hoord (dictionary) of Latyn and (poſt-)modern Engliſſh and of Latyn and Spaigniſſh, boþe weyes, writen in Python. It took his bigynnynge of þe WORDS of William Whitaker, but boþe welle-writ (code) and tellynges (data) han ben ſhapen newe, and now it holdeþ þe word-hoord of Latyn and modern Engliſſh of Lewis and Short and þe Spaigniſſh word-hoordes of Echave-Sustaeta and of De Miguel. It vndooþ Latyn wordes declyned, and hoole lynes of Latyn, into hir ſhapes and hir heed-wordes (entries) in þe word-hoord, wiþ meenynges in modern Engliſſh or in Spaigniſſh, and it fyndeþ þe Latyn for modern Engliſſh or Spaigniſſh wordes. It renneþ in a wyndowe, on þe heſte-lyne (command line), in þe ende-ſtede (terminal) or in a webbe-redere (browser), and nedeþ Python 3.13 or later, wiþ PySide6 for þe wyndowe. It werkeþ eek in KRunner, þe ſtartere of KDE Plasma, and as a craft (app) for Android þat bereþ wiþ it al þe word-hoord and haþ no nede of þe world-nette (internet).</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Fonde it in youre webbe-redere</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirour</a>
      <a class="button" href="{{ "/me/engynes/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Heed werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: for to biwriten, hyden, leef-tellen, leyen and reden by OCR PDF writtes, al in oon craft</a></h2>
    <p class="project-role">v1.52.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="on þe heſte-lyne">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/me/engynes/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in þe wiſe Annotate" loading="lazy"></a>
    <p><b>py-pdftools</b> ſhifteþ PDF writtes (documents): it biwriteþ hem (annotation) and hydeþ in hem þat which ſholde nat ben ſeyn (redaction), it ſhifteþ þe names of hir leues (pages), hir heed-lynes and foot-lynes, hir water-merkes and þe rewe of hir leues, it leyeþ hem for ſtampynge (imposition), it redeþ wiþ tesseract þe writynge of leues þat ben but likneſſes (pictures), and it ſhifteþ hir writynge and hir likneſſes hemſelf. It bryngeþ togidre, in oon wyndowe and oon heſte-lyne (command line), ſeuen craftes (programs) þat I wroot bifore it (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder and pdf2iso), and eekeþ ſhetes to fillen (forms), tokenes (digital signatures), derne wordes (passwords), bok-merkes, and þe knyttynge togidre, ſunderynge and ſendynge out of writtes. Syn verſioun 1.43.0 it openeþ eek PDFs from þe webbe, and an eekynge (extension) of Firefox, “Open in py-pdftools”, ſendeþ it a lynk to a PDF or þe PDF þat is ſhewed in a flappe (tab). It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PyMuPDF, pikepdf, reportlab and PySide6; it comeþ as an AppImage or a Flatpak for Linux, as pakkes for Fedora and Debian, wiþ a ſettere vp (installer) for Linux, or from þe welle-writ (source) wiþ Python 3.14 or later.</p>
    <p><a class="button button-primary" href="{{ "/me/engynes/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Heed werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: an vnfoldere of ſhortynges (abbreviations) and a tale of þe clipborde (clipboard history) for Linux</a></h2>
    <p class="project-role">v4.8.1 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_en.webp" | relative_url }}" alt="Þe wyndowe of py-abbr in derk wiſe, ſhewynge þe ſhortynges founden for þis day" loading="lazy"></a>
    <p><b>py-abbr</b> vnfoldeþ ſhortynges (abbreviations) on Linux: write <code>isod</code>, ſmyte Enter, and þe date of þis day gooþ to þe clipborde, or, wiþ <code>|paste</code>, is put in þe wyndowe þere ȝe were werkynge. It renneþ in a ſmal wyndowe of his owene for to ſeken, opened wiþ a ſhorte keye þat werkeþ ouer al þe deſke in Plasma, GNOME or oþere deſkes, and in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, þe ſtartere of KDE Plasma 6, after a keye word (<code>ex isod</code>); boþe brouken þe ſame ſhortynges. Þiſe dwellen in oon TOML writ (file), ſhifted by honde or in a wyndowe of ſettynges, and mowen brouken dates in any ſhape and any ſpeche, þe clipborde, ſmale ſhetes þat axen for tellynges (forms), heſtes of þe ſhelle and ſiues (filters) þat mowen ben knyt togidre (grete or ſmale ſtaues, quote-merkes, writynge taken from PDFs to ben vnwrapped), wiþ forbiſnes (examples) for LaTeX, Latyn and Spaigniſſh and for to fecchen BibTeX from a DOI; ſhortynges mowen eek ben broȝt in from espanso. Shortynges ben founden by hir names, by wordes of hir vnfoldynges, and by ſtaues writen in rewe wiþ oþere bitwene hem (<code>mcrns</code> fyndeþ <code>macrons</code>), and þe wyndowe may ſhewen hem by flokkes. It fyndeþ eek emoji by hir names, in Engliſſh or in Spaigniſſh (<code>emoji star</code>). Þe wyndowe kepeþ eek his owene tale of þe clipborde, wiþ writynge and likneſſes (pictures): þe þinges þerinne mowen ben pynned, ſhifted, ſouȝt and put in many at ones, and a lytel biwritynge may ben ſet to ech, but derne wordes (passwords), þat which is eft-writen (copied) in craftes þat men ſetten aſyde, and grete eft-writtes ne ben neuere kept; in Plasma it may taken þe ſtede of Klipper, wiþ Meta+V. Til verſioun 3 it was cleped krunner-abbr. It is writen in Python and nedeþ Python 3.14 or later wiþ dbus-python and PyGObject, and PyQt6 or PySide6 for þe wyndowe; it comeþ as a pakke for Fedora (in Copr), an AppImage or a Flatpak, or from þe welle-writ (source).</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> See it on GitHub</a></p>
  </li>
</ul>

<h2 class="project-group">Word-hoordes</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">Wiktionary from þe ende-ſtede (terminal) or from þe deſke</p>
    <p class="project-role">v1.20 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr> · <abbr title="in an ende-ſtede þat filleþ al þe ſhewe-glas">TUI</abbr> · <abbr title="in a wyndowe">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Sekeþ wordes in þe Engliſſh <a href="https://en.wiktionary.org">Wiktionary</a> wiþouten a webbe-redere (browser), and ſheweþ al þe heed-word (entry): þe ſpryngynge of þe word (etymology), ſpekynge (pronunciation), tables of declinacioun, witneſſes (quotations) and ouerſettynges (translations), for þe ſpeches þat ȝe cheſen.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.2 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk in KRunner: write <code>wk</code> and a word.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.5 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>A ſmal craft (app) for Android for to reden Wiktionary on a fer-ſpekere (phone), wiþ þe ſpeches þat ȝe louen beſt firſt.</p>
    </div>
    <details>
      <summary>Rede more</summary>
    <p><b>py-wk</b> is a face (interface) in Python to þe <a href="https://en.wiktionary.org">Engliſſh Wiktionary</a>, for to ſeken wordes wiþouten openynge a webbe-redere (browser). It comeþ as a tole for þe heſte-lyne (command line), a face in an ende-ſtede (terminal) þat filleþ al þe ſhewe-glas (screen) and a wyndowe on þe deſke, and alle þre han þe ſame welle-writ (code). It ſheweþ al þe heed-word (entry), nat oonly þe meenynges: þe ſpryngynge of þe word (etymology), ſpekynge (pronunciation), forbiſnes and witneſſes (examples and quotations), merkes of brukynge (usage notes), tables of declinacioun, wordes of oon meenynge (synonyms), wordes ſprongen of it and ſibbe to it, ofsprynges (descendants) and ouerſettynges (translations), for alle þe ſpeches of þe leef or oonly þo þat ȝe cheſen (Latyn allone, as þus, or Latyn and Spaigniſſh). It may eek ſeken in þe titles of leues and ȝeuen JSON wel ſet in rewe, for to ben brouked in oþere craftes. A word writen wiþouten his accentes bryngeþ eek þe heed-wordes of þe ſame word wiþ hem (<code>apostrofo</code> ſheweþ þe Spaigniſſh <i>apóstrofo</i> and þe Italien <i>apostrofò</i>). It ne nedeþ but Python 3.15 or later and þe bok-hoord (library) þat comeþ wiþ it (and Tkinter for þe wyndowe), and þere is eek an AppImage for Linux þat haþ wiþinne itſelf al þat it nedeþ.</p>
    <p><b>krunner-py-wk</b> bryngeþ <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> to <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a> in KDE Plasma 6: write <code>wk</code> and a word, and his heed-wordes (entries) in Wiktionary ſhewen hem, oon for ech word-kynde (part of speech) in ech ſpeche, wiþ þe lyne of þe heed-word and þe firſte meenynges. Þe ſpeches mowen ben choſen in þe axynge itſelf (<code>wk rosa @la</code> for Latyn allone), ſawes of ſondry wordes werken eek, and a word þat haþ no leef ſheweþ titles lyk vnto it. Enter openeþ þe heed-word in þe wyndowe of py-wk, and oþere dedes maken an eft-writ (copy) of al þe heed-word or openen it on Wiktionary. Þe ſekynges abyden til ȝe ſtynte of writynge and rennen on a þreed by hemſelf, ſo þat KRunner ne hangeþ neuere, and þe laſte fyndynges ben kept in hoord. A ſmal wyndowe of ſettynges ſetteþ þe fore-ſettynge (prefix), þe ſpeches and þe tale of fyndynges and of meenynges þat ben ſhewed. It is writen in Python and nedeþ Python 3.14 or later, py-wk and þe bindynges of D-Bus for Python, and comeþ as a pakke for Fedora (in Copr, wiþ þat of py-wk) or from þe welle-writ (source).</p>
    <p><b>wk: Wiktionary Reader</b> is a ſmal craft (app) for Android for to reden þe <a href="https://en.wiktionary.org">Engliſſh Wiktionary</a>, þe ſibbe of <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> on Android. Ȝe writen a word in any ſpeche, wiþ wordes þat Wiktionary bedeþ as ȝe writen, and it ſheweþ al þe heed-word (entry), wiþ þe ſtyles of þe webbe-ſtede maad mete for a fer-ſpekere (phone): brode tables glyden ſidewardes in hir owene box, þe titles of þe deles openen and ſhetten at a tappe, and a rewe at þe top telleþ þe ſpeches of þe leef, þo þat ȝe louen beſt firſt and þe oþere hid, ſo þat oon tappe ſheweþ hem. Lynkes to oþere heed-wordes openen in þe craft, in þe riȝte ſpeche, and oþere lynkes openen in þe webbe-redere (browser). A word may ben ſouȝt from any craft, by cheſynge it and þanne <i>Look up in Wiktionary</i>, or by ſendynge a writynge to wk. Leues ben kept a wyke, ſo þat a word ſeyn bifore openeþ anon, and þe craft foloweþ þe liȝte or derke wiſe of þe ground (system). Þe face (interface) ſpekeþ Engliſſh and Spaigniſſh. It is writen in Kotlin wiþ nat but þat which Android ȝeueþ, and noon oþere bok-hoordes (libraries) (þe APK of þe forþ-ſendynge is aboute 80 KB), and nedeþ Android 10 or later.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Þe deſke of Linux</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Writtes (files) ſhewed at a look, in þe wiſe of Quick Look, for KDE Plasma</p>
    <p class="project-role">v1.2.1 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Smyte Space on a writ (file) in Dolphin and a ſiȝte of it ſheweþ hym: likneſſes, PDFs, bokes in EPUB, Markdown, welle-writ, ſwough, quik-ſiȝte (video), rekenynge-tables and writtes of office. A bouȝ (fork), ſhapen newe, of þe craft of Mustapha Alioglou.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>QuickView</b> is a bouȝ (fork), ſhapen newe, of <a href="https://github.com/MustaphaAlioglou/QuickView">þe QuickView of Mustapha Alioglou</a>, a craft þat ſheweþ writtes (files) at a look, in þe wiſe of Quick Look in macOS, for KDE Plasma 6: cheſe a writ in Dolphin, ſmyte Space, and a ſmal wyndowe þat floteþ ſheweþ it; þe keyes of þe arwes walken þurgh þe ſhryne (folder) or turnen þe leues of many writtes choſen togidre. It ſheweþ likneſſes (images), PDFs (wiþ ſekynge and a rewe of þe heedes biſyde), bokes in EPUB ſet as leues, Markdown as it ſholde ben ſeyn, welle-writ (source code) wiþ his ſhape peynted in hewes, HTML, ſwough (audio) and quik-ſiȝte (video), þat which lyþ in hoordes (archives), rekenynge-tables as trewe tables, rewe by rewe, and writtes of office ſet as leues þurgh LibreOffice. PDFs, and writtes of Word or of ODF, ſhewen hir biwritynges (comments). A daemon þat dwelleþ alwey in þe rekenere (computer) makeþ þe wyndowe to ſhewen hym wiþinne aboute 20 ms, and euery deel þat redeþ þe writtes renneþ in a falde of bubblewrap, wiþouten wey to þe world-nette or to þe writtes of þe rekenere. Þe bouȝ þoleþ eek þe LibreOffice of Flathub, beteþ a wem þat myȝte leuen þe wyndowe hangynge, deleþ þe daemon in ſmallere deles and makeþ þe ſettere vp (installer) ſtrenger. It is writen in Python wiþ PySide6 and nedeþ Python 3.15 or later and bubblewrap.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Mous-arwes (cursors) of Windows þat ſtiren, for KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Turneþ mous-arwes (cursors) of Windows þat ſtiren, as þe wyrm (dinosaur) þat walkeþ in þe olde þemes of Windows, into mous-arwes þat ſtiren for KDE Plasma, and putteþ hem in eft-writtes (copies) of þe þemes of arwes þat ȝe han.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-ani2xcursor</b> turneþ mous-arwes (cursors) of Windows þat ſtiren (<code>.ani</code>) into mous-arwes þat ſtiren for Linux, in þe ſhapes þat KDE Plasma redeþ. It bigan wiþ oon mous-arwe, þe wyrm (dinosaur) þat walkeþ in þe olde þemes of Windows, but it werkeþ wiþ any <code>.ani</code>. For ech mous-arwe and ech þeme of arwes þat it fyndeþ (Breeze, Capitaine Cursors, macOS Monterey or any oþer), it makeþ an eft-writ (copy) of þe þeme, named after þe mous-arwe (“Breeze Dark-dinosaur”), in þe which þe arwe of biſyneſſe and þe arwe of a craft þat is bigynnynge bicomen þat which ſtireþ; a mous-arwe may eek bryngen an arwe of forþgoynge (progress) of his owene. Þe firſte þemes ne ben nat ſhifted. Þe mous-arwe is writen as a writ of Xcursor, in þe þre mikelneſſes (sizes) þat Breeze brouketh, and as þe mous-arwes in SVG of Plasma 6, þat mowen growen and ſhrynken, whan þe þeme haþ hem; þe likneſſes oon after oþer, hir tymes and þe hotspot comen from þe <code>.ani</code>, olde or newe, and pixel art dwelleþ ſharpe at any mikelneſſe. It may ſetten vp þe newe þemes for Plasma and taken hem awey aȝeyn, and it ne ſhifteþ no ſhryne (folder) but þo þat it made itſelf. Þer comeþ no <code>.ani</code> wiþ it, for þe mooſte deel of þe olde arwes belongen to Microsoft. It is writen in Python wiþ nat but þe bok-hoord (library) þat comeþ wiþ Python, nedeþ Python 3.14 or later, and comeþ as an RPM for Fedora or from þe welle-writ (source).</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">Erendes (mail) þat ȝe wolde nat haue, to þe caſtynge awey, by lawes of youre owene</p>
    <p class="project-role">v0.2.4 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Bereþ erendes (mail) þat ȝe wolde nat haue to þe caſtynge awey, in an erende-box of Microsoft 365 (Outlook) or in any box of IMAP, after lawes (rules) þat ȝe writen. It lokeþ eek in þe ſhryne of offal (junk folder), and euery dede may ben vndo.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-antispam</b> bereþ erendes (mail) þat ȝe wolde nat haue to þe caſtynge awey, after lawes (rules) of youre owene. It werkeþ on an erende-box of Microsoft 365 (Outlook), þurgh Microsoft Graph, or on any box of IMAP (Gmail, Fastmail, Proton Mail Bridge, þe owene ȝiuere (server) of an vniuerſitee), and it lokeþ in þe ſhryne of offal (junk folder) as wel as in þe Inbox, ſo þat it caccheþ eek þat which þe ſiue (filter) of ſpam of þe ȝiuere haþ put aſyde: in Microsoft 365, erendes from ſendres þat ben ſhet out ne goon but to Junk Email, and þe lawes of þe Inbox ne rennen nat þere. Many boxes mowen ben handled at ones, ech wiþ his owene name (account), wiþ þe ſame lawes. Þe lawes dwellen in oon bare writ (text file) and loken at þe erende-ſtede (address) of þe ſendere, his lond (domain) or his name, þe ouerwrit (subject; by a regular expression), þe takeres or any heed, allone or knyt togidre; oþere lawes kepen erendes hool (<code>allow:</code>) or taken hem out of þe ſhryne of offal (<code>keep:</code>). Ech erende is merked as red er þat it go to þe caſtynge awey, euery dede is writen in þe dede-bok (log) wiþ his lawe, and <code>antispam restore</code> vndooþ it. It may eek taken youre name out from þe ſendres ſhet out þat þolen it wiþ oon clik (unsubscribe), ſhewen þe ſendres þat ȝe neuere reden and how ofte ech lawe werkeþ, and ſenden a ſhort tale ech wyke to þe deſke; a tyme-keper (timer) of systemd renneþ it euery day. It is writen in Python wiþ nat but þe bok-hoord (library) þat comeþ wiþ Python, nedeþ Linux and Python 3.14 or later, and comeþ as an RPM for Fedora or from þe welle-writ (source).</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">To lokken þe keyborde a while, for to clenſen it</p>
    <p class="project-role">v0.2.2 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Lokkeþ euery keyborde a while, wiþ a grete rekenynge of þe ſecoundes þat ben left, ſo þat it may ben clenſed; þe mous and þe touchpad werken forþ, on Wayland and on X11.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-lockkeyboard</b> is a ſmal wyndowe þat lokkeþ þe keyborde a while, ſo þat it may ben clenſed. Whil þe tyme renneþ (30 ſecoundes, but if men cheſe oþer), þer comeþ no keye to þe deſke ne to noon craft (program), and þe wyndowe ſheweþ a grete rekenynge of þe ſecoundes þat ben left, wiþ two knoppes (buttons): +30 s eekeþ anoþer ſtounde, and Unlock now ȝeueþ aȝeyn þe keyborde anon, as dooþ eek þe ſhettynge of þe wyndowe. It takeþ þe keybordes wiþ þe <code>EVIOCGRAB</code> of þe kernel, ſo þat it werkeþ in þe ſame wiſe on Wayland and on X11, and it ne takeþ but trewe keybordes: mys, touchpads, trackpoints, bordes for to drawen vpon and ſhewe-glaſſes (screens) þat felen a fyngre ne ben neuere lokked, and <code>--list</code> ſheweþ what ſholde ben. Oonly a ſmal helpere, wiþ nat but þe bok-hoord (library) þat comeþ wiþ Python, renneþ wiþ þe riȝtes of root; ſet vp wiþ a lawe of polkit, it lokkeþ wiþouten axynge a derne word (password), and it ȝeueþ þe keyborde aȝeyn as ſoone as þe wyndowe ſhetteþ or dyeþ, or at his owene tyme, ſo þat þe keyborde ne may nat dwellen lokked by miſſe. Þe face (interface) ſpekeþ Engliſſh and Spaigniſſh. It is writen in Python wiþ Tkinter, nedeþ Linux and Python 3.14 or later, and comeþ as a pakke for Fedora (in Copr), a wheel, or from þe welle-writ (source).</p>
    </details>
  </li>

  <li class="project" id="krunner-org-roam">
    <h3><a href="https://github.com/{{ site.github_username }}/krunner-org-roam">krunner-org-roam</a></h3>
    <p class="project-tagline">Youre notes of org-roam, ſouȝt from KRunner</p>
    <p class="project-role">v1.1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-org-roam">GitHub</a></p>
    <p>Sekeþ from KRunner, in KDE Plasma 6, þe heedes (headlines) of youre notes of org-roam, and openeþ hem in Emacs at þat heed; it may eek bigynnen a newe note.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>krunner-org-roam</b> putteþ þe heedes (headlines) of youre notes of <a href="https://www.orgroam.com/">org-roam</a> in KRunner, in KDE Plasma 6: write <code>org</code> and ſom wordes, and þe heedes þat han hem ſhewen hem, wiþ þe titles of hir notes and hir tagges; <code>org rosa #latin</code> kepeþ oonly þat which is tagged latin. Þe ſekynge takeþ noon hede of grete ſtaues (capitals), accentes and apoſtrophes, fyndeþ a word eek in þe heedes aboue or in þe title of þe note, ſekeþ eek þe oþere names (aliases), and putteþ firſt þo þat meten fully and þe notes þat ȝe openen mooſt ofte. Þe keye Enter openeþ þe note in Emacs at þat heed, vnfolden, in þe Emacs þat renneþ al redy or in a newe; oþere dedes maken an eft-writ (copy) of a lynk of Org to þe heed, and þe laſte fyndynge, or <code>org !new</code> wiþouten ſekynge, openeþ þe fyndere of knottes of org-roam (node finder) in a newe wyndowe of Emacs, for to maken a newe note, wiþ þe title writen al redy. It takeþ þe rewe of þe notes from þe database of org-roam (or euery writ <code>.org</code> of þe ſhryne) and þe heedes from þe writtes hemſelf, and ne redeþ a writ aȝeyn but whan it is ſhifted; a ſmal wyndowe of ſettynges, in Tk, haþ a ſekynge for to fonden and þe tale (history). It is writen in Python, ſpekeþ wiþ KRunner by D-Bus, nedeþ Python 3.14 or later, and comeþ as a pakke for Fedora (in Copr) or from þe welle-writ (source).</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Glee</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">To pleyen glee (music) more ſlowe or more ſwifte wiþouten ſhiftynge þe heiȝte of þe ſwough (pitch)</p>
    <p class="project-role">v2.3.1 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Pleyeþ glee (music) more ſlowe or more ſwifte wiþouten ſhiftynge þe heiȝte of þe ſwough (pitch), for to pleyen a ſong ofte ouer and lernen it by ere. It haþ rynges (loops), fyndeþ þe note of a ſtrecche, telleþ beetes er þe glee bigynne, openeþ þe ſwough of quik-ſiȝtes (videos) of YouTube (eek from Firefox, wiþ an eekynge of his owene), and haþ a ſhape for Android þat openeþ þe ſame writtes.</p>
    <p><a class="button button-primary" href="{{ "/me/engynes/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">A riȝt temprour of ſtrenges (tuner), wiþ a nedle and a ſtrobe</p>
    <p class="project-role">v0.7.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in an ende-ſtede þat filleþ al þe ſhewe-glas">TUI</abbr> · <abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>A temprour of ſtrenges (tuner) for giterne, baſſe, grete fiþele and fiþele, or for any note, wiþ a nedle and a ſtrobe. It fyndeþ þe ground ſwough from alle þe ſwoughes aboue it (overtones), ſo þat a lowe ſtreng is wel tempred, al be it herd þurgh a ſmal ſwough-taker (microphone).</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-tuner</b> is a temprour of ſtrenges (tuner) for giterne, baſſe, grete fiþele and fiþele, wiþ a chromatik wiſe (mode) for any oþer glee-tole (instrument). It ſheweþ a nedle wiþ þe ſtede þere þe ſtreng is wel tempred in grene, a ſtrobe of þre bandes, or boþe, and it renneþ in a wyndowe, in an ende-ſtede (terminal) þat filleþ al þe ſhewe-glas (screen) or as oon lyne allone on þe heſte-lyne (command line). It fyndeþ þe ground ſwough from alle þe ſwoughes aboue it of þe ſtreng, wiþ hir inharmonicitee, ſo þat it redeþ wel a lowe ſtreng, al be it þat a ſmal ſwough-taker (microphone) vnneþe here his ground ſwough; on a ſtreng þat ſowneþ ſtedefaſtly þe redynge dwelleþ wiþinne aboute a tenþe of a cent, and þat wiþ ſom dyn (noise). It knoweþ þe wonte temprynges and oþere (Drop D, DADGAD and þe open temprynges, þe baſſe of fyue and of ſixe ſtrenges, þe ſolo temprynge of þe grete fiþele, two scordature of þe fiþele), takeþ temprynges þat men maken hemſelf, and meteþ þe ſwough aȝeyns þe neiȝeſte ſtreng or aȝeyns oon þat is lokked. Þe A þat alle oþere ben tempred by gooþ from 380 to 480 Hz by tenþes of an hertz, and þe notes mowen ben named in Engliſſh, in Latyn (Do Re Mi) or in Duche (wiþ H and B). It may eek meten a takynge (recording) in WAV, note by note, and ryngen as a forke of temprynge, a note þat laſteþ til it be ſtynted. It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PySide6, NumPy and sounddevice; it comeþ as an AppImage, as a pakke for Fedora (eek in Copr), as a wheel, or from þe welle-writ (source) wiþ Python 3.14 or later.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">A beet-ſmytere (metronome) wiþ heuy beetes, ſmale delynges and a ſwiftneſſe ſmyten by honde</p>
    <p class="project-role">v0.1.3 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in an ende-ſtede þat filleþ al þe ſhewe-glas">TUI</abbr> · <abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>A beet-ſmytere (metronome) wiþ heuy beetes (accents), ſmale delynges (subdivisions), ſeuen ſwoughes and a ſwiftneſſe (tempo) ſmyten by honde. Ech clik falleþ on his riȝte ſample, and a ſtirynge ſiȝte (animation) ſheweþ þe beet.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome for Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>Þe ſame beet-ſmytere on þe fer-ſpekere (phone); it pleyeþ forþ whan þe ſhewe-glas is derk.</p>
    </div>
    <details>
      <summary>Rede more</summary>
    <p><b>py-metronome</b> is a beet-ſmytere (metronome) þat renneþ in a wyndowe, in an ende-ſtede (terminal) þat filleþ al þe ſhewe-glas (screen) or as oon lyne allone on þe heſte-lyne (command line). Þe ſwiftneſſe (tempo) gooþ from 20 to 300 BPM, ſet wiþ a ſlidere or wiþ þe keyes or ſmyten wiþ þe beet, and his name in þe ſpeche of Ytaille (Largo, Andante, Allegro…) is ſhewed biſyde it; a tyme-deel (bar) haþ from 1 to 16 beetes, þe firſte heuy or nat, and þe beet may ben deled in two, in þre or in foure, wiþ a ſofter clik of hir owene. It haþ ſeuen ſwoughes (wood, woodblock, cowbell, claves, hi-hat, beep and click) and a ſtrengþynge of þe ſwough for to pleyen ouer a loud glee-tole (instrument). Ech clik falleþ on his riȝte ſample, ſo þat þer ne heepeþ noon miſſe of roundynge at any ſwiftneſſe, and þe beet is ſhewed whan it is herd, for þe craft rekeneþ þe tariynge of þe ſwough-card; euery ſhifte is herd from þe nexte clik, wiþouten ſtynt. A ſtirynge ſiȝte (animation) comeþ wiþ ech beet: a weiȝte þat ſwyngeþ, a bal þat lepeþ, a ſtrook þat ſwepeþ, a ryng þat filleþ þurgh þe tyme-deel, a leyt, or þe ſhape þat a ledere of ſyngeres draweþ wiþ his honde. A ful lowe dyn bitwene þe cliks kepeþ ere-ſpekeres of Bluetooth (headphones) from fallynge ſtille, and þe cliks mowen eek ben writen to a writ of WAV. It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PySide6, NumPy and sounddevice; it comeþ as an AppImage, a pakke for Fedora (eek in Copr), a pakke for Debian, a wheel, or from þe welle-writ (source) wiþ Python 3.14 or later.</p>
    <p><b>py-metronome for Android</b> is þe ſhape for Android of <a href="#py-metronome">py-metronome</a>, wiþ þe ſame cliks writen aȝeyn in Kotlin and þe ſame ſettynges. Ech clik is ſet at his riȝte ſample in þe ſwough þat gooþ to þe ſpekere, nat tymed by a clokke þat þe fer-ſpekere (phone) may waken late, ſo þat þe ſwiftneſſe ne ſwerueþ nat at any ſpede from 20 to 300 BPM; and þe beet is ſhewed whan it leueþ þe ſpekere, eek þurgh ere-ſpekeres of Bluetooth (headphones), þat tarien þe ſwough by a deel of a ſecounde. Þe ſwiftneſſe (tempo) is ſet wiþ − and +, wiþ a ſlidere, by writynge it or by ſmytynge wiþ þe beet (þe myddel of þe laſte ſmytynges, ſo þat oon vneuene ſmytynge ne ſtireþ it nat). It haþ from 1 to 16 beetes in a tyme-deel (bar), þe firſte heuy or nat, þe beet deled in two, in þre or in foure, þe ſeuen ſwoughes of þe craft of þe deſke, a ſtrengþynge of þe ſwough, and oon ſtirynge ſiȝte (animation): þe weiȝte of a beet-ſmytere maad wiþ wheles, a bal þat lepeþ, a ſtrook þat ſwepeþ, a ryng þat filleþ þurgh þe tyme-deel, a leyt, or þe ſhape of a ledere of ſyngeres. It pleyeþ forþ wiþ þe ſhewe-glas (screen) derk or þe craft left, wiþ a warnynge (notification) þat ſheweþ þe ſwiftneſſe and haþ a knop Stop, and it ſtynteþ whan þe ere-ſpekeres ben vnknyt; wiþ a keyborde, þe keyes ben þo of þe deſke. It ne axeþ leue but for to ſhewen þat warnynge, and brouketh nat þe world-nette (internet). It nedeþ Android 10 or later; þe ytokned APK is among þe forþ-ſendynges (releases), and þe craft may eek ben ſet vp, and kept newe, wiþ Obtainium or from my <a href="https://nivaca.codeberg.page/fdroid/">hoord (repository) of F-Droid</a>.</p>
    </details>
  </li>

  <li class="project" id="py-record">
    <h3><a href="https://github.com/{{ site.github_username }}/py-record">py-record</a></h3>
    <p class="project-tagline">To taken glee (music) on Android as it comeþ, wiþouten any ſwough-ſhiftynge</p>
    <p class="project-role">v1.0 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-record">GitHub</a></p>
    <p>A craft (app) for Android þat takeþ glee (music) from þe ſwough-taker (microphone) of þe fer-ſpekere (phone), or from oon knyt þerto, in WAV or in FLAC þat leſeþ noþing, wiþouten ſtrengþynge of þe ſwough by itſelf, wiþouten ſwough-ſhiftynges (effects) and wiþouten þryngynge togidre (compression).</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-record</b> takeþ glee (music) on Android riȝt as it comeþ to þe ſwough-taker (microphone). Þe mooſte deel of þe craftes þat taken ſwough taken þat which þe fer-ſpekere (phone) ȝeueþ to a calle: a ſtrengþynge þat lifteþ þe ſwough and leteþ it falle, þe ſtillynge of dyn, ſomtyme a ſtyntere (limiter). py-record axeþ of Android þe ſwough þat comeþ in, al vntouched, ſtynteþ any ſwough-ſhiftynge (effect) þat werkeþ ȝit, and writeþ þe ſamples as þei ben; and vnder þe meteres it telleþ what Android dooþ in ſooþ: þe wey in þat is brouked, his owene ſhape, any ſwough-ſhiftynge, and a warnynge if Android ſhifte þe rate of þe ſamples. It writeþ WAV (of 16 or 24 bittes, or of 32 bittes wiþ a poynt þat fleteþ; RF64 paſt 4 GB) or FLAC þat leſeþ noþing, wiþ an encodour of his owene, and it ne bedeþ but þo rates and ſtremes (channels) þat þe wey in þat is choſen takeþ: þe ſwough-taker of þe fer-ſpekere, a ſwough-taker or a face of ſwough (audio interface) by USB, þat of an heed-ſet. Fyue ſettynges maad redy goon from glee of hiȝ goodneſſe to ſteuene (voice) of lowe. Þe meteres of þe ſwough, in dBFS, merken þe toppe and ſhewen CLIP in reed whan a ſample comeþ to þe ful. Oon tappe bigynneþ to taken, and for to ſtynte men moot holde þe knop (button), ſo þat a tappe out of his ſtede ne cutte nat a takynge (take); it takeþ forþ wiþ þe ſhewe-glas (screen) derk, and a takynge broken by a miſhappe is beten þe nexte tyme þat þe craft is opened. A rewe of þe takynges pleyeþ hem, nempneþ hem newe, ſendeþ hem forþ and dooþ hem awey. It ſpekeþ Engliſſh and Spaigniſſh, is writen in Kotlin wiþ noon oþer bok-hoord (library), brouketh nat þe world-nette (internet), and nedeþ Android 10 or later; þe ytokned APK is among þe forþ-ſendynges (releases), and þe craft may eek ben ſet vp, and kept newe, wiþ Obtainium or from my <a href="https://nivaca.codeberg.page/fdroid/">hoord (repository) of F-Droid</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">TEI, XML and LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">TEI-XML yfonded (validated) by Schematron, from þe ende-ſtede (terminal)</p>
    <p class="project-role">v2.9 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Fondeþ writtes of TEI-XML aȝeyns þe lawes (rules) of Schematron of an ODD and telleþ euery brekynge, nat oonly þe firſte hundred. His rekenynge (report) in JSON fedeþ þe two eekynges for beteres (editors) þat folwen.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-schematron</b> is a ſcript of Python þat fondeþ (validates) writtes of TEI-XML aȝeyns þe lawes (rules) of Schematron þat dwellen in an ODD (or in a <code>.sch</code> drawen out al redy, or gadered from a frame (schema) of RelaxNG maad from an ODD: þe lawes þat Jing takeþ noon hede of), and renneþ hem wiþ Saxon. Nat as oXygen dooþ, þat ſtynteþ after an hundred miſſes (errors), it telleþ euery brekynge (violation), wiþ þe tale for ech lawe and, ȝif men axen it, þe tale of þe lyne and þe <code>xml:id</code> of ech brekere, and ſeiþ riȝt how many it lefte out whan þe rewe is cut ſhort. Vpon brekynges it ȝeueþ an endynge-token (exit code) oþer þan 0, ſo þat it may rennen in a Makefile or in a hook of pre-commit. It nedeþ Python 3.15 or later, <code>saxonche</code> and <code>lxml</code>.</p>
    <p>It fyndeþ eek þe frame by itſelf from þe <code>&lt;?xml-model?&gt;</code> lynes of þe writ, and a ſcript of þe ſhelle þat gooþ wiþ it, <code>py-schematron-all.sh</code>, eekeþ þe fondynge of þe ſhape aȝeyns RelaxNG wiþ jing and ȝeueþ oon doom for boþe. His rekenynge (report) in JSON fedeþ þe two eekynges for beteres (editors) told of here after, ech in an hoord (repository) of his owene: þe eekynge <a href="#schematron-validator">Schematron Validator</a> for VS Code and [py-schematron.el](#py-schematron-el) for Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">TEI-XML yfonded (validated) as ȝe writen, in VS Code</p>
    <p class="project-role">v0.13.1 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron in VS Code: ech brekynge (violation) is vnderlyned as ȝe writen and ſet in þe rewe Problems, wiþ þe miſſes of RelaxNG eek, ȝif jing be ſet vp.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>Schematron Validator</b> is an eekynge (extension) of VS Code þat bryngeþ <a href="#py-schematron">py-schematron</a> into þe betere (editor). It fondeþ (validates) writtes (files) of XML and TEI aȝeyns lawes of Schematron (from a <code>.sch</code>, an ODD, or a frame (schema) of RelaxNG wiþ lawes wiþinne it) as ȝe writen, whan þe writ is opened and whan it is writen doun, and eek þe ſhiftes þat ben nat ȝit writen doun. Ech brekynge is vnderlyned on þe element þat brekeþ and ſet in þe rewe Problems, wiþ his weiȝte taken from þe <code>role</code> of þe lawe. Ȝif þe frame be of RelaxNG and <a href="https://relaxng.org/jclark/jing.html">jing</a> be ſet vp, miſſes of ſhape ben eeked eek, and XML yuel ſhapen is merked þere þe broken tagge was opened. Þe frame is founden from þe <code>&lt;?xml-model?&gt;</code> lyne of þe writ or ſet in þe ſettynges; a token in þe rewe at þe foot ſheweþ wheþer þe writ be clene, and heſtes leten yow cheſen þe Python þat ſhal rennen it or drawen doun aȝeyn a frame þat was ſhifted at his welle. Þe ſcript comeþ wiþ it; þe eekynge nedeþ Python 3.15 or later wiþ <code>saxonche</code> and <code>lxml</code>, and an heſte ſetteþ hem vp.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Sette it vp from þe Marketplace</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">TEI-XML yfonded (validated) as ȝe writen, in Emacs, wiþ Flycheck or Flymake</p>
    <p class="project-role">v1.1.2 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron in Emacs, wiþ Flycheck or Flymake: wronges vnderlyned as ȝe writen, and fulfillynge (completion) from þe frame (schema) of RelaxNG in nxml-mode.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-schematron.el</b> is a pakke of Emacs þat bryngeþ <a href="#py-schematron">py-schematron</a> into þe betere (editor), wiþ Flycheck whan it is ſet vp, or wiþ Flymake, þat comeþ wiþ Emacs. It fondeþ (validates) euery buffer þat haþ an <code>&lt;?xml-model?&gt;</code> lyne as ȝe writen, at þe openynge and at þe writynge doun; ſhiftes þat ben nat ȝit writen doun ben fonded from a derne eft-writ (copy) for a while, ſo þat þe writ itſelf is neuere writen. Ech wrong is vnderlyned, wiþ his erende whan þe writynge-merk (cursor) is vpon it and þe fondynge þat fond it (Schematron, RelaxNG, or XML whan þe writ is nat wel ſhapen), and þe mode line ſheweþ þe tales; an heſte of rekenynge ȝeueþ þe ful rekenynge (report) in bare writynge of þe writ, ech lyne lynked to þe writ. Whan þe frame is of RelaxNG, it fondeþ eek þe ſhape wiþ <a href="https://relaxng.org/jclark/jing.html">jing</a> and ȝeueþ þe frame, turned wiþ trang, to nxml-mode, ſo þat fulfillynge bedeþ þe elementz and attributes þat þe frame þoleþ þere þe writynge-merk is. Syn þe lawes of a frame mowen reden writtes and fecchen webbe-ſtedes (URLs), it ne fondeþ but þe writtes þat ben rekened in þe <code>trusted-content</code> of Emacs. It nedeþ Emacs 31 or later and Python 3.15 or later wiþ <code>saxonche</code> and <code>lxml</code>, whiche <code>M-x py-schematron-setup</code> ſetteþ vp; jing and trang ben at youre wille.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">Frames (schemas) of RELAX NG from ODDs of TEI, from þe heſte-lyne (command line)</p>
    <p class="project-role">v1.4 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Makeþ þe frame (schema) of RELAX NG of an ODD of TEI from þe heſte-lyne (command line), wiþ þe ſame two turnynges (transformations) of TEI þat oXygen renneþ, and ſeiþ wheþer þe frame were ſhifted in ſooþ.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>ODD2RNG</b> turneþ an ODD of TEI into his frame (schema) of RELAX NG wiþouten openynge oXygen. It renneþ þe ſame two turnynges (transformations) of þe TEI Stylesheets, wiþ þe ſame ſettynges, as þe wey (scenario) <i>TEI ODD to RELAX NG XML</i> of oXygen, ſo þat þe frame þat it writeþ is þe ſame as þat of oXygen, but þe date of his makynge in þe biwritynge of his heed (as it was fonded vpon þe ODD of þe werk SMTrad). But if men bidde it oþerwiſe, it writeþ <code>out/NAME.rng</code> biſyde þe ODD, as oXygen writeþ it, and ne putteþ þe newe frame in þe ſtede of þe olde but whan it is hool, ſo þat a betere (editor) or a fondere neuere redeþ it half writen; his laſte lyne ſeiþ wheþer þe frame be newe, ſhifted, or vnſhifted but þe date, þat is to ſeyn, wheþer þere be any þing worþ a commit. Þe TEI Stylesheets and þe welle of TEI (<code>p5subset.xml</code>) mowen comen from a clone of þe hoord (repository) of TEI or from wiþinne oXygen; hir ſtedes ben kept in a writ of ſettynges, and a ſettere vp (installer) putteþ þe heſte on þe PATH. It nedeþ Python 3.15 or later wiþ <code>saxonche</code>.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">Þe biſnes (code templates) of Oxygen XML Editor in Emacs, and aȝeyn</p>
    <p class="project-role">v0.1.2 · <span class="project-tags"><abbr title="on þe heſte-lyne">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Turneþ þe biſnes (code templates) of Oxygen XML Editor into biſnes of Tempel for Emacs, and aȝeyn. A pakke of Emacs makeþ hem beren hem as þei diden in Oxygen.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-oxytempel</b> takeþ þe biſnes (code templates) ſent out from Oxygen XML Editor and writeþ hem as biſnes for <a href="https://github.com/minad/tempel">Tempel</a>, þe pakke of biſnes of Emacs; it gooþ eek þe oþer wey, from writtes of Tempel to a writ þat Oxygen may bryngen in, ſo þat biſnes writen by honde in Emacs mowen goon aȝeyn to Oxygen. Þe 309 biſnes þat comen wiþ Oxygen ben left out, ſo þat oonly þo þat men maken hemſelf ben turned. A pakke of Emacs þat comeþ wiþ it makeþ þe turned biſnes beren hem as þei diden in Oxygen: þei wrappen þat which is choſen, <code>${id}</code> ȝeueþ a newe id, <code>${ask(...)}</code> axeþ in þe minibuffer, <code>${xpath_eval(...)}</code> is rekened on þe writ wiþ Saxon, þe writynge-merk (cursor) endeþ þere <code>${caret}</code> was, and biſnes wiþ a ſhorte keye geten a keye. It nedeþ Python 3.14 or later and Emacs 29.1 or later wiþ Tempel, and <code>saxonche</code> oonly for þe biſnes of XPath; it comeþ as a pakke for Fedora or from þe welle-writ (source).</p>
    <p>Þe pakke of Emacs, <code>oxytempel.el</code>, werkeþ wiþ nxml-mode: his lytel wiſe (minor mode), <code>oxytempel-mode</code>, is ſet a-werk whan men openen þe firſte writ of XML, nat at þe bigynnynge, and eekeþ þe turned biſnes to þe <code>tempel-path</code> of Tempel, ſo þat þei ben put in wiþ <code>tempel-complete</code>, <code>tempel-expand</code> or <code>tempel-insert</code>, as any oþer biſne of Tempel; for to wrappe a writynge, men cheſen it firſt. Þe ſhorte keyes of Oxygen ben bounden vnder <code>C-c C-y</code> (þe fore-ſettynge, þe prefix, may ben ſhifted). Þe biſnes of XPath ben rekened by callynge <code>oxytempel.py</code>, þat þe pakke fyndeþ biſyde it. Wiþ <a href="https://github.com/radian-software/straight.el">straight.el</a>, þis ſhape ſetteþ it vp from þe hoord (repository), and Tempel wiþ it, and þer nedeþ noon oþer þing:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">Drawynges in SVG as clene welle-writ of TikZ for LaTeX, and aȝeyn</p>
    <p class="project-role">v0.5.2 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="on þe heſte-lyne">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Turneþ drawynges in SVG into welle-writ (code) of TikZ þat ſemeþ as ȝif it were writen by honde: four-cornered ſhapes, rynges, bowes and nodes in ſtede of crooked lynes of Bézier (curves), wiþ named ſtyles. It turneþ eek TikZ into SVG, and haþ a wyndowe þat ſheweþ boþe drawynges ſyde by ſyde.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-svg2tikz</b> turneþ drawynges in SVG into welle-writ (code) of TikZ for LaTeX, and ſekeþ to writen þe welle-writ þat a man wolde writen by honde, nat an heep of crooked lynes of Bézier (curves): a four-cornered ſhape bicomeþ a <code>rectangle</code>, a ryng a <code>circle</code>, a bowe an <code>arc</code>, writynge a <code>\node</code>, al be it þat þe SVG drawe hem as bare paþes (as Inkscape draweþ rynges), and ſettynges þat comen aȝeyn bicomen named ſtyles, after hir claſſe of CSS whan þei han oon. It redeþ fillynges, ſtrokes, daſſhes and dimneſſes (opacity) from attributes and from ſhetes of ſtyles of CSS, ȝeueþ hewes (colours) hir names of xcolor or of CSS, turneþ hewes þat paſſen from oon into anoþer into ſhadynges of PGF, heedes of arwes into tippes of arrows.meta, paþes of clippynge into ſcopes wiþ <code>\clip</code>, þinges ſhewed more þan ones into <code>pic</code>s, and likneſſes (images) into <code>\includegraphics</code>; writynge kepeþ his ancre, his mikelneſſe (size), his kyn of ſtaues (font family), bold and ſlant and his hewe, wiþ þe ſtaues þat LaTeX holdeþ for his owene kept harmleſſe and <code>$...$</code> kept as rekenynge (math). Fyue ſteppes of ſhortenynge maken þe welle-writ ſhorter, but þe drawynge a lytel þe laſſe lyk, and <code>--check</code> ſetteþ þat which comeþ out þurgh LuaLaTeX. It gooþ eek þe oþer wey: welle-writ of TikZ is ſet by LaTeX and writen as SVG by dvisvgm. It is a craft for þe heſte-lyne (command line), wiþ a wyndowe (<code>py-svg2tikz-gui</code>) þat ſheweþ þe SVG and his TikZ ſyde by ſyde, turneþ aȝeyn at ech ſhifte of a ſettynge and foloweþ an SVG as Inkscape writeþ it doun, and it haþ a book of þe brukere (user manual) in Engliſſh and Spaigniſſh and may ben brouked from Python eek. It is writen in Python wiþ þe bok-hoord (library) þat comeþ wiþ Python allone (fontTools oonly for to drawen writynge as outlynes, PySide6 for þe wyndowe), and comeþ as a pakke for Fedora (in Copr), as a wheel, or from þe welle-writ (source) wiþ Python 3.14 or later.</p>
    </details>
  </li>
</ul>

## Oþere craftes


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
