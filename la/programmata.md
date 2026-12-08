---
layout: page
ref: coding
title: Programmata
permalink: /la/programmata/
description: Programmata, scripta et instrumenta programmandi Nicolai Vaughan.
---

Programmata scribo maxime lingua [Python](https://www.python.org/): instrumenta ex linea mandatorum, programmata in fenestra cum PySide6 (Qt), additamenta pro KDE Plasma et pauca programmata pro Android lingua Kotlin scripta. Pleraque ex labore meo proprio circa textus Latinos, TEI-XML, documenta PDF et musicam orta sunt. Fontes in [GitHub](https://github.com/{{ site.github_username }}) reperiuntur; de linguis et instrumentis quibus utor [pagina propria]({{ "/la/programmata/instrumenta/" | relative_url }}) agit.

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Opus precipuum</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: lexicon Latinum cum morphologia</a></h2>
    <p class="project-role">v3.41 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · <abbr title="in terminali totum quadrum occupans">TUI</abbr> · <abbr title="in linea mandatorum">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/la/programmata/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_la.webp" | relative_url }}" alt="Fenestra py-words in modo obscuro, articulos vocis perspicio ostendens" loading="lazy"></a>
    <p><b>py-words</b> lexicon est Latino-Anglicum et Latino-Hispanicum, in utramque partem, lingua Python scriptum. Ex programmate WORDS Guillelmi Whitaker ortum est, sed et codex et data de novo ordinata sunt, et nunc lexicon Anglicum Lewis et Short continet et Hispanica Echave-Sustaeta et De Miguel. Voces Latinas declinatas vel coniugatas, et integros versus, in formas suas et lemmata resolvit, cum significationibus Anglice vel Hispanice redditis, et voces Latinas pro Anglicis aut Hispanicis invenit. In fenestra, in linea mandatorum, in terminali vel in navigatro operatur, et Python 3.13 aut recentiorem requirit, cum PySide6 pro fenestra. Operatur etiam in KRunner, instrumento KDE Plasma ad programmata incipienda, et ut applicatio Android, que totum lexicon secum fert nec rete requirit.</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> In navigatro tuo experire</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Speculum</a>
      <a class="button" href="{{ "/la/programmata/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Plura de eo</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Opus precipuum</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: documenta PDF uno programmate annotare, expungere, foliare, imponere et per OCR legere</a></h2>
    <p class="project-role">v1.51.0 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · <abbr title="in linea mandatorum">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/la/programmata/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_en.webp" | relative_url }}" alt="py-pdftools in modo Annotare" loading="lazy"></a>
    <p><b>py-pdftools</b> documenta PDF tractat: ea annotat et expungit, titulos, capita et calces paginarum, signa aquatica et ordinem earum mutat, ad impressionem imponit, textum paginarum in imagines translatarum per tesseract legit, et ipsum textum imaginesque earum mutat. Septem programmata que ante ipsum scripsi (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder et pdf2iso) in una fenestra et una linea mandatorum coniungit, et eis addit formulas, subscriptiones digitales, verba arcana, signacula, et documenta coniungere, dividere et exportare. Ab editione 1.43.0 etiam documenta PDF ex rete aperit, et extensio Firefox, «Open in py-pdftools», ei nexum ad PDF vel PDF in tabula ostensum mittit. Anglice et Hispanice loquitur, et lingua Python cum PyMuPDF, pikepdf, reportlab et PySide6 scriptum est; vel ut AppImage aut Flatpak pro Linux, vel ut fasciculus Fedore aut Debian, vel per programma instituendi pro Linux, vel ex fontibus cum Python 3.14 aut recentiore instituitur.</p>
    <p><a class="button button-primary" href="{{ "/la/programmata/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Plura de eo</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Opus precipuum</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: abbreviationes explicare et memorie transcriptorie historiam servare in Linux</a></h2>
    <p class="project-role">v4.8.0 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_en.webp" | relative_url }}" alt="Fenestra py-abbr in modo obscuro, abbreviationes pro today inventas ostendens" loading="lazy"></a>
    <p><b>py-abbr</b> abbreviationes in Linux explicat: scribe <code>isod</code>, preme Enter, et dies hodiernus in memoriam transcriptoriam exscribitur, vel, addito <code>|paste</code>, in fenestra ubi laborabas inseritur. In parva fenestra inquisitionis propria currit, que compendio clavium communi in Plasma, GNOME aliisque mensis aperitur, et in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, instrumento KDE Plasma 6 ad programmata incipienda, post verbum clavem (<code>ex isod</code>); utraque eisdem abbreviationibus utitur. Hee in uno documento TOML servantur, quod manu vel in fenestra optionum emendatur, et dies quavis forma et lingua, memoriam transcriptoriam, parvas formulas que data petunt, mandata terminalis et cola inter se concatenanda (litteras maiusculas et minusculas, signa citationis, lineas textus ex PDF exscripti coniungendas) admittunt, cum exemplis pro LaTeX, lingua Latina et Hispanica et pro BibTeX ex DOI petendo; abbreviationes etiam ex espanso importari possunt. Abbreviationes per nomina sua, per verba descriptionum et per litteras ordine scriptas, aliis interpositis, inveniuntur (<code>mcrns</code> invenit <code>macrons</code>), et fenestra eas per greges ostendere potest. Signa emoji quoque per nomina sua, Anglice vel Hispanice scripta, invenit (<code>emoji star</code>). Fenestra preterea propriam memorie transcriptorie historiam servat, cum textibus et imaginibus: singula figi, emendari, nota augeri, queri et plura simul inseri possunt, verba arcana autem, que in programmatis a te exclusis exscribuntur, et magna exscripta numquam servantur; in Plasma locum Klipper tenere potest, cum Meta+V. Usque ad editionem tertiam krunner-abbr appellabatur. Lingua Python scriptum est, et Python 3.14 aut recentiorem cum dbus-python et PyGObject requirit, et PyQt6 vel PySide6 pro fenestra; ut fasciculus Fedore (in Copr), ut AppImage vel Flatpak, vel ex fontibus instituitur.</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> In GitHub vide</a></p>
  </li>
</ul>

<h2 class="project-group">Lexica</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">Victionarium ex terminali vel ex mensa</p>
    <p class="project-role">v1.19 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr> · <abbr title="in terminali totum quadrum occupans">TUI</abbr> · <abbr title="in fenestra">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Verba in <a href="https://en.wiktionary.org">Victionario</a> Anglico sine navigatro querit et totum articulum ostendit: etymologiam, pronuntiationem, tabulas flexionum, testimonia et translationes, in linguis quas elegeris.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk in KRunner: scribe <code>wk</code> et verbum.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.5 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>Parvum programma pro Android, quo Victionarium in telephono legitur, linguis quas mavis primo loco positis.</p>
    </div>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-wk</b> interfacies est lingua Python scripta ad voces in <a href="https://en.wiktionary.org">Victionario Anglico</a> inquirendas sine navigatro. Tribus modis prebetur, ut instrumentum linee mandatorum, ut interfacies terminalis totum quadrum occupans et ut fenestra mense, que omnia eundem codicem habent. Articulum integrum ostendit, non tantum definitiones: etymologiam, pronuntiationem, exempla et citationes, notas de usu, tabulas flexionum, synonyma, vocabula derivata et cognata, descendentia et translationes, omnium linguarum pagine vel earum tantum quas elegeris (solius Latine, verbi gratia, vel Latine et Hispanice). Titulos quoque paginarum inquirit et JSON ordinatum aliis programmatibus reddit. Nichil aliud quam Python 3.15 aut recentiorem cum bibliotheca eius ordinaria requirit (et Tkinter pro fenestra), et prebetur etiam AppImage per se constans pro Linux.</p>
    <p><b>krunner-py-wk</b> <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> in <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, in KDE Plasma 6, transfert: scribe <code>wk</code> et vocem, et articuli eius ex Victionario apparent, singuli pro singulis partibus orationis in singulis linguis, cum linea lemmatis et primis definitionibus. Lingue in ipsa inquisitione eliguntur (<code>wk rosa @la</code> pro sola Latina), locutiones plurium vocum admittuntur, et vox sine pagina titulos similes suggerit. Clavis Enter articulum in fenestra py-wk aperit; alie actiones articulum integrum exscribunt aut in Victionario aperiunt. Inquisitiones expectant donec scribere cesses et in filo separato currunt, ita ut KRunner numquam hereat; inventa recentia in memoria servantur. Parva fenestra optionum prefixum, linguas et numerum inventorum ac definitionum statuit. Lingua Python scriptum est, et Python 3.14 aut recentiorem, py-wk et nexus D-Bus pro Python requirit.</p>
    <p><b>wk: Wiktionary Reader</b> parvum programma est pro Android ad <a href="https://en.wiktionary.org">Victionarium Anglicum</a> legendum, quasi <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> in telephono. Scribe vocem cuiuslibet lingue, Victionario dum scribis voces suggerente, et programma articulum integrum ostendit, formis situs ad telephonum accommodatis: tabule latiores in suo quadro in transversum moventur, tituli sectionum tactu aperiuntur et clauduntur, et series in summo linguas pagine enumerat, primo loco quas prefers, ceteras occultas sed uno tactu paratas. Nexus ad alios articulos in ipso programmate aperiuntur, in lingua debita, ceteri in navigatro. Ex quolibet programmate vox inquiri potest: elige eam et preme <i>Look up in Wiktionary</i>, vel textum cum wk communica. Pagine per hebdomadam servantur, ita ut vox iam visa statim aperiatur, et programma modum clarum vel obscurum systematis sequitur. Interfacies Anglice et Hispanice loquitur. Lingua Kotlin scriptum est, solis instrumentis ipsius Android, nulla alia bibliotheca adhibita (fasciculus APK editionis circiter 80 KB occupat), et Android 10 aut recentiorem requirit.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Mensa Linux</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Documenta in KDE Plasma celeriter inspicere</p>
    <p class="project-role">v1.2.0 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Elige documentum in Dolphin, preme clavem spatii, et prospectus apparet: imagines, PDF, libri EPUB, Markdown, codex, soni, pellicule, tabule calculatorie et documenta officii. Furca est retractata programmatis Mustaphe Alioglou.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>QuickView</b> furca est retractata <a href="https://github.com/MustaphaAlioglou/QuickView">programmatis QuickView Mustaphe Alioglou</a>, instrumenti ad documenta celeriter inspicienda in KDE Plasma 6, more Quick Look in macOS: elige documentum in Dolphin, preme clavem spatii, et tabula fluitans cum prospectu apparet; sagitte per directorium discurrunt vel per documenta simul electa transeunt. Imagines ostendit, PDF (cum inquisitione et indice laterali), libros EPUB in paginas compositos, Markdown redditum, codicem fontium cum syntaxi coloribus distincta, HTML, sonos et pelliculas, contenta archivorum compressorum, tabulas calculatorias in suis cancellis, et documenta officii per LibreOffice in paginas composita. PDF et documenta textus Word vel ODF commentaria sua ostendunt. Demon semper presens efficit ut tabula intra viginti fere millesimas secundi appareat, et quilibet analysator in carcere bubblewrap currit, sine accessu ad rete vel ad systema documentorum. Furca subsidium pro LibreOffice ex Flathub addit, vitium corrigit quo tabula herere poterat, demonem in modulos minores dividit et institutorem tutiorem reddit. Lingua Python cum PySide6 scriptum est, et Python 3.15 aut recentiorem et bubblewrap requirit.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Cursores mobiles Windows pro KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Cursores mobiles Windows, ut dinosaurus ambulans veterum specierum Windows, in cursores mobiles pro KDE Plasma convertit, et eos in exemplaria specierum cursorum (themes) quas habes inserit.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-ani2xcursor</b> cursores mobiles Windows (<code>.ani</code>) in cursores mobiles pro Linux convertit, in formis quas KDE Plasma legit. Ab uno cursore incepit, dinosauro ambulante veterum specierum Windows, sed quolibet <code>.ani</code> utitur. Pro singulis cursoribus et singulis speciebus cursorum quas invenit (Breeze, Capitaine Cursors, macOS Monterey vel quavis alia) exemplar speciei facit, nomine cursoris appellatum («Breeze Dark-dinosaur»), in quo cursor exspectandi et cursor programmatis quod incipit in cursorem mobilem mutantur; cursor etiam proprium cursorem progressus (progress) secum ferre potest. Species originales non tanguntur. Cursor ut documentum Xcursor scribitur, in tribus magnitudinibus quibus Breeze utitur, et ut cursores SVG Plasma 6 qui ad quamvis magnitudinem aptantur, si species eos habet; imagines (frames), earum tempora et punctum activum (hotspot) ex <code>.ani</code>, vetere vel novo, sumuntur, et pictura ex punctis facta (pixel art) ad quamvis magnitudinem nitida manet. Species novas pro Plasma instituere et rursus removere potest, nulla directoria tangens nisi que ipsum fecit. Nullum <code>.ani</code> secum fert, quia iura plerorumque veterum penes Microsoft sunt. Lingua Python scriptum est, sola bibliotheca communi adhibita, Python 3.14 aut recentiorem requirit, et ut fasciculus RPM Fedore vel ex fontibus instituitur.</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">Epistulas ingratas in corbem quisquiliarum mittere, regulis propriis</p>
    <p class="project-role">v0.2.3 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Epistulas ingratas ex capsa epistularum (mailbox) Microsoft 365 (Outlook) vel ex quavis capsa IMAP in corbem quisquiliarum (trash) movet, secundum regulas quas ipse scribis. Capsulam epistularum ingratarum (junk folder) quoque inspicit, et quicquid facit revocari potest.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-antispam</b> epistulas ingratas in corbem quisquiliarum (trash) movet, secundum regulas proprias. In capsa epistularum Microsoft 365 (Outlook), per Microsoft Graph, vel in quavis capsa IMAP (Gmail, Fastmail, Proton Mail Bridge, servitor proprius alicuius universitatis, quem server vocant) operatur, et capsulam epistularum ingratarum (junk folder) preter capsam epistularum acceptarum (Inbox) inspicit, ita ut ea quoque capiat que filtrum servitoris iam seposuit: in Microsoft 365 enim epistule mittentium prohibitorum in Junk Email tantum transferuntur, nec regule capse acceptarum ibi valent. Plures capsas simul curare potest, singulas cum ratione sua (account), eisdem regulis. Regule in uno documento textus servantur et inscriptionem, dominium vel nomen mittentis, titulum (per expressionem regularem), recipientes vel quodlibet caput (header) agnoscunt, singula vel coniuncta; alie regule epistulas tuentur (<code>allow:</code>) vel ex capsula ingratarum educunt (<code>keep:</code>). Queque epistula ut lecta notatur antequam in corbem mittitur, omnis actio cum regula sua in historia scribitur, et <code>antispam restore</code> eam revocat. Potest etiam nomen tuum delere ex indicibus eorum mittentium prohibitorum qui abdicationem uno ictu (one-click unsubscribe) prebent, mittentes quorum epistulas numquam legis ostendere et quotiens queque regula agat, et summarium hebdomadale in mensam mittere; horologium systemd (timer) id cotidie exsequitur. Lingua Python scriptum est, sola bibliotheca communi adhibita, Linux et Python 3.14 aut recentiorem requirit, et ut fasciculus RPM Fedore vel ex fontibus instituitur.</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">Claviaturam ad tempus claudere, ut purgetur</p>
    <p class="project-role">v0.2.1 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Omnes claviaturas ad tempus claudit, cum magna numeratione retrograda, ut purgari possint; mus et tabula tactilis (touchpad) operari pergunt, in Wayland et in X11.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-lockkeyboard</b> parva fenestra est que claviaturam ad tempus claudit, ut purgari possit. Dum tempus currit (triginta secunda, nisi aliud eligitur), nulla clavis ad mensam vel ad ullum programma pervenit, et fenestra magnam numerationem retrogradam ostendit cum duabus bullis: +30 s aliud spatium temporis addit, et Unlock now claviaturam statim reddit, non aliter quam si fenestra clauditur. Claviaturas per <code>EVIOCGRAB</code> nuclei (kernel) capit, ita ut in Wayland et in X11 eodem modo operetur, et veras tantum claviaturas capit: mures, tabule tactiles (touchpads), trackpoints, tabule scriptorie (tablets) et quadra tactilia (touch screens) numquam clauduntur, et <code>--list</code> ostendit que clauderentur. Solus adiutor parvus (helper), sola bibliotheca communi adhibita, cum iuribus radicis (root) currit; cum regula polkit institutus, sine verbo arcano claudit, et claviaturam reddit simul ac fenestra clauditur vel perit, vel termino suo adveniente, ita ut claviatura numquam per errorem clausa maneat. Interfacies Anglice et Hispanice loquitur. Lingua Python cum Tkinter scriptum est, Linux et Python 3.14 aut recentiorem requirit, et ut fasciculus Fedore (in Copr), ut wheel vel ex fontibus instituitur.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Musica</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">Musicam tardius vel celerius reddere, altitudine soni non mutata</p>
    <p class="project-role">v2.3.0 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Musicam tardius vel celerius reddit, altitudine soni non mutata, ut opus exerceatur et auribus discatur. Partes iterat, notam loci invenit, ante sonum numerat, sonum pellicularum YouTube aperit (etiam ex Firefox, per extensionem propriam), et formam pro Android habet que eadem documenta aperit.</p>
    <p><a class="button button-primary" href="{{ "/la/programmata/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Plura de eo</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">Instrumentum accuratum ad chordas temperandas, cum acu et stroboscopio</p>
    <p class="project-role">v0.7.0 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · <abbr title="in terminali totum quadrum occupans">TUI</abbr> · <abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>Instrumentum ad citharam, citharam gravem, contrabassum et violinam temperandam, vel chromaticum, cum acu et stroboscopio. Sonum fundamentalem ex omnibus sonis harmonicis invenit, ita ut etiam chordam gravem per parvum microphonum auditam recte legat.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-tuner</b> instrumentum est ad citharam, citharam gravem, contrabassum et violinam temperandam, cum modo chromatico pro quolibet alio instrumento. Acum ostendit, cuius pars viridis chordam recte temperatam significat, vel stroboscopium trium fasciarum, vel utrumque; et in fenestra currit, in terminali totum quadrum occupans, vel ut una linea in linea mandatorum. Sonum fundamentalem ex omnibus sonis harmonicis chorde invenit, ratione habita inharmonicitatis eorum, ita ut chordam gravem recte legat etiam cum parvum microphonum fundamentalem eius vix capiat; in chorda stabili quod legitur intra decimam fere partem centesime manet, etiam aliquo strepitu admixto. Temperationes usitatas et alias novit (Drop D, DADGAD et apertas, temperationes cithare gravis quinque et sex chordarum, temperationem qua contrabassus solus canens utitur, duas violine scordaturas), temperationes quas quis sibi finxerit admittit, et cum chorda proxima vel cum ea quam quis figit comparat. La quod pro norma sumitur a 380 ad 480 Hz per decimas partes hertzii procedit, et note Anglice, Latine (Do Re Mi) vel Germanice (cum H et B) nominari possunt. Etiam in recitatione WAV singulas notas metitur, et diapason (tuning fork) sonare facit, notam que durat donec sistatur. Interfacies Anglice et Hispanice loquitur; lingua Python cum PySide6, NumPy et sounddevice scriptum est, et ut AppImage, ut fasciculus Fedore (etiam in Copr), ut wheel, vel ex fontibus cum Python 3.14 aut recentiore prebetur.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">Metronomum cum accentibus, subdivisionibus et tempore pulsando indicato</p>
    <p class="project-role">v0.1.3 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · <abbr title="in terminali totum quadrum occupans">TUI</abbr> · <abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>Metronomum cum accentibus, subdivisionibus, septem sonis et tempore pulsando indicato. Quisque sonitus in ipsum punctum suum (sample) cadit, et imago mobilis ictum ostendit.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome pro Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>Idem metronomum in telephono; sonare pergit etiam quadro extincto.</p>
    </div>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-metronome</b> metronomum est quod in fenestra currit, in terminali totum quadrum occupans, vel ut una linea in linea mandatorum. Tempus a 20 ad 300 ictus singulis minutis (BPM) procedit, et per regulam mobilem vel per claves statuitur, vel aliquotiens cum ictu pulsando; iuxta id nomen eius Italicum (Largo, Andante, Allegro…) ostenditur. Mensura ab uno ad sedecim ictus habet, primo accentu notato vel non, et ictus in duas, tres vel quattuor partes dividi potest, cum sonitu proprio leniore. Septem sonos habet (lignum (Wood), lignum cavum (Woodblock), tintinnabulum pecorum (Cowbell), bacilla (Claves), cymbala (Hi-hat), sonus acutus (Beep), crepitus (Click)) et augmentum soni (Boost), ut iuxta instrumentum validum audiatur. Quisque sonitus in ipsum punctum suum (sample) cadit, ita ut nullus error rotundationis quolibet tempore cumuletur, et ictus tunc ostenditur cum auditur, mora tabule sonorum (sound card) ratione habita; quelibet mutatio a sonitu sequenti auditur, nulla interruptione facta. Cum singulis ictibus imago mobilis apparet: pendulum, pila resiliens, signum transcurrens, anulus qui per mensuram impletur, fulgor, vel figura qua rector chori tempus manu designat. Strepitus tenuissimus inter sonitus efficit ne auricularia Bluetooth obmutescant, et sonitus etiam in documentum WAV scribi possunt. Interfacies Anglice et Hispanice loquitur; lingua Python cum PySide6, NumPy et sounddevice scriptum est, et ut AppImage, ut fasciculus Fedore (etiam in Copr), ut fasciculus Debian, ut wheel, vel ex fontibus cum Python 3.14 aut recentiore prebetur.</p>
    <p><b>py-metronome pro Android</b> est forma programmatis <a href="#py-metronome">py-metronome</a> pro Android: eidem sonitus, lingua Kotlin denuo scripti, et eedem optiones. Quisque sonitus in ipsum punctum suum (sample) soni qui ad megaphonum mittitur ponitur, nec horologio regitur quod telephonum sero excitare possit, ita ut tempus nulla celeritate a 20 ad 300 ictus singulis minutis (BPM) aberret; et ictus tunc ostenditur cum ex megaphono exit, etiam per auricularia Bluetooth, que sonum parva parte secunde morantur. Tempus per − et +, per regulam mobilem, scribendo vel cum ictu pulsando statuitur (media ultimorum pulsuum sumitur, ita ut unus pulsus inequalis id non moveat). Mensura ab uno ad sedecim ictus habet, primo accentu notato vel non; ictus in duas, tres vel quattuor partes dividi potest; septem sonos programmatis mense impositi habet, augmentum soni (Boost), et unam imaginem mobilem: pendulum metronomi mechanici, pilam resilientem, signum transcurrens, anulum qui per mensuram impletur, fulgorem, vel figuram qua rector chori tempus manu designat. Quadro obscurato vel programmate relicto sonare pergit, cum nuntio qui tempus ostendit et bullam habet qua sistitur, et cessat cum auricularia disiunguntur; claviatura adhibita, claves eedem sunt ac in programmate mense imposito. Solam licentiam petit illum nuntium ostendendi, nec interreti utitur. Android 10 aut recentiorem requirit; fasciculus APK obsignatus inter editiones invenitur, et programma etiam per Obtainium vel ex meo <a href="https://nivaca.codeberg.page/fdroid/">repositorio F-Droid</a> institui et renovari potest.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">TEI, XML et LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">TEI-XML secundum Schematron ex terminali probare</p>
    <p class="project-role">v2.9 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Documenta TEI-XML secundum regulas Schematron alicuius ODD probat et omnia peccata refert, non sola centum prima. Relatio eius in forma JSON duo additamenta editorum que sequuntur alit.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-schematron</b> scriptum est lingua Python, quod documenta TEI-XML secundum regulas Schematron in ODD inclusas probat (vel in documento <code>.sch</code> iam extracto, vel ex schemate RelaxNG ab ODD genito collectas, que sunt regule quas Jing negligit), easque per Saxon exsequitur. Non sicut oXygen, quod post centum errores tacite cessat, omnia peccata refert, cum numero pro singulis regulis et, si petitur, numero linee et <code>xml:id</code> uniuscuiusque elementi peccantis, et dicit quot omiserit cum index certo numero terminatur. Si qua peccata sunt, codicem exitus a 0 diversum reddit, ita ut in Makefile vel in hamo pre-commit adhiberi possit. Python 3.15 aut recentiorem, <code>saxonche</code> et <code>lxml</code> requirit.</p>
    <p>Schema etiam per se invenit ex declarationibus <code>&lt;?xml-model?&gt;</code> documenti, et scriptum aliud quod ei adiungitur, <code>py-schematron-all.sh</code>, structuram secundum RelaxNG per jing insuper probat et unam de utraque probatione sententiam reddit. Relatio quam py-schematron in forma JSON reddit duo additamenta editorum infra descripta alit, quorum utrumque proprium repositorium habet: extensionem <a href="#schematron-validator">Schematron Validator</a> pro VS Code et [py-schematron.el](#py-schematron-el) pro Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">TEI-XML in VS Code dum scribis probare</p>
    <p class="project-role">v0.13.1 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron in VS Code: quodque peccatum dum scribis sublineatur et in tabula problematum (Problems) recensetur, una cum erroribus RelaxNG si jing institutum est.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>Schematron Validator</b> extensio est pro VS Code que <a href="#py-schematron">py-schematron</a> in editorem transfert. Documenta XML et TEI secundum regulas Schematron (ex <code>.sch</code>, ex ODD, vel ex schemate RelaxNG regulis instructo) probat dum scribis, cum aperiuntur et cum servantur, mutationibus nondum servatis comprehensis. Quodque peccatum in elemento peccante sublineatur et in tabula problematum recensetur, cum gravitate ex attributo <code>role</code> regule sumpta. Si schema RelaxNG est et <a href="https://relaxng.org/jclark/jing.html">jing</a> institutum, errores structure etiam adduntur, et XML male formatum ibi signatur ubi signum fractum apertum est. Schema ex declaratione <code>&lt;?xml-model?&gt;</code> documenti sumitur vel in optionibus statuitur; index in linea status ostendit utrum documentum mundum sit, et mandata te sinunt interpretem Python eligere aut schema, quod in fonte suo mutatum est, iterum depromere. Scriptum una cum extensione prebetur; extensio Python 3.15 aut recentiorem cum <code>saxonche</code> et <code>lxml</code> requirit, et mandatum ea instituit.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Ex Marketplace institue</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">TEI-XML in Emacs dum scribis probare, per Flycheck aut Flymake</p>
    <p class="project-role">v1.1.2 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron in Emacs, per Flycheck aut Flymake: peccata dum scribis sublineat, et in nxml-mode elementa et attributa ex schemate RelaxNG proponit.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-schematron.el</b> fasciculus est pro Emacs qui <a href="#py-schematron">py-schematron</a> in editorem transfert, per Flycheck, si institutum est, sin minus per Flymake, quod una cum ipso Emacs prebetur. Omne documentum apertum quod declarationem <code>&lt;?xml-model?&gt;</code> habet probat dum scribis, cum aperitur et cum servatur; mutationes nondum servate in exemplari temporario et privato probantur, ita ut in ipsum documentum nichil umquam scribatur. Quodque peccatum sublineatur, et nuntius eius ostenditur cum cursor in eo stat, una cum probatione que illud invenit (Schematron, RelaxNG, vel XML, si documentum male formatum est), et linea modi numeros peccatorum ostendit; mandatum quoddam relationem integram documenti verbis expressam reddit, singulis lineis cum documento coniunctis. Si schema RelaxNG est, structuram etiam per <a href="https://relaxng.org/jclark/jing.html">jing</a> probat et schema, per trang conversum, ipsi nxml-mode tradit, ut ea elementa et attributa proponantur que schema eo loco ubi cursor stat permittit. Quoniam regule schematis documenta legere et ex rete petere possunt, sola documenta probat que in <code>trusted-content</code>, id est in indice rerum quibus Emacs fidem habet, recensentur. Emacs 31 aut recentiorem requirit, et Python 3.15 aut recentiorem cum <code>saxonche</code> et <code>lxml</code>, que <code>M-x py-schematron-setup</code> instituit; jing et trang non sunt necessaria.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">Schemata RELAX NG ex ODD TEI facta, ex linea mandatorum</p>
    <p class="project-role">v1.4 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Schema RELAX NG alicuius ODD TEI ex linea mandatorum facit, easdem duas transformationes TEI exsequens quas oXygen, et dicit utrum schema re vera mutatum sit.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>ODD2RNG</b> ODD TEI in schema RELAX NG quod ei respondet convertit, oXygen non aperto. Easdem duas transformationes TEI Stylesheets, eisdem parametris, exsequitur quas exsequitur scenarium <i>TEI ODD to RELAX NG XML</i> ipsius oXygen, unde schema quod scribit idem est ac schema oXygen, excepto die generationis in commentario capitis (collatione in ODD incepti SMTrad facta). Nisi aliter iubetur, <code>out/NOMEN.rng</code> iuxta ODD scribit, sicut oXygen, nec schema vetus novo commutat nisi hoc iam perfecto, ne editor vel probator semiscriptum legat; ultima linea dicit utrum schema novum sit, an mutatum, an idem preter diem, id est utrum aliquid sit quod in git committere opere pretium sit. TEI Stylesheets et fons TEI (<code>p5subset.xml</code>) ex exemplari repositorii TEI vel ex eo quod in oXygen inest sumi possunt; loca eorum in documento optionum servantur, et programma instituendi mandatum in PATH ponit. Python 3.15 aut recentiorem cum <code>saxonche</code> requirit.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">Forme codicis Oxygen XML Editor in Emacs, et retro</p>
    <p class="project-role">v0.1.2 · <span class="project-tags"><abbr title="in linea mandatorum">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Formas codicis Oxygen XML Editor in formas Tempel pro Emacs convertit, et e contrario. Fasciculus pro Emacs qui una cum eo prebetur efficit ut forme converse sicut in Oxygen se gerant.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-oxytempel</b> formas codicis ex Oxygen XML Editor exportatas sumit et eas in formas <a href="https://github.com/minad/tempel">Tempel</a>, fasciculi formarum pro Emacs, scribit; e contrario quoque convertit, ex documentis Tempel in documentum quod Oxygen importare potest, ita ut forme in Emacs manu scripte etiam in Oxygen redire possint. Trecente novem forme quas Oxygen ipse prebet omittuntur, ut ille tantum convertantur quas quisque ipse fecit. Fasciculus pro Emacs qui una cum eo prebetur efficit ut forme converse sicut in Oxygen se gerant: textum selectum circumdant, <code>${id}</code> novum id dat, <code>${ask(...)}</code> in minibuffer interrogat, <code>${xpath_eval(...)}</code> in documento per Saxon computatur, cursor ibi consistit ubi <code>${caret}</code> erat, et forme que compendium clavium habent clavem propriam accipiunt. Python 3.14 aut recentiorem requirit et Emacs 29.1 aut recentiorem cum Tempel, et <code>saxonche</code> solum pro formis que XPath adhibent; ut fasciculus Fedore vel ex fontibus instituitur.</p>
    <p>Fasciculus pro Emacs, <code>oxytempel.el</code>, cum nxml-mode operatur: modus eius minor, <code>oxytempel-mode</code>, cum primo documento XML aperto incipit, non cum Emacs incipit, et formas conversas ad <code>tempel-path</code> ipsius Tempel addit, ita ut per <code>tempel-complete</code>, <code>tempel-expand</code> aut <code>tempel-insert</code> inserantur, sicut quelibet alia forma Tempel; ut textus circumdetur, prius seligitur. Compendia clavium Oxygen sub <code>C-c C-y</code> ponuntur (prefixum mutari potest). Forme que XPath adhibent computantur vocato <code>oxytempel.py</code>, quod fasciculus iuxta se invenit. Cum <a href="https://github.com/radian-software/straight.el">straight.el</a>, hec forma eum ex repositorio instituit, et Tempel una cum eo, nec aliud quicquam requirit:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">Delineationes SVG in codicem TikZ mundum pro LaTeX converse, et e contrario</p>
    <p class="project-role">v0.5.2 · <span class="project-tags"><abbr title="in fenestra">GUI</abbr> · <abbr title="in linea mandatorum">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Delineationes SVG in codicem TikZ convertit qui quasi manu scriptus videtur: rectangula, circuli, arcus et nodi pro curvis Bézier, cum stilis nominatis. Etiam TikZ in SVG convertit, et fenestram habet que utramque delineationem iuxta ostendit.</p>
    <details>
      <summary>Plura lege</summary>
    <p><b>py-svg2tikz</b> picturas SVG in codicem TikZ pro LaTeX convertit, et codicem scribere conatur qualem homo manu scriberet, non acervum curvarum Bézier: rectangulum fit <code>rectangle</code>, circulus <code>circle</code>, arcus <code>arc</code>, textus <code>\node</code>, etiam cum SVG ea ut simplices tractus (paths) depingit (sicut Inkscape circulos), et optiones que iterantur in stilos nominatos rediguntur, nomine classis CSS sue si quam habent. Impletiones, lineas, lineolas et opacitates ex attributis et ex foliis stilorum CSS legit, coloribus nomina sua xcolor vel CSS dat, gradus colorum in umbrationes PGF vertit, cuspides sagittarum in cuspides arrows.meta, resectiones (clip paths) in <code>scope</code> cum <code>\clip</code>, elementa sepius ostensa in <code>pic</code>, imagines in <code>\includegraphics</code>; textus ancoram, magnitudinem, familiam litterarum, litteras pingues et obliquas coloremque servat, signis specialibus LaTeX tutatis et <code>$...$</code> ut mathematica servato. Quinque gradus simplificationis codicem breviorem reddunt, parva picture differentia admissa, et <code>--check</code> effectum cum LuaLaTeX componit. E contrario etiam convertit: codex TikZ per LaTeX componitur et per dvisvgm ut SVG scribitur. Programma est linee mandatorum, cum fenestra (<code>py-svg2tikz-gui</code>) que SVG et eius TikZ iuxta ostendit, ad quamque optionem mutatam denuo convertit et SVG sequitur dum Inkscape id servat; manuale Anglicum et Hispanicum habet, et etiam ex Python adhiberi potest. Lingua Python sola bibliotheca normali scriptum est (fontTools tantum ut textus ut contorni depingatur, PySide6 pro fenestra), et ut fasciculus Fedore (in Copr), ut wheel, vel ex fontibus cum Python 3.14 aut recentiore prebetur.</p>
    </details>
  </li>
</ul>

## Alia programmata


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
