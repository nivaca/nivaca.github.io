---
layout: page
ref: coding
title: Engynes
permalink: /me/engynes/
description: Engynes, ſcriptes and toles for to maken engynes, by Nicolás Vaughan.
---

I write engynes mooſt in [Python](https://www.python.org/): toles for þe lyne of comaundementz, engynes in wyndowes on þe deſke wiþ PySide6 (Qt), eekynges for KDE Plasma, and a fewe engynes for Android in Kotlin. Þe mooſt part of hem grew out of myn owene labour wiþ Latyn textes, TEI-XML, PDF writtes and muſyk. Þe code is on [GitHub](https://github.com/{{ site.github_username }}); þe tonges and toles þat I werk wiþ han [a page of hir owene]({{ "/me/engynes/toles/" | relative_url }}).

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Principal werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: a Latyn dictionarie wiþ morphologie</a></h2>
    <p class="project-role">v3.41 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in a terminal þat filleþ al þe ſcreene">TUI</abbr> · <abbr title="on þe lyne of comaundementz">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/me/engynes/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_en.webp" | relative_url }}" alt="Þe wyndowe of py-words in derk mode, ſhewynge þe entrees of perspicio" loading="lazy"></a>
    <p><b>py-words</b> is a dictionarie of Latyn and (poſt-)modern Engliſſh and of Latyn and Spaigniſſh, boþe weyes, writen in Python. It bigan from þe WORDS of William Whitaker, but boþe code and data han ben ſhapen newe, and now it conteneþ þe dictionarie of Latyn and modern Engliſſh of Lewis and Short and þe Spaigniſſh dictionaries of Echave-Sustaeta and of De Miguel. It vndooþ Latyn wordes declyned, and hoole lynes of Latyn, into hir formes and hir entrees in þe dictionarie, wiþ ſignifiaunces in modern Engliſſh or in Spaigniſſh, and it fyndeþ þe Latyn for modern Engliſſh or Spaigniſſh wordes. It renneþ in a wyndowe, on þe lyne of comaundementz, in þe terminal or in a web browſer, and nedeþ Python 3.13 or later, wiþ PySide6 for þe wyndowe. It werkeþ eek in KRunner, þe launcher of KDE Plasma, and as an engyn for Android þat bereþ wiþ it al þe dictionarie and nedeþ no conneccioun to þe Internet.</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Aſſaye it in youre browſer</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Mirour</a>
      <a class="button" href="{{ "/me/engynes/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Principal werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: to gloſen, to cancellen, to folien, to impoſen and to reden by OCR PDF writtes in oon engyn</a></h2>
    <p class="project-role">v1.51.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="on þe lyne of comaundementz">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/me/engynes/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in þe mode Annotate" loading="lazy"></a>
    <p><b>py-pdftools</b> chaungeþ PDF writtes: it gloſeþ hem and cancelleþ hem, it chaungeþ þe labels of hir pages, hir heed-lynes and foot-lynes, hir water-merkes and þe ordre of hir pages, it impoſeþ hem for emprentynge, it redeþ wiþ tesseract þe text of hir pages þat ben but pictures, and it chaungeþ hir text and hir pictures hemſelf. It bryngeþ togidre, in oon wyndowe and oon lyne of comaundementz, ſeuen engynes þat I wroot bifore it (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder and pdf2iso), and addeþ formes, digital ſeles, ſecree wordes, merkes, and þe ioynynge, departynge and exportynge of writtes. From verſioun 1.43.0 it openeþ eek PDFs from þe web, and an extenſioun of Firefox, “Open in py-pdftools”, ſendeþ it a lynk to a PDF or þe PDF þat is ſhewed in a tablet. It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PyMuPDF, pikepdf, reportlab and PySide6; it comeþ as an AppImage or a Flatpak for Linux, as pakkes for Fedora and Debian, wiþ a ſettere vp for Linux, or from þe ſources wiþ Python 3.14 or later.</p>
    <p><a class="button button-primary" href="{{ "/me/engynes/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Principal werk</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: an vnfoldere of abreuiaciouns and an hiſtorie of þe clipborde for Linux</a></h2>
    <p class="project-role">v4.8.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_en.webp" | relative_url }}" alt="Þe wyndowe of py-abbr in derk mode, ſhewynge þe abreuiaciouns founden for þis day" loading="lazy"></a>
    <p><b>py-abbr</b> vnfoldeþ abreuiaciouns on Linux: write <code>isod</code>, preſſe Enter, and þe date of þis day gooþ to þe clipborde, or, wiþ <code>|paste</code>, is put in þe wyndowe þere ȝe were werkynge. It renneþ in a ſmal wyndowe of his owene for to ſeken, opened wiþ a ſhorte keye þat ſerueþ ouer al þe deſke in Plasma, GNOME or oþer deſkes, and in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, þe launcher of KDE Plasma 6, after a keye word (<code>ex isod</code>); boþe vſen þe ſame abreuiaciouns. Þiſe dwellen in oon TOML file, chaunged by honde or in a wyndowe of ſettynges, and mowen vſen dates in any forme and any tonge, þe clipborde, ſmale formes þat axen for data, comaundementz of þe ſhelle and filtres þat mowen ben cheyned togidre (grete or ſmale lettres, markes of quotacioun, text copied from PDFs to ben vnwrapped), wiþ enſamples for LaTeX, Latyn and Spaigniſſh and for to fecchen BibTeX from a DOI; abreuiaciouns mowen eek ben broȝt in from espanso. Abreuiaciouns ben founden by hir names, by wordes of hir deſcripciouns, and by lettres writen in ordre wiþ oþere bitwene hem (<code>mcrns</code> fyndeþ <code>macrons</code>), and þe wyndowe may ſhewen hem by companyes. It fyndeþ eek emoji by hir names, in Engliſſh or in Spaigniſſh (<code>emoji star</code>). Þe wyndowe kepeþ eek his owene hiſtorie of þe clipborde, wiþ text and pictures: entrees mowen ben pynned, chaunged, ȝeuen a note, ſouȝt and put in many at ones, but ſecree wordes, þat which is copied in engynes þat men ſetten aſyde, and grete copies ben neuere kept; in Plasma it may taken þe place of Klipper, wiþ Meta+V. Til verſioun 3 it was cleped krunner-abbr. It is writen in Python and nedeþ Python 3.14 or later wiþ dbus-python and PyGObject, and PyQt6 or PySide6 for þe wyndowe; it comeþ as a pakke for Fedora (in Copr), an AppImage or a Flatpak, or from þe ſources.</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> See it on GitHub</a></p>
  </li>
</ul>

<h2 class="project-group">Dictionaries</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">Wiktionary from þe terminal or from þe deſke</p>
    <p class="project-role">v1.20 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr> · <abbr title="in a terminal þat filleþ al þe ſcreene">TUI</abbr> · <abbr title="in a wyndowe">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Sekeþ wordes in þe Engliſſh <a href="https://en.wiktionary.org">Wiktionary</a> wiþouten a web browſer, and ſheweþ al þe entree: eþimologie, pronunciacioun, tables of declinacioun, citaciouns and tranſlaciouns, for þe tonges þat ȝe cheſen.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.2 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk in KRunner: write <code>wk</code> and a word.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.5 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>A ſmal engyn for Android for to reden Wiktionary on a telephoun, wiþ þe tonges þat ȝe louen beſt firſt.</p>
    </div>
    <details>
      <summary>Rede more</summary>
    <p><b>py-wk</b> is an interface in Python to þe <a href="https://en.wiktionary.org">Engliſſh Wiktionary</a>, for to ſeken wordes wiþouten openynge a web browſer. It comeþ as a tole for þe lyne of comaundementz, an interface in a terminal þat filleþ al þe ſcreene and a wyndowe on þe deſke, and alle þre han þe ſame code. It ſheweþ al þe entree, nat oonly þe diffinicions: eþimologie, pronunciacioun, enſamples and citaciouns, notes of vſage, tables of declinacioun, ſynonymes, termes deryued and ſibbe, deſcendauntz and tranſlaciouns, for alle þe tonges of þe page or oonly þo þat ȝe cheſen (Latyn allone, as þus, or Latyn and Spaigniſſh). It may eek ſeken in þe titles of pages and ȝeuen JSON wel ordeyned for vſe in oþer engynes. A word writen wiþouten his accentes bryngeþ eek þe entrees of þe ſame word wiþ hem (<code>apostrofo</code> ſheweþ þe Spaigniſſh <i>apóstrofo</i> and þe Italien <i>apostrofò</i>). It nedeþ but Python 3.15 or later and þe librarie þat comeþ wiþ it (and Tkinter for þe wyndowe), and þere is eek an AppImage for Linux þat haþ wiþinne itſelf al þat it nedeþ.</p>
    <p><b>krunner-py-wk</b> bryngeþ <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> to <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a> in KDE Plasma 6: write <code>wk</code> and a word, and his entrees in Wiktionary apperen, oon for ech part of ſpeche in ech tonge, wiþ þe lyne of þe heed word and þe firſte diffinicions. Þe tonges mowen ben choſen in þe queſtioun itſelf (<code>wk rosa @la</code> for Latyn allone), expreſſiouns of ſondry wordes werken eek, and a word þat haþ no page ſheweþ titles lyk vnto it. Enter openeþ þe entree in þe wyndowe of py-wk, and oþere dedes copien al þe entree or openen it on Wiktionary. Þe ſekynges abyden til ȝe reſten in youre writynge and rennen on a þreed by hemſelf, ſo þat KRunner neuere hangeþ, and þe lateſt fyndynges ben kept in ſtore. A ſmal wyndowe of ſettynges ſetteþ þe prefix, þe tonges and þe nombre of fyndynges and of diffinicions þat ben ſhewed. It is writen in Python and nedeþ Python 3.14 or later, py-wk and þe bindynges of D-Bus for Python, and comeþ as a pakke for Fedora (in Copr, wiþ þat of py-wk) or from þe ſources.</p>
    <p><b>wk: Wiktionary Reader</b> is a ſmal engyn for Android for to reden þe <a href="https://en.wiktionary.org">Engliſſh Wiktionary</a>, þe ſibbe of <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> on Android. Ȝe writen a word in any tonge, wiþ wordes ſuggeſted by Wiktionary as ȝe writen, and it ſheweþ al þe entree, wiþ þe ſtyles of þe ſite maad mete for a telephoun: brode tables meuen ſidewardes in hir owene box, þe titles of þe ſecciouns openen and cloſen at a touche, and a barre at þe top telleþ þe tonges of þe page, þo þat ȝe louen beſt firſt and þe oþere hid, but oon touche awey. Lynkes to oþere entrees openen in þe engyn, in þe riȝte tonge, and oþere lynkes openen in þe browſer. A word may ben ſouȝt from any engyn, by cheſynge it and þanne <i>Look up in Wiktionary</i>, or by ſendynge a text to wk. Pages ben kept a wyke, ſo þat a word ſeyn bifore openeþ anon, and þe engyn foloweþ þe liȝte or derke mode of þe ſyſteme. Þe interface ſpekeþ Engliſſh and Spaigniſſh. It is writen in Kotlin wiþ nat but þat which Android ȝeueþ, noon oþere libraries (þe APK of þe edicioun is aboute 80 KB), and nedeþ Android 10 or later.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Þe deſke of Linux</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Files ſhewed at a look, in þe wiſe of Quick Look, for KDE Plasma</p>
    <p class="project-role">v1.2.0 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Preſſe Space on a file in Dolphin and a ſiȝte of it appereþ: ymages, PDFs, bokes in EPUB, Markdown, code, ſoun, video, tables of rekenynge and writtes of office. A braunche, ſhapen newe, of þe engyn of Mustapha Alioglou.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>QuickView</b> is a braunche, ſhapen newe, of <a href="https://github.com/MustaphaAlioglou/QuickView">þe QuickView of Mustapha Alioglou</a>, an engyn þat ſheweþ files at a look, in þe wiſe of Quick Look in macOS, for KDE Plasma 6: cheſe a file in Dolphin, preſſe Space, and a panel þat floteþ ſheweþ it; þe keyes of þe arwes walken þurgh þe folder or turnen þe leues of many files choſen togidre. It ſheweþ ymages, PDFs (wiþ ſekynge and a table of contentz by þe ſyde), bokes in EPUB leyd out as pages, Markdown as it ſholde ben ſeyn, ſource code wiþ his ſyntaxe peynted in colours, HTML, ſoun and video, þe contentz of archiues, tables of rekenynge as verray tables, rowe by rowe, and writtes of office leyd out as pages þurgh LibreOffice. PDFs, and writtes of text of Word or of ODF, ſhewen hir commentes. A daemon þat dwelleþ alwey in þe computour makeþ þe panel apperen in aboute 20 ms, and euery part þat redeþ þe files renneþ in a cloſe of bubblewrap, wiþouten acces to þe net or to þe files of þe computour. Þe braunche ſuffreþ eek þe LibreOffice of Flathub, amendeþ a defaute þat myȝte leuen þe panel hangynge, departeþ þe daemon in ſmallere parties and makeþ þe ſettere vp ſtrenger. It is writen in Python wiþ PySide6 and nedeþ Python 3.15 or later and bubblewrap.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Curſours of Windows þat meuen, for KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Turneþ curſours of Windows þat meuen, as þe dinoſaure þat walkeþ in þe olde þemes of Windows, into curſours þat meuen for KDE Plasma, and putteþ hem in copies of þe þemes of poyntours þat ȝe han.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-ani2xcursor</b> turneþ curſours of Windows þat meuen (<code>.ani</code>) into curſours þat meuen for Linux, in þe formes þat KDE Plasma redeþ. It bigan wiþ oon curſour, þe dinoſaure þat walkeþ in þe olde þemes of Windows, but it werkeþ wiþ any <code>.ani</code>. For ech curſour and ech þeme of poyntours þat it fyndeþ (Breeze, Capitaine Cursors, macOS Monterey or any oþer), it makeþ a copie of þe þeme, named after þe curſour (“Breeze Dark-dinosaur”), in which þe curſour of biſyneſſe and þe curſour of an engyn þat is bigynnynge bicomen þat which meueþ; a curſour may eek bryngen a curſour of progreſſe of his owene. Þe original þemes ben nat touched. Þe curſour is writen as a file of Xcursor, in þe þre ſiſes þat Breeze vſeþ, and as þe curſours in SVG of Plasma 6, þat mowen growen and ſhrynken, whan þe þeme haþ hem; þe ymages oon after oþer, hir tymes and þe hotspot comen from þe <code>.ani</code>, olde or newe, and pixel art dwelleþ ſharpe at any ſiſe. It may ſetten vp þe newe þemes for Plasma and remeuen hem aȝeyn, and it toucheþ no folder but þo þat it made itſelf. No <code>.ani</code> comeþ wiþ it, ſyn þe mooſt part of þe olde ones belongen to Microsoft. It is writen in Python wiþ nat but þe librarie þat comeþ wiþ Python, nedeþ Python 3.14 or later, and comeþ as an RPM for Fedora or from þe ſources.</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">Lettres þat ȝe wolde nat haue, to þe caſtynge awey, by reules of youre owene</p>
    <p class="project-role">v0.2.3 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Meueþ lettres þat ȝe wolde nat haue to þe caſtynge awey, in a box of lettres of Microsoft 365 (Outlook) or in any box of IMAP, after reules þat ȝe writen. It lokeþ eek in þe folder of robous, and euery dede may ben vndo.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-antispam</b> meueþ lettres þat ȝe wolde nat haue to þe caſtynge awey, after reules of youre owene. It werkeþ on a box of lettres of Microsoft 365 (Outlook), þurgh Microsoft Graph, or on any box of IMAP (Gmail, Fastmail, Proton Mail Bridge, þe owene ſeruour of an vniuerſitee), and it lokeþ in þe folder of robous as wel as in þe Inbox, ſo þat it caccheþ eek þat which þe filtre of ſpam of þe ſeruour haþ put aſyde: in Microsoft 365, lettres from ſendres þat ben ſhet out goon oonly to Junk Email, and þe reules of þe Inbox rennen nat þere. Manye boxes mowen ben handled at ones, ech wiþ his owene acount, wiþ þe ſame reules. Þe reules dwellen in oon file of text and accorden wiþ þe addreſſe of þe ſendere, his domayne or his name, þe ſubiect (by a regular expreſſioun), þe receyueres or any heed, allone or ioyned; oþere reules kepen lettres ſauf (<code>allow:</code>) or taken hem out of þe folder of robous (<code>keep:</code>). Ech lettre is merked as red bifore it gooþ to þe caſtynge awey, euery dede is writen in þe regiſtre wiþ his reule, and <code>antispam restore</code> vndooþ it. It may eek vnſubſcriben from þe ſendres ſhet out þat ſuffren it wiþ oon clik, ſhewen þe ſendres þat ȝe neuere reden and how ofte ech reule werkeþ, and ſenden a ſhort ſumme ech wyke to þe deſke; an orloge of systemd renneþ it euery day. It is writen in Python wiþ nat but þe librarie þat comeþ wiþ Python, nedeþ Linux and Python 3.14 or later, and comeþ as an RPM for Fedora or from þe ſources.</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">To lokken þe keyborde a while, for to clenſen it</p>
    <p class="project-role">v0.2.1 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Lokkeþ euery keyborde a while, wiþ a grete rekenynge of þe ſecoundes þat remaynen, ſo þat it may ben clenſed; þe mous and þe touchpad werken ſtille, on Wayland and on X11.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-lockkeyboard</b> is a ſmal wyndowe þat lokkeþ þe keyborde a while, ſo þat it may ben clenſed. While þe tyme renneþ (30 ſecoundes, but if men cheſe oþer), no keye comeþ to þe deſke ne to any engyn, and þe wyndowe ſheweþ a grete rekenynge of þe ſecoundes þat remaynen, wiþ two botouns: +30 s addeþ anoþer ſpace of tyme, and Unlock now ȝeueþ þe keyborde aȝeyn anon, as þe cloſynge of þe wyndowe ȝeueþ it. It takeþ þe keybordes wiþ þe <code>EVIOCGRAB</code> of þe kernel, ſo þat it werkeþ in þe ſame wiſe on Wayland and on X11, and it takeþ oonly verray keybordes: mys, touchpads, trackpoints, tables for to drawen vpon and ſcreenes þat felen þe touche ben neuere lokked, and <code>--list</code> ſheweþ what ſholde ben. Oonly a ſmal helpere, wiþ nat but þe librarie þat comeþ wiþ Python, renneþ wiþ þe riȝtes of root; ſet vp wiþ a reule of polkit, it lokkeþ wiþouten axynge a ſecree word, and it ȝeueþ þe keyborde aȝeyn as ſoone as þe wyndowe cloſeþ or dyeþ, or at his owene terme, ſo þat þe keyborde may nat dwellen lokked by errour. Þe interface ſpekeþ Engliſſh and Spaigniſſh. It is writen in Python wiþ Tkinter, nedeþ Linux and Python 3.14 or later, and comeþ as a pakke for Fedora (in Copr), a wheel, or from þe ſources.</p>
    </details>
  </li>

  <li class="project" id="krunner-org-roam">
    <h3><a href="https://github.com/{{ site.github_username }}/krunner-org-roam">krunner-org-roam</a></h3>
    <p class="project-tagline">Youre notes of org-roam, ſouȝt from KRunner</p>
    <p class="project-role">v1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-org-roam">GitHub</a></p>
    <p>Sekeþ from KRunner, in KDE Plasma 6, þe rubriches of youre notes of org-roam, and openeþ hem in Emacs at þat rubriche; it may alſo bigynne a newe note.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>krunner-org-roam</b> putteþ þe rubriches of youre notes of <a href="https://www.orgroam.com/">org-roam</a> in KRunner, in KDE Plasma 6: write <code>org</code> and ſom wordes, and þe rubriches þat han hem apperen, wiþ þe titles of hir notes and hir tagges; <code>org rosa #latin</code> kepeþ oonly þat which is tagged latin. Þe ſekynge takeþ noon hede of capital lettres, accentes and apoſtrophes, fyndeþ a word eek in þe rubriches aboue or in þe title of þe note, ſekeþ alſo þe ſecounde names (aliases), and putteþ firſt þo þat acorden fully and þe notes þat ȝe openen mooſt ofte. Þe keye Enter openeþ þe note in Emacs at þat rubriche, vnfolden, in þe Emacs þat renneþ al redy or in a newe; oþere dedes copien a lynk of Org to þe rubriche, and þe laſte fyndynge, or <code>org !new</code> wiþouten ſekynge, openeþ þe ſekere of nodes of org-roam (node finder) in a newe wyndowe of Emacs, for to make a newe note, wiþ þe title writen al redy. It takeþ þe liſte of þe notes from þe database of org-roam (or euery file <code>.org</code> of þe folder) and þe rubriches from þe files hemſelf, and redeþ a file aȝeyn oonly whan it is chaunged; a ſmal wyndowe of ſettynges, in Tk, haþ a ſekynge for to aſſayen and þe hiſtorie. It is writen in Python, ſpekeþ wiþ KRunner by D-Bus, nedeþ Python 3.14 or later, and comeþ as a pakke for Fedora (in Copr) or from þe ſources.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Muſyk</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">To pleyen muſyk more ſlowe or more ſwifte wiþouten chaungynge þe heiȝte of þe ſoun</p>
    <p class="project-role">v2.3.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Pleyeþ muſyk more ſlowe or more ſwifte wiþouten chaungynge þe heiȝte of þe ſoun, for to exercyſen a pece and lernen it by ere. It haþ cercles, fyndeþ þe note of a paſſage, counteþ bifore þe muſyk bigynneþ, openeþ þe ſoun of videos of YouTube (eek from Firefox, wiþ an extenſioun of his owene), and haþ a verſioun for Android þat openeþ þe ſame files.</p>
    <p><a class="button button-primary" href="{{ "/me/engynes/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More þerof</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">An exacte temprour of ſtrenges, wiþ a nedle and a ſtrobe</p>
    <p class="project-role">v0.7.0 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in a terminal þat filleþ al þe ſcreene">TUI</abbr> · <abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>A temprour of ſtrenges for giterne, baſſe, grete fiþele and fiþele, or for any note, wiþ a nedle and a ſtrobe. It fyndeþ þe ground ſoun from alle þe ſounes aboue it, ſo þat euen a lowe ſtreng, herd þurgh a ſmal microphone, is wel tempred.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-tuner</b> is a temprour of ſtrenges for giterne, baſſe, grete fiþele and fiþele, wiþ a chromatik mode for any oþer inſtrument. It ſheweþ a nedle wiþ þe place where þe ſtreng is in tune in grene, a ſtrobe of þre bandes, or boþe, and it renneþ in a wyndowe, in a terminal þat filleþ al þe ſcreene or as a ſingle lyne on þe lyne of comaundementz. It fyndeþ þe ground ſoun from alle þe ſounes aboue it of þe ſtreng, wiþ hir inharmonicitee, ſo þat it redeþ wel a lowe ſtreng euen whan a ſmal microphone vnneþe hereþ his ground ſoun; on a ſtreng þat ſowneþ ſtedefaſtly þe redynge dwelleþ wiþinne aboute a tenþe of a cent, euen wiþ ſom noyſe. It knoweþ þe commune temprynges and oþere (Drop D, DADGAD and þe open temprynges, þe baſſe of fyue and of ſixe ſtrenges, þe ſolo temprynge of þe grete fiþele, two scordature of þe fiþele), takeþ temprynges þat men maken hemſelf, and compareþ wiþ þe neiȝeſte ſtreng or wiþ oon þat is lokked. Þe A of reference gooþ from 380 to 480 Hz by tenþes of an hertz, and þe notes mowen ben named in Engliſſh, in Latyn (Do Re Mi) or in þe tonge of Almaigne (wiþ H and B). It may eek meſuren a recordynge in WAV, note by note, and ſownen a forke of temprynge, a note þat laſteþ til it be ſtynted. It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PySide6, NumPy and sounddevice; it comeþ as an AppImage, as a pakke for Fedora (eek in Copr), as a wheel, or from þe ſources wiþ Python 3.14 or later.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">A metronome wiþ accentes, ſubdiuiſiouns and a temps ſmyten by honde</p>
    <p class="project-role">v0.1.3 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="in a terminal þat filleþ al þe ſcreene">TUI</abbr> · <abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>A metronome wiþ accentes, ſubdiuiſiouns, ſeuen ſounes and a temps ſmyten by honde. Ech clik falleþ on his exacte ſample, and a peynture þat meueþ ſheweþ þe beet.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome for Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>Þe ſame metronome on þe telephoun; it pleyeþ forþ whan þe ſcreene is derk.</p>
    </div>
    <details>
      <summary>Rede more</summary>
    <p><b>py-metronome</b> is a metronome þat renneþ in a wyndowe, in a terminal þat filleþ al þe ſcreene or as a ſingle lyne on þe lyne of comaundementz. Þe temps gooþ from 20 to 300 BPM, ſet wiþ a ſlidere or wiþ þe keyes or ſmyten wiþ þe beet, and his name in þe tonge of Ytaille (Largo, Andante, Allegro…) is ſhewed biſyde it; a meſure haþ from 1 to 16 beetes, þe firſte wiþ accent or nat, and þe beet may ben departed in two, in þre or in foure, wiþ a ſofter clik of hir owene. It haþ ſeuen ſounes (wood, woodblock, cowbell, claves, hi-hat, beep and click) and an encrees of þe ſoun for to pleyen ouer a loud inſtrument. Ech clik falleþ on his exacte ſample, ſo þat noon errour of roundynge heepeþ vp at any temps, and þe beet is ſhewed whan it is herd, þe tariynge of þe card of ſoun taken in acount; euery chaunge is herd from þe nexte clik, wiþouten ſtynt. A peynture þat meueþ comeþ wiþ ech beet: a plomet þat ſwyngeþ, a bal þat boundeþ, a ſtroke þat ſwepeþ, a ryng þat filleþ þurgh þe meſure, a leyt, or þe figure þat a maiſter of ſyngeres draweþ wiþ his honde. A ful feynt noyſe bitwene þe cliks kepeþ Bluetooth heedphones from fallynge ſtille, and þe cliks mowen eek ben writen to a file of WAV. It ſpekeþ Engliſſh and Spaigniſſh, and is writen in Python wiþ PySide6, NumPy and sounddevice; it comeþ as an AppImage, a pakke for Fedora (eek in Copr), a pakke for Debian, a wheel, or from þe ſources wiþ Python 3.14 or later.</p>
    <p><b>py-metronome for Android</b> is þe verſioun for Android of <a href="#py-metronome">py-metronome</a>, wiþ þe ſame cliks writen aȝeyn in Kotlin and þe ſame ſettynges. Ech clik is ſet at his exacte ſample in þe ſoun þat gooþ to þe ſpekere, nat tymed by a clokke þat þe telephoun may waken late, ſo þat þe temps ſwerueþ nat at any ſpede from 20 to 300 BPM; and þe beet is ſhewed whan it leueþ þe ſpekere, eek þurgh Bluetooth heedphones, þat tarien þe ſoun by a part of a ſecounde. Þe temps is ſet wiþ − and +, wiþ a ſlidere, by writynge it or by ſmytynge wiþ þe beet (þe myddel of þe laſte ſmytynges, ſo þat oon vneuene ſmytynge meueþ it nat). It haþ from 1 to 16 beetes in a meſure, þe firſte wiþ accent or nat, þe beet departed in two, in þre or in foure, þe ſeuen ſounes of þe engyn of þe deſke, an encrees of þe ſoun, and oon peynture þat meueþ: þe plomet of a metronome maad by craft of wheles, a bal þat boundeþ, a ſtroke þat ſwepeþ, a ryng þat filleþ þurgh þe meſure, a leyt, or þe figure of a maiſter of ſyngeres. It pleyeþ forþ wiþ þe ſcreene derk or þe engyn left, wiþ a notificacioun þat ſheweþ þe temps and haþ a botoun Stop, and it ſtynteþ whan þe heedphones ben vnknyt; wiþ a keyborde, þe keyes ben þo of þe deſke. It axeþ leue oonly for to ſhewen þat notificacioun, and vſeþ nat þe Internet. It nedeþ Android 10 or later; þe APK ſeeled is in þe ediciouns, and þe engyn may eek ben ſet vp, and kept newe, wiþ Obtainium or from my <a href="https://nivaca.codeberg.page/fdroid/">repoſitorie of F-Droid</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">TEI, XML and LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">TEI-XML preued by Schematron, from þe terminal</p>
    <p class="project-role">v2.9 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Preueþ writtes of TEI-XML aȝeyns þe reules of Schematron of an ODD and telleþ euery treſpas, nat oonly þe firſte hundred. His reporte in JSON dryueþ þe two eekynges for editours þat folwen.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-schematron</b> is a ſcript of Python þat preueþ writtes of TEI-XML aȝeyns þe reules of Schematron þat dwellen in an ODD (or in a <code>.sch</code> drawen out already, or gadered from a ſcheme of RelaxNG maad from an ODD: þe reules þat Jing takeþ noon hede of), and renneþ hem wiþ Saxon. Nat as oXygen, þat ſtynteþ ſtille after an hundred errours, it telleþ euery treſpas, wiþ þe nombre for ech reule and, ȝif men axen it, þe nombre of þe lyne and þe <code>xml:id</code> of ech treſpaſſour, and ſeiþ exactly how many it lefte out whan þe liſte is cutte ſhort. Vpon treſpaſſes it ȝeueþ a code of endynge oþer þan 0, ſo þat it may rennen in a Makefile or in a hook of pre-commit. It nedeþ Python 3.15 or later, <code>saxonche</code> and <code>lxml</code>.</p>
    <p>It fyndeþ eek þe ſcheme by itſelf from þe declaraciouns <code>&lt;?xml-model?&gt;</code> of þe writ, and a ſcript of þe ſhelle þat gooþ wiþ it, <code>py-schematron-all.sh</code>, addeþ þe preuynge of þe ſtructure aȝeyns RelaxNG wiþ jing and ȝeueþ oon verdit for boþe. His reporte in JSON dryueþ þe two eekynges for editours deſcryued here after, ech in a repoſitorie of his owene: þe extenſioun <a href="#schematron-validator">Schematron Validator</a> for VS Code and [py-schematron.el](#py-schematron-el) for Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">TEI-XML preued as ȝe writen, in VS Code</p>
    <p class="project-role">v0.13.1 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron in VS Code: ech treſpas is vnderlyned as ȝe writen and liſted in þe panel Problems, wiþ þe errours of RelaxNG eek, ȝif jing be ſet vp.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>Schematron Validator</b> is an extenſioun of VS Code þat bryngeþ <a href="#py-schematron">py-schematron</a> into þe editour. It preueþ files of XML and TEI aȝeyns reules of Schematron (from a <code>.sch</code>, an ODD, or a ſcheme of RelaxNG wiþ reules wiþinne it) as ȝe writen, whan þe file is opened and whan it is ſaued, chaunges nat ſaued included. Ech treſpas is vnderlyned on þe element þat treſpaſſeþ and liſted in þe panel Problems, wiþ his weiȝte taken from þe <code>role</code> of þe reule. Ȝif þe ſcheme be of RelaxNG and <a href="https://relaxng.org/jclark/jing.html">jing</a> be ſet vp, errours of ſtructure ben added eek, and XML yuel formed is merked where þe broken tagge was opened. Þe ſcheme is founden from þe declaracioun <code>&lt;?xml-model?&gt;</code> of þe writ or ſet in þe ſettynges; a ſigne in þe barre of ſtaat ſheweþ wheþer þe file be clene, and comaundementz leten yow cheſen þe interpretour of Python or drawen doun aȝeyn a ſcheme þat was chaunged at his welle. Þe ſcript comeþ wiþ it; þe extenſioun nedeþ Python 3.15 or later wiþ <code>saxonche</code> and <code>lxml</code>, and a comaundement ſetteþ hem vp.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Sette it vp from þe Marketplace</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">TEI-XML preued as ȝe writen, in Emacs, wiþ Flycheck or Flymake</p>
    <p class="project-role">v1.1.2 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron in Emacs, wiþ Flycheck or Flymake: problemes vnderlyned as ȝe writen, and completioun from þe ſcheme of RelaxNG in nxml-mode.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-schematron.el</b> is a pakke of Emacs þat bryngeþ <a href="#py-schematron">py-schematron</a> into þe editour, wiþ Flycheck whan it is ſet vp, or wiþ Flymake, þat comeþ wiþ Emacs. It preueþ euery buffer þat haþ a declaracioun <code>&lt;?xml-model?&gt;</code> as ȝe writen, at þe openynge and at þe ſauynge; chaunges nat ſaued ben preued from a priuee copie for a tyme, ſo þat þe file itſelf is neuere writen. Ech probleme is vnderlyned, wiþ his meſſage whan þe curſour is vpon it and þe preuynge þat fond it (Schematron, RelaxNG, or XML whan þe writ is nat wel formed), and þe mode line ſheweþ þe nombres; a comaundement of reporte ȝeueþ þe ful reporte in text of þe file, ech lyne lynked to þe writ. Whan þe ſcheme is of RelaxNG, it preueþ eek þe ſtructure wiþ <a href="https://relaxng.org/jclark/jing.html">jing</a> and ȝeueþ þe ſcheme, turned wiþ trang, to nxml-mode, ſo þat completioun profreþ þe elementz and attributes þat þe ſcheme ſuffreþ where þe curſour is. Syn þe reules of a ſcheme mowen reden files and fecchen URLs, it preueþ oonly writtes liſted in þe <code>trusted-content</code> of Emacs. It nedeþ Emacs 31 or later and Python 3.15 or later wiþ <code>saxonche</code> and <code>lxml</code>, whiche <code>M-x py-schematron-setup</code> ſetteþ vp; jing and trang ben at youre choys.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">Schemes of RELAX NG from ODDs of TEI, from þe lyne of comaundementz</p>
    <p class="project-role">v1.4 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Makeþ þe ſcheme of RELAX NG of an ODD of TEI from þe lyne of comaundementz, wiþ þe ſame two transformaciouns of TEI þat oXygen renneþ, and ſeiþ wheþer þe ſcheme was chaunged in ſooþ.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>ODD2RNG</b> turneþ an ODD of TEI into his ſcheme of RELAX NG wiþouten openynge oXygen. It renneþ þe ſame two transformaciouns of þe TEI Stylesheets, wiþ þe ſame parametres, as þe ſcenarie <i>TEI ODD to RELAX NG XML</i> of oXygen, ſo þat þe ſcheme þat it writeþ is þe ſame as þat of oXygen, ſaue þe date of his makynge in þe comment of his heed (compared on þe ODD of þe werk SMTrad). But if men bidde it oþerwiſe, it writeþ <code>out/NAME.rng</code> biſyde þe ODD, as oXygen writeþ it, and putteþ þe newe ſcheme in þe place of þe olde oonly whan it is complet, ſo þat an editour or a preuere neuere redeþ it half writen; his laſte lyne ſeiþ wheþer þe ſcheme is newe, chaunged, or vnchaunged ſaue þe date, þat is to ſeyn, wheþer þere be any þing worþ a commit. Þe TEI Stylesheets and þe ſource of TEI (<code>p5subset.xml</code>) mowen comen from a clone of þe repoſitorie of TEI or from wiþinne oXygen; hir places ben kept in a file of ſettynges, and a ſettere vp putteþ þe comaundement on þe PATH. It nedeþ Python 3.15 or later wiþ <code>saxonche</code>.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">Þe patrouns of code of Oxygen XML Editor in Emacs, and aȝeyn</p>
    <p class="project-role">v0.1.2 · <span class="project-tags"><abbr title="on þe lyne of comaundementz">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Turneþ þe patrouns of code of Oxygen XML Editor into patrouns of Tempel for Emacs, and aȝeyn. A pakke of Emacs makeþ hem beren hem as þei diden in Oxygen.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-oxytempel</b> takeþ þe patrouns of code ſent out from Oxygen XML Editor and writeþ hem as patrouns for <a href="https://github.com/minad/tempel">Tempel</a>, þe pakke of patrouns of Emacs; it gooþ eek þe oþer wey, from files of Tempel to a file þat Oxygen may bryngen in, ſo þat patrouns writen by honde in Emacs mowen goon aȝeyn to Oxygen. Þe 309 patrouns þat comen wiþ Oxygen ben left out, ſo þat oonly þo þat men maken hemſelf ben turned. A pakke of Emacs þat comeþ wiþ it makeþ þe patrouns turned beren hem as þei diden in Oxygen: þei wrappen þat which is choſen, <code>${id}</code> ȝeueþ a newe id, <code>${ask(...)}</code> axeþ in þe minibuffer, <code>${xpath_eval(...)}</code> is rekened on þe writ wiþ Saxon, þe curſour endeþ where <code>${caret}</code> was, and patrouns wiþ a ſhorte keye geten a keye. It nedeþ Python 3.14 or later and Emacs 29.1 or later wiþ Tempel, and <code>saxonche</code> oonly for þe patrouns of XPath; it comeþ as a pakke for Fedora or from þe ſources.</p>
    <p>Þe pakke of Emacs, <code>oxytempel.el</code>, werkeþ wiþ nxml-mode: his minor mode, <code>oxytempel-mode</code>, is turned on wiþ þe firſte file of XML þat men openen, nat at þe bigynnynge, and addeþ þe patrouns turned to þe <code>tempel-path</code> of Tempel, ſo þat þei ben put in wiþ <code>tempel-complete</code>, <code>tempel-expand</code> or <code>tempel-insert</code>, as any oþer patroun of Tempel; to wrappe text, men cheſen it firſt. Þe ſhorte keyes of Oxygen ben bounden vnder <code>C-c C-y</code> (þe prefix may ben chaunged). Þe patrouns of XPath ben rekened by callynge <code>oxytempel.py</code>, þat þe pakke fyndeþ biſyde it. Wiþ <a href="https://github.com/radian-software/straight.el">straight.el</a>, þis forme ſetteþ it vp from þe repoſitorie, and Tempel wiþ it, and nedeþ noon oþer þing:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">Drawynges in SVG as clene code of TikZ for LaTeX, and aȝeyn</p>
    <p class="project-role">v0.5.2 · <span class="project-tags"><abbr title="in a wyndowe">GUI</abbr> · <abbr title="on þe lyne of comaundementz">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Turneþ drawynges in SVG into code of TikZ þat redeþ as ȝif it were writen by honde: rectangles, roundels, arkes and nodes in ſtede of curues of Bézier, wiþ ſtyles named. It turneþ eek TikZ into SVG, and haþ a wyndowe þat ſheweþ boþe drawynges ſyde by ſyde.</p>
    <details>
      <summary>Rede more</summary>
    <p><b>py-svg2tikz</b> turneþ drawynges in SVG into code of TikZ for LaTeX, and ſekeþ to writen þe code þat a man wolde writen by honde, nat an heep of curues of Bézier: a rectangle bicomeþ a <code>rectangle</code>, a roundel a <code>circle</code>, an ark an <code>arc</code>, text a <code>\node</code>, euen whan þe SVG draweþ hem as playne paþes (as Inkscape draweþ roundels), and opciouns þat comen aȝeyn bicomen ſtyles named, after hir claſſe of CSS whan þei han oon. It redeþ fillynges, ſtrokes, daſſhes and opacitees from attributes and from ſhetes of ſtyles of CSS, ȝeueþ colours hir names of xcolor or of CSS, turneþ colours þat paſſen from oon into anoþer into ſhadynges of PGF, heedes of arwes into tippes of arrows.meta, paþes of clippynge into ſcopes wiþ <code>\clip</code>, elementz ſhewed more þan ones into <code>pic</code>s, and ymages into <code>\includegraphics</code>; text kepeþ his ancre, his ſiſe, his familie, bold and italik and his colour, wiþ þe ſpeciale lettres of LaTeX kept ſauf and <code>$...$</code> kept as maþematik. Fyue degrees of ſimpleneſſe maken þe code ſhorter at þe coſt of a ſmal difference in þe drawynge, and <code>--check</code> compileþ þe reſulte wiþ LuaLaTeX. It gooþ eek þe oþer wey: code of TikZ is compiled by LaTeX and writen as SVG by dvisvgm. It is an engyn for þe lyne of comaundementz, wiþ a wyndowe (<code>py-svg2tikz-gui</code>) þat ſheweþ þe SVG and his TikZ ſyde by ſyde, turneþ aȝeyn at ech chaunge of a ſettynge and foloweþ an SVG as Inkscape ſaueþ it, and it haþ a book of þe vſere in Engliſſh and Spaigniſſh and may ben vſed from Python eek. It is writen in Python wiþ þe librarie þat comeþ wiþ Python allone (fontTools oonly for to drawen text as outlynes, PySide6 for þe wyndowe), and comeþ as a pakke for Fedora (in Copr), as a wheel, or from þe ſources wiþ Python 3.14 or later.</p>
    </details>
  </li>
</ul>

## Oþere engynes


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
