---
layout: page
ref: coding
title: Código
permalink: /es/programacion/
description: Programas, scripts y herramientas de programación de Nicolás Vaughan.
---

Escribo programas sobre todo en [Python](https://www.python.org/): herramientas de línea de comandos, programas de escritorio con PySide6 (Qt), complementos para KDE Plasma y algunas aplicaciones de Android en Kotlin. Casi todas esas aplicaciones las hago primero en Python, como prototipo, y solo después las paso a Kotlin para Android; por eso sus nombres empiezan por “py-” (py-scanner, py-tagger, py-record…), aunque la aplicación del teléfono esté escrita en Kotlin. Casi todos nacieron de mi propio trabajo con textos latinos, TEI-XML, documentos PDF y música. El código está en [GitHub](https://github.com/{{ site.github_username }}); los lenguajes y las herramientas con que trabajo tienen [una página aparte]({{ "/es/programacion/herramientas/" | relative_url }}).

<ul class="projects">
  <li class="project project-featured" id="py-words">
    <p class="feature-label">Proyecto principal</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-words">py-words: un diccionario latino con morfología</a></h2>
    <p class="project-role">v3.50 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · <abbr title="en la terminal, a pantalla completa">TUI</abbr> · <abbr title="en la línea de comandos">CLI</abbr> · Web · KRunner · Android</span> · <a href="https://github.com/{{ site.github_username }}/py-words">GitHub</a></p>
    <a class="project-shot" href="{{ "/es/programacion/py-words/" | relative_url }}"><img src="{{ "/images/py-words/gui_es.webp" | relative_url }}" alt="Más información sobre py-words: la ventana de py-words en modo oscuro, con las entradas de perspicio" loading="lazy"></a>
    <p><b>py-words</b> es un diccionario latín-inglés-latín y latín-español-latín escrito en Python. Partió de WORDS, de William Whitaker, pero el código y los datos se rediseñaron, y ahora incluye el diccionario inglés de Lewis y Short, los españoles de Echave-Sustaeta y De Miguel, y palabras raras y medievales del Wiktionary. Analiza palabras latinas flexionadas, y líneas enteras de latín, en sus formas y sus entradas de diccionario, con los significados en inglés o en español, y busca el latín de palabras inglesas o españolas. Funciona en una ventana, en la línea de comandos, en la terminal o en el navegador, y necesita Python 3.13 o posterior, con PySide6 para la ventana. Funciona también en KRunner, el lanzador de KDE Plasma, y como aplicación de Android, que lleva consigo el diccionario entero y no necesita conexión a internet.</p>
    <p><a class="button button-primary" href="{{ "/py-words/" | relative_url }}"><i class="fas fa-book-open" aria-hidden="true"></i> Pruébelo en el navegador</a>
      <a class="button" href="https://nivaca.pythonanywhere.com/"><i class="fas fa-server" aria-hidden="true"></i> Sitio espejo</a>
      <a class="button" href="{{ "/es/programacion/py-words/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Más información</a></p>
  </li>

  <li class="project project-featured" id="py-pdftools">
    <p class="feature-label">Proyecto principal</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-pdftools">py-pdftools: anotar, censurar, foliar e imponer documentos PDF, y leerlos con OCR, en un solo programa</a></h2>
    <p class="project-role">v1.65.3 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · <abbr title="en la línea de comandos">CLI</abbr> · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></p>
    <a class="project-shot" href="{{ "/es/programacion/py-pdftools/" | relative_url }}"><img src="{{ "/images/py-pdftools/annotate_es.webp" | relative_url }}" alt="Más información sobre py-pdftools: py-pdftools en el modo Anotar" loading="lazy"></a>
    <p><b>py-pdftools</b> edita documentos PDF: los anota y los censura; cambia sus etiquetas de página, encabezados, pies de página, marcas de agua y el orden de sus páginas; los impone para imprimirlos, lee con tesseract el texto de sus páginas escaneadas y cambia el texto y las imágenes de las páginas mismas. Reúne en una sola ventana y una sola línea de comandos siete programas que escribí antes que él (py-annotate, py-redact, py-foliation, py-imposition, py-pdfocr, pdf-word-finder y pdf2iso), y les añade formularios, firmas digitales, contraseñas, marcadores, y la combinación, división y exportación de documentos. Desde la versión 1.43.0 abre también PDF de la web, y una extensión de Firefox, “Abrir en py-pdftools”, le manda un enlace a un PDF o el PDF que muestra una pestaña. Está en inglés y en español, y está escrito en Python con PyMuPDF, pikepdf, reportlab y PySide6; se instala como AppImage para Linux, como paquete de Fedora o de Debian, con un instalador para Linux o, con Python 3.14 o posterior, desde el código fuente, con el que también puede construirse un Flatpak.</p>
    <p><a class="button button-primary" href="{{ "/es/programacion/py-pdftools/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Más información</a></p>
  </li>

  <li class="project project-featured" id="py-abbr">
    <p class="feature-label">Proyecto principal</p>
    <h2><a href="https://github.com/{{ site.github_username }}/py-abbr">py-abbr: un expansor de abreviaturas y un historial del portapapeles para Linux</a></h2>
    <p class="project-role">v4.13.0 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · KRunner</span> · <a href="https://github.com/{{ site.github_username }}/py-abbr">GitHub</a></p>
    <a class="project-shot" href="https://github.com/{{ site.github_username }}/py-abbr"><img src="{{ "/images/py-abbr/main_es.webp" | relative_url }}" alt="py-abbr en GitHub: la ventana de py-abbr en modo oscuro, con las abreviaturas halladas al buscar “today”" loading="lazy"></a>
    <p><b>py-abbr</b> expande abreviaturas en Linux: se escribe <code>isod</code>, se pulsa Intro, y la fecha de hoy queda en el portapapeles o, con <code>|paste</code>, se pega en la ventana donde se estaba trabajando. Funciona en una pequeña ventana de búsqueda propia, que se abre con un atajo global en Plasma, GNOME u otros escritorios, y en <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, el lanzador de KDE Plasma 6, tras una palabra clave (<code>ex isod</code>); las dos usan las mismas abreviaturas. Estas están en un solo archivo TOML, que se edita a mano o en una ventana de configuración, y admiten fechas en cualquier formato e idioma, el contenido del portapapeles, pequeños formularios que piden datos, comandos de shell y filtros encadenables (mayúsculas y minúsculas, comillas, unir las líneas del texto copiado de un PDF), con ejemplos para LaTeX, latín y español y para obtener el BibTeX de un DOI; también pueden importarse abreviaturas de espanso. Las abreviaturas se encuentran por su nombre, por palabras de su descripción y por letras escritas en orden con otras en medio (<code>mcrns</code> encuentra <code>macrons</code>), y la ventana puede mostrarlas por grupos. También encuentra emojis por su nombre, en inglés o en español (<code>emoji estrella</code>). La ventana guarda además su propio historial del portapapeles, con textos e imágenes: las entradas pueden fijarse, editarse, llevar una nota, buscarse y pegarse varias a la vez, y nunca se guardan las contraseñas, lo que se copie en los programas excluidos ni las copias grandes; en Plasma puede ocupar el lugar de Klipper, con Meta+V. Hasta la versión 3 se llamó krunner-abbr. Está escrito en Python y necesita Python 3.14 o posterior con dbus-python y PyGObject, y PyQt6 o PySide6 para la ventana; se instala como paquete de Fedora (en Copr) o como AppImage, o desde el código fuente, con el que también puede construirse un Flatpak.</p>
    <p><a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-abbr"><i class="fab fa-github" aria-hidden="true"></i> Véalo en GitHub</a></p>
  </li>
</ul>

<h2 class="project-group">Diccionarios</h2>

<ul class="projects project-grid">
  <li class="project" id="py-wk">
    <h3><a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a></h3>
    <p class="project-tagline">El Wiktionary desde la terminal o el escritorio</p>
    <p class="project-role">v1.21 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr> · <abbr title="en la terminal, a pantalla completa">TUI</abbr> · <abbr title="en una ventana">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-wk">GitHub</a></p>
    <p>Busca palabras en el <a href="https://en.wiktionary.org">Wiktionary</a> inglés sin abrir el navegador y muestra la entrada entera: etimología, pronunciación, tablas de flexión, citas y traducciones, en las lenguas que usted elija.</p>
    <div class="project-companion" id="krunner-py-wk">
      <h4><a href="https://github.com/{{ site.github_username }}/krunner-py-wk">krunner-py-wk</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-py-wk">GitHub</a></p>
      <p>py-wk en KRunner: escriba <code>wk</code> y una palabra.</p>
    </div>
    <div class="project-companion" id="wk">
      <h4><a href="https://github.com/{{ site.github_username }}/wk-android">wk: Wiktionary Reader</a></h4>
      <p class="project-role">v1.6 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/wk-android">GitHub</a></p>
      <p>Una pequeña aplicación de Android para leer el Wiktionary en el teléfono, que muestra primero las lenguas que usted prefiera.</p>
    </div>
    <details>
      <summary>Leer más</summary>
    <p><b>py-wk</b> es una interfaz en Python para consultar palabras en el <a href="https://en.wiktionary.org">Wiktionary inglés</a> sin abrir el navegador. Viene como herramienta de línea de comandos, como interfaz de terminal a pantalla completa y como ventana de escritorio, y las tres comparten el mismo código. Muestra la entrada completa, no solo las definiciones: etimología, pronunciación, ejemplos y citas, notas de uso, tablas de flexión, sinónimos, términos derivados y relacionados, descendientes y traducciones, de todas las lenguas de la página o solo de las que uno elija (solo latín, por ejemplo, o latín y español). También busca en los títulos de las páginas y produce JSON estructurado para otros programas. Una palabra escrita sin tildes trae también las entradas de la misma palabra con ellas (<code>apostrofo</code> muestra el español <i>apóstrofo</i> y el italiano <i>apostrofò</i>). Solo necesita Python 3.15 o posterior y su biblioteca estándar (más Tkinter para la ventana), y hay además una AppImage autónoma para Linux.</p>
    <p><b>krunner-py-wk</b> lleva <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a> a <a href="https://userbase.kde.org/Plasma/Krunner">KRunner</a>, en KDE Plasma 6: al escribir <code>wk</code> y una palabra aparecen sus entradas del Wiktionary, una por cada categoría gramatical en cada lengua, con la línea del lema y las primeras definiciones. Las lenguas se eligen en la propia consulta (<code>wk rosa @la</code> para solo latín), funcionan las expresiones de varias palabras, y una palabra sin página sugiere títulos parecidos. Enter abre la entrada en la ventana de py-wk, y otras acciones copian la entrada completa o la abren en el Wiktionary. Las búsquedas esperan a que uno deje de escribir y corren en un hilo aparte, de modo que KRunner nunca se cuelga; los resultados recientes quedan en caché. Una pequeña ventana de configuración fija el prefijo, las lenguas y el número de resultados y de definiciones. Está escrito en Python y necesita Python 3.14 o posterior, py-wk y la biblioteca de D-Bus para Python, y se instala como paquete de Fedora (en Copr, con el de py-wk) o desde el código fuente.</p>
    <p><b>wk: Wiktionary Reader</b> es una pequeña aplicación para leer el <a href="https://en.wiktionary.org">Wiktionary inglés</a> en Android, hermana de <a href="https://github.com/{{ site.github_username }}/py-wk">py-wk</a>. Se escribe una palabra en cualquier lengua, con sugerencias del Wiktionary mientras se escribe, y la aplicación muestra la entrada completa, con los estilos del sitio adaptados al teléfono: las tablas anchas se desplazan horizontalmente dentro de su recuadro, los títulos de las secciones se abren y se cierran al tocarlos, y una barra arriba muestra las lenguas de la página, primero las preferidas y las demás ocultas, pero a un toque. Los enlaces a otras entradas se abren en la aplicación, en la lengua que corresponde, y los demás, en el navegador. Desde cualquier aplicación puede consultarse una palabra: se la selecciona y se elige <i>Buscar en Wiktionary</i>, o se comparte un texto con wk. Las páginas se guardan una semana, así que una palabra ya vista se abre al instante, y la aplicación sigue el modo claro u oscuro del sistema. La interfaz está en inglés y en español. Está escrita en Kotlin, solo con el marco de Android y sin otras bibliotecas (el APK final pesa unos 80 KB), y necesita Android 10 o posterior.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">El escritorio de Linux</h2>

<ul class="projects project-grid">
  <li class="project" id="quickview">
    <h3><a href="https://github.com/{{ site.github_username }}/QuickView">QuickView</a></h3>
    <p class="project-tagline">Vista rápida de archivos para KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags">KDE Plasma</span> · <a href="https://github.com/{{ site.github_username }}/QuickView">GitHub</a></p>
    <p>Pulse la barra espaciadora sobre un archivo en Dolphin y aparece una vista previa: imágenes, PDF, libros EPUB, Markdown, código, audio, video, hojas de cálculo, documentos de oficina y fuentes tipográficas. Es una bifurcación reelaborada del programa de Mustapha Alioglou.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>QuickView</b> es una bifurcación reelaborada del <a href="https://github.com/MustaphaAlioglou/QuickView">QuickView de Mustapha Alioglou</a>, un visor de vista rápida para KDE Plasma 6, al estilo de Quick Look en macOS: se selecciona un archivo en Dolphin, se pulsa la barra espaciadora y aparece un panel flotante con la vista previa; las flechas recorren la carpeta o pasan por los archivos de una selección múltiple. Muestra imágenes, PDF (con búsqueda y una barra lateral con el índice), libros EPUB compuestos en páginas, Markdown renderizado, código fuente con resaltado de sintaxis, HTML, audio y video, el contenido de archivos comprimidos, hojas de cálculo con su cuadrícula y documentos de oficina compuestos en páginas con LibreOffice. Una fuente tipográfica se abre como páginas de muestra, con su alfabeto, sus tamaños y una cuadrícula de sus glifos, y <b>More info…</b> muestra lo que dice del archivo una herramienta del sistema (pdfinfo, exiftool, ffprobe u otfinfo). Los PDF y los documentos de texto de Word u ODF muestran sus comentarios. Un demonio residente hace que el panel aparezca en unos 20 ms, y cada analizador corre en un entorno aislado de bubblewrap, sin acceso a la red ni al sistema de archivos. La bifurcación añade compatibilidad con el LibreOffice de Flathub, corrige un fallo que podía dejar el panel colgado, divide el demonio en módulos más pequeños y hace más seguro el instalador. Está escrito en Python con PySide6 y necesita Python 3.15 o posterior y bubblewrap.</p>
    </details>
  </li>

  <li class="project" id="py-ani2xcursor">
    <h3><a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">py-ani2xcursor</a></h3>
    <p class="project-tagline">Cursores animados de Windows para KDE Plasma</p>
    <p class="project-role">v1.3.1 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-ani2xcursor">GitHub</a></p>
    <p>Convierte cursores animados de Windows, como el dinosaurio que camina de los viejos temas de Windows, en cursores animados para KDE Plasma, y los pone en copias de los temas de punteros que usted tenga.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-ani2xcursor</b> convierte cursores animados de Windows (<code>.ani</code>) en cursores animados para Linux, en los formatos que lee KDE Plasma. Empezó con un solo cursor, el dinosaurio que camina de los viejos temas de Windows, pero sirve con cualquier <code>.ani</code>. Por cada cursor y cada tema de punteros que encuentre (Breeze, Capitaine Cursors, macOS Monterey o cualquier otro) hace una copia del tema, cuyo nombre termina con el del cursor (“Breeze Dark-dinosaur”), en la que el cursor de espera y el de un programa que está arrancando pasan a ser el animado; un cursor puede traer también su propio cursor de progreso. Los temas originales no se tocan. El cursor se escribe como archivo Xcursor, en los tres tamaños que usa Breeze, y como cursores SVG escalables de Plasma 6 cuando el tema los tiene; los cuadros, sus tiempos y el punto activo salen del <code>.ani</code>, viejo o nuevo, y el dibujo de píxeles se ve nítido a cualquier tamaño. Puede instalar los temas nuevos para Plasma y quitarlos de nuevo, sin tocar más carpetas que las que él mismo hizo. No trae ningún <code>.ani</code>, porque los derechos de casi todos los viejos son de Microsoft. Está escrito en Python, solo con la biblioteca estándar, necesita Python 3.14 o posterior y se instala como RPM de Fedora o desde el código fuente.</p>
    </details>
  </li>

  <li class="project" id="py-antispam">
    <h3><a href="https://github.com/{{ site.github_username }}/py-antispam">py-antispam</a></h3>
    <p class="project-tagline">El correo no deseado, a la papelera, con reglas propias</p>
    <p class="project-role">v0.2.4 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-antispam">GitHub</a></p>
    <p>Lleva a la papelera el correo no deseado de un buzón de Microsoft 365 (Outlook) o de cualquier buzón IMAP, según las reglas que usted escriba. Revisa también la carpeta de correo no deseado, y todo lo que hace puede deshacerse.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-antispam</b> lleva a la papelera el correo no deseado, según reglas propias. Trabaja sobre un buzón de Microsoft 365 (Outlook), por medio de Microsoft Graph, o sobre cualquier buzón IMAP (Gmail, Fastmail, Proton Mail Bridge, el servidor propio de una universidad), y revisa la carpeta de correo no deseado además de la Bandeja de entrada, de modo que también alcanza lo que el filtro de spam del servidor ya apartó: en Microsoft 365, el correo de los remitentes bloqueados solo va a Correo no deseado, y las reglas de la bandeja no se aplican allí. Puede atender varios buzones a la vez, cada uno con su cuenta y todos con las mismas reglas. Las reglas están en un solo archivo de texto y reconocen la dirección, el dominio o el nombre del remitente, el asunto (con una expresión regular), los destinatarios o cualquier encabezado, solos o combinados; otras reglas protegen el correo (<code>allow:</code>) o lo sacan del correo no deseado (<code>keep:</code>). Cada mensaje se marca como leído antes de ir a la papelera, cada acción queda en el historial con su regla, y <code>antispam restore</code> la deshace. También puede darse de baja de los remitentes bloqueados que ofrecen la baja de un clic, mostrar los remitentes que usted nunca lee y cuánto actúa cada regla, y mandar al escritorio un resumen semanal; un temporizador de systemd lo corre cada día. Está escrito en Python, solo con la biblioteca estándar, necesita Linux y Python 3.14 o posterior, y se instala como RPM de Fedora o desde el código fuente.</p>
    </details>
  </li>

  <li class="project" id="py-lockkeyboard">
    <h3><a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">py-lockkeyboard</a></h3>
    <p class="project-tagline">Bloquear el teclado un rato, para limpiarlo</p>
    <p class="project-role">v0.2.3 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-lockkeyboard">GitHub</a></p>
    <p>Bloquea todos los teclados un rato, con una cuenta regresiva grande, para poder limpiarlos; el ratón y el touchpad siguen andando, en Wayland y en X11.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-lockkeyboard</b> es una ventana pequeña que bloquea el teclado un rato, para poder limpiarlo. Mientras corre el tiempo (30 segundos, si no se elige otra cosa), ninguna tecla llega al escritorio ni a ningún programa, y la ventana muestra una cuenta regresiva grande con dos botones: +30 s suma otra vuelta de tiempo, y Desbloquear ya devuelve el teclado enseguida, igual que cerrar la ventana. Toma los teclados con <code>EVIOCGRAB</code>, del núcleo, así que funciona igual en Wayland y en X11, y solo toma teclados de verdad: ratones, touchpads, trackpoints, tabletas y pantallas táctiles nunca se bloquean, y <code>--list</code> muestra qué se bloquearía. Solo un pequeño ayudante, que no usa más que la biblioteca estándar, corre con los permisos de root; instalado con una regla de polkit, bloquea sin pedir contraseña, y devuelve el teclado en cuanto la ventana se cierra o muere, o al vencerse su propio plazo, de modo que el teclado no puede quedar bloqueado por error. La interfaz está en inglés y en español. Está escrito en Python con Tkinter, necesita Linux y Python 3.14 o posterior, y se instala como paquete de Fedora (en Copr), como wheel o desde el código fuente.</p>
    </details>
  </li>

  <li class="project" id="krunner-org-roam">
    <h3><a href="https://github.com/{{ site.github_username }}/krunner-org-roam">krunner-org-roam</a></h3>
    <p class="project-tagline">Sus notas de org-roam, buscadas desde KRunner</p>
    <p class="project-role">v1.1.1 · <span class="project-tags">KRunner</span> · <a href="https://github.com/{{ site.github_username }}/krunner-org-roam">GitHub</a></p>
    <p>Busca desde KRunner, en KDE Plasma 6, los encabezados de sus notas de org-roam y los abre en Emacs en ese encabezado; también puede empezar una nota nueva.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>krunner-org-roam</b> pone en KRunner, en KDE Plasma 6, los encabezados de sus notas de <a href="https://www.orgroam.com/">org-roam</a>: se escribe <code>org</code> y algunas palabras, y aparecen los encabezados que las contienen, con el título de su nota y sus etiquetas; <code>org rosa #latin</code> deja solo lo que tiene la etiqueta latin. La búsqueda pasa por alto las mayúsculas, las tildes y los apóstrofos, halla una palabra también en los encabezados de arriba o en el título de la nota, busca además en los alias y pone primero lo que coincide exactamente y las notas que usted abre más a menudo. Enter abre la nota en Emacs en ese encabezado, desplegado, en el Emacs que ya está abierto o en uno nuevo; otras acciones copian un enlace de Org al encabezado, y el último resultado, o <code>org !new</code> sin buscar, abre el buscador de nodos de org-roam en un marco nuevo de Emacs para crear una nota, con el título ya escrito. Toma la lista de notas de la base de datos de org-roam (o todos los archivos <code>.org</code> de la carpeta) y los encabezados de los archivos mismos, y solo vuelve a leer un archivo cuando ha cambiado; una pequeña aplicación de configuración, en Tk, tiene una búsqueda de prueba y el historial. Está escrito en Python, habla con KRunner por D-Bus, necesita Python 3.14 o posterior y se instala como paquete de Fedora (en Copr) o desde el código fuente.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Del papel al PDF</h2>

<ul class="projects project-grid">
  <li class="project" id="py-scanner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-scanner">py-scanner</a></h3>
    <p class="project-tagline">Páginas convertidas en PDF con la cámara del teléfono, sin cuenta</p>
    <p class="project-role">v1.4 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-scanner">GitHub</a></p>
    <p>Una aplicación de Android que convierte páginas en archivos PDF con la cámara del teléfono: encuentra la página, la endereza, la limpia y hace que su texto se pueda buscar, todo en el teléfono.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-scanner</b> convierte papel en archivos PDF con la cámara de un teléfono Android, y hace todo su trabajo en el teléfono, sin cuenta ni nube propia. Sobre la imagen de la cámara dibuja el contorno de la página, estabilizado de un cuadro a otro, y toma la foto por sí sola cuando la página está quieta, o con el disparador o las teclas de volumen; varias páginas forman un solo documento, y también pueden tomarse fotos de la galería. Una pequeña red neuronal, la de FairScan, distingue el papel de lo que lo rodea, con los bordes y contornos de OpenCV cuando la red no está segura, y las cuatro esquinas siempre pueden moverse a mano, con una lupa. Después la página se endereza con sus proporciones reales, se le quitan las sombras y el color de la luz, y sale en color, en gris o en blanco y negro, o en un modo para pizarras. Tesseract lee su texto en el teléfono y lo pone en el PDF como una capa invisible, de modo que se puede buscar y copiar: el inglés y el español vienen con la aplicación, y otros 121 idiomas se descargan cuando hacen falta. Tras las fotos, las páginas pueden verse una a una, tomarse de nuevo, recortarse, girarse o borrarse, y cambiarse de orden, incluso juntando el anverso y el reverso de hojas impresas por las dos caras; un borrado o un cambio de orden se puede deshacer. El PDF (pequeño, en las páginas en blanco y negro) o las imágenes JPEG se comparten con otras aplicaciones o se guardan en cualquier carpeta. La interfaz está en inglés y en español. Está escrita en Kotlin, necesita Android 10 o posterior en un teléfono ARM y usa internet solo para descargar un idioma; el APK firmado está en las versiones publicadas, y también se instala y se mantiene al día con Obtainium o desde mi <a href="https://nicolasvaughan.org/fdroid/">repositorio de F-Droid</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Llamadas</h2>

<ul class="projects project-grid">
  <li class="project" id="soundsource">
    <h3><a href="https://github.com/{{ site.github_username }}/soundsource">soundsource</a></h3>
    <p class="project-tagline">Llamadas de WhatsApp en auriculares Bluetooth, con el micrófono del propio teléfono</p>
    <p class="project-role">v0.2 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/soundsource">GitHub</a></p>
    <p>Una aplicación de Android que elige por separado el micrófono y la salida de las llamadas de WhatsApp: por ejemplo, el micrófono del propio teléfono con unos auriculares Bluetooth.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>soundsource</b> elige dónde se toma la voz de una llamada de WhatsApp y dónde se oye la llamada. En un Pixel 7a, mientras una llamada suena por el enlace de llamadas de Bluetooth, el teléfono graba con el micrófono de los auriculares, aunque se le pida otro a Android. Por eso la aplicación apaga el enlace de llamadas de los auriculares y manda el sonido de las llamadas de WhatsApp, y solo ese, a su enlace multimedia, mientras el micrófono del propio teléfono toma la voz; al apagarla, o si los auriculares se desconectan, deshace las dos cosas. También puede encenderse sola cada vez que se conectan los auriculares elegidos, aunque la aplicación esté cerrada. Mientras está encendida, las llamadas telefónicas normales no pasan por los auriculares. Necesita Android 16 o posterior y Shizuku, que le presta los permisos de <code>adb shell</code>, sin root. No graba nada ni usa internet. Se probó en un solo teléfono, un Pixel 7a con Android 17, con un solo par de auriculares, y usa funciones internas de Android, que una actualización puede cambiar. Está escrita en Kotlin; el APK firmado está en las versiones publicadas, y también se instala y se mantiene al día con Obtainium o desde mi <a href="https://nicolasvaughan.org/fdroid/">repositorio de F-Droid</a>.</p>
    </details>
  </li>
</ul>

<h2 class="project-group">Música</h2>

<p>Los programas de música y sonido tienen <a href="{{ "/es/programacion/audio/" | relative_url }}">una página propia</a>:</p>

<ul class="audio-list">
  <li><a href="{{ "/es/programacion/audio/" | relative_url }}#py-slowdown"><b>py-slowdown</b></a>: reproducir música más lenta o más rápida sin cambiarle la altura</li>
  <li><a href="{{ "/es/programacion/audio/" | relative_url }}#py-tuner"><b>py-tuner</b></a>: un afinador preciso para instrumentos de cuerda, con aguja y estroboscopio</li>
  <li><a href="{{ "/es/programacion/audio/" | relative_url }}#py-metronome"><b>py-metronome</b></a>: un metrónomo con acentos, subdivisiones y tempo marcado a golpes</li>
  <li><a href="{{ "/es/programacion/audio/" | relative_url }}#py-record"><b>py-record</b></a>: grabar música en Android tal como llega, sin efectos</li>
  <li><a href="{{ "/es/programacion/audio/" | relative_url }}#py-tagger"><b>py-tagger</b></a>: editar las etiquetas de los archivos de música en Android, nunca su sonido</li>
</ul>

<h2 class="project-group">TEI, XML y LaTeX</h2>

<ul class="projects project-grid">
  <li class="project" id="py-schematron">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron">py-schematron</a></h3>
    <p class="project-tagline">Validación Schematron de TEI-XML desde la terminal</p>
    <p class="project-role">v2.10 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-schematron">GitHub</a></p>
    <p>Valida documentos TEI-XML contra las reglas Schematron de un ODD e informa de todas las infracciones, no solo de las cien primeras. Su informe en JSON alimenta los dos complementos para editores que siguen.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-schematron</b> es un script de Python que valida documentos TEI-XML contra las reglas Schematron incluidas en un ODD (o en un <code>.sch</code> ya extraído, o recogidas de un esquema RelaxNG generado a partir de un ODD, que son las reglas que Jing ignora), y las ejecuta con Saxon. A diferencia de oXygen, que se detiene sin avisar al llegar a cien errores, informa de todas las infracciones, con el recuento por regla y, si se le pide, el número de línea y el <code>xml:id</code> de cada elemento infractor, y dice exactamente cuántas omitió cuando la lista tiene un tope. Devuelve un código de salida distinto de cero si hay infracciones, de modo que puede usarse en un Makefile o en un hook de pre-commit. Necesita Python 3.14 o posterior, <code>saxonche</code> y <code>lxml</code>.</p>
    <p>También encuentra por su cuenta el esquema a partir de las declaraciones <code>&lt;?xml-model?&gt;</code> del documento, y un script de shell que lo acompaña, <code>py-schematron-all.sh</code>, añade la validación estructural contra RelaxNG con jing y da un solo veredicto para las dos validaciones. Su informe en JSON alimenta los dos complementos para editores descritos más abajo, cada uno en su propio repositorio: la extensión <a href="#schematron-validator">Schematron Validator</a> para VS Code y <a href="#py-schematron-el">py-schematron.el</a> para Emacs.</p>
    </details>
  </li>

  <li class="project" id="schematron-validator">
    <h3><a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Schematron Validator</a></h3>
    <p class="project-tagline">Validación de TEI-XML mientras se escribe en VS Code</p>
    <p class="project-role">v0.14.0 · <span class="project-tags">VS Code</span> · <a href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron">Marketplace</a> · <a href="https://github.com/{{ site.github_username }}/py-schematron-vscode">GitHub</a></p>
    <p>py-schematron en VS Code: cada infracción se subraya mientras usted escribe y aparece en el panel Problems, junto con los errores de RelaxNG si jing está instalado.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>Schematron Validator</b> es una extensión de VS Code que lleva <a href="#py-schematron">py-schematron</a> al editor. Valida archivos XML y TEI contra reglas Schematron (de un <code>.sch</code>, de un ODD o de un esquema RelaxNG con reglas incluidas) mientras se escribe, al abrir y al guardar, incluidos los cambios sin guardar. Cada infracción queda subrayada en el elemento culpable y aparece en el panel Problems, con la gravedad que indica el <code>role</code> de la regla. Si el esquema es RelaxNG y <a href="https://relaxng.org/jclark/jing.html">jing</a> está instalado, se añaden también los errores estructurales, y el XML mal formado se señala donde se abrió la etiqueta rota. El esquema se toma de la declaración <code>&lt;?xml-model?&gt;</code> del documento o se fija en la configuración; un indicador en la barra de estado muestra si el archivo está limpio, y hay comandos para elegir el intérprete de Python o volver a descargar un esquema que cambió en su origen. El script viene incluido; la extensión necesita Python 3.14 o posterior con <code>saxonche</code> y <code>lxml</code>, y un comando los instala.</p>
    </details>
    <p><a class="button button-primary" href="https://marketplace.visualstudio.com/items?itemName=NicolasVaughan.validate-schematron"><i class="fas fa-download" aria-hidden="true"></i> Instalar desde el Marketplace</a></p>
  </li>

  <li class="project" id="py-schematron-el">
    <h3><a href="https://github.com/{{ site.github_username }}/py-schematron.el">py-schematron.el</a></h3>
    <p class="project-tagline">Validación de TEI-XML en Emacs mientras se escribe, con Flycheck o Flymake</p>
    <p class="project-role">v1.3.0 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-schematron.el">GitHub</a></p>
    <p>py-schematron en Emacs, con Flycheck o Flymake: subraya los problemas mientras usted escribe, y nxml-mode autocompleta según el esquema RelaxNG.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-schematron.el</b> es un paquete de Emacs que lleva <a href="#py-schematron">py-schematron</a> al editor, con Flycheck si está instalado o, si no, con Flymake, que viene con Emacs. Valida mientras se escribe, al abrir y al guardar, todo buffer que tenga una declaración <code>&lt;?xml-model?&gt;</code>; los cambios sin guardar se validan en una copia temporal privada, así que el archivo en disco nunca se modifica. Cada problema queda subrayado, con su mensaje cuando el cursor está encima y la capa que lo detectó (Schematron, RelaxNG o, si el documento está mal formado, XML), y la línea de modo muestra los recuentos; un comando muestra el informe completo del archivo, en texto, con cada línea enlazada al documento. Si el esquema es RelaxNG, valida también la estructura con <a href="https://relaxng.org/jclark/jing.html">jing</a> y le pasa el esquema, convertido con trang, a nxml-mode, para que el autocompletado ofrezca los elementos y atributos que el esquema admite en la posición del cursor. Como las reglas de un esquema pueden leer archivos y acceder a URL, solo valida los documentos que figuran en <code>trusted-content</code>, la lista de contenido de confianza de Emacs. Necesita Emacs 31 o posterior y Python 3.14 o posterior con <code>saxonche</code> y <code>lxml</code>, que instala <code>M-x py-schematron-setup</code>; jing y trang son opcionales.</p>
    </details>
  </li>

  <li class="project" id="odd2rng">
    <h3><a href="https://github.com/{{ site.github_username }}/ODD2RNG">ODD2RNG</a></h3>
    <p class="project-tagline">Esquemas RELAX NG a partir de ODD de TEI, desde la línea de comandos</p>
    <p class="project-role">v1.6 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/ODD2RNG">GitHub</a></p>
    <p>Genera desde la línea de comandos el esquema RELAX NG de un ODD de TEI, con las mismas dos transformaciones de TEI que aplica oXygen, y dice si el esquema cambió de verdad.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>ODD2RNG</b> convierte un ODD de TEI en su esquema RELAX NG sin abrir oXygen. Ejecuta las mismas dos transformaciones de las TEI Stylesheets, con los mismos parámetros, que el escenario <i>TEI ODD to RELAX NG XML</i> de oXygen, de modo que el esquema que escribe es idéntico al de oXygen salvo por la fecha de generación en el comentario de cabecera (se comprobó con el ODD del proyecto SMTrad). Por defecto escribe <code>out/NAME.rng</code> junto al ODD, como oXygen, y solo reemplaza el esquema anterior cuando el nuevo está completo, para que ningún editor ni validador lo lea a medio escribir; su última línea dice si el esquema es nuevo, si cambió o si quedó igual salvo por la fecha, es decir, si hay algo que valga la pena registrar en git. Las TEI Stylesheets y la fuente de TEI (<code>p5subset.xml</code>) pueden venir de un clon del repositorio de TEI o de la copia que trae oXygen; sus ubicaciones se guardan en un archivo de configuración, y un instalador pone el comando en el PATH. Necesita Python 3.14 o posterior con <code>saxonche</code>.</p>
    </details>
  </li>

  <li class="project" id="py-oxytempel">
    <h3><a href="https://github.com/{{ site.github_username }}/py-oxytempel">py-oxytempel</a></h3>
    <p class="project-tagline">Las plantillas de código de Oxygen XML Editor en Emacs, y de vuelta</p>
    <p class="project-role">v0.1.8 · <span class="project-tags"><abbr title="en la línea de comandos">CLI</abbr> · Emacs</span> · <a href="https://github.com/{{ site.github_username }}/py-oxytempel">GitHub</a></p>
    <p>Convierte las plantillas de código de Oxygen XML Editor en plantillas de Tempel para Emacs, y viceversa. Un paquete de Emacs que lo acompaña hace que se comporten como en Oxygen.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-oxytempel</b> toma las plantillas de código que exporta Oxygen XML Editor y las escribe como plantillas de <a href="https://github.com/minad/tempel">Tempel</a>, el paquete de plantillas de Emacs; también hace el camino inverso, de archivos de Tempel a uno que Oxygen puede importar, así que las plantillas escritas a mano en Emacs pueden volver a Oxygen. Las 309 plantillas de fábrica de Oxygen se dejan fuera, de modo que solo se convierten las propias. Un paquete de Emacs que viene con él hace que las plantillas convertidas se comporten como en Oxygen: envuelven la selección, <code>${id}</code> da un id nuevo, <code>${ask(...)}</code> pregunta en el minibúfer, <code>${xpath_eval(...)}</code> se calcula sobre el documento con Saxon, el cursor queda donde estaba <code>${caret}</code> y las plantillas con atajo reciben una tecla. Desde la versión 0.1.3 el paquete añade además un menú Oxygen y una tabla con las plantillas de cada búfer, las importa de la configuración de Oxygen y asigna sus teclas de una vez, y el programa trae un manual de usuario en inglés y en español y, desde la 0.1.5, un tutorial ilustrado que recorre paso a paso un pequeño documento TEI. Desde la 0.1.6, <code>C-c C-y #</code> lista todos los <code>xml:id</code> del documento e inserta el elegido, y dentro de <code>wit</code> solo los testigos, como hace Oxygen. Necesita Python 3.14 o posterior y Emacs 29.1 o posterior con Tempel, y <code>saxonche</code> solo para las plantillas con XPath; se instala como paquete de Fedora o desde el código fuente.</p>
    <p>El paquete de Emacs, <code>oxytempel.el</code>, trabaja con nxml-mode: su modo menor, <code>oxytempel-mode</code>, se activa con el primer archivo XML que se abre, no al arrancar, y añade las plantillas convertidas al <code>tempel-path</code> de Tempel; se insertan, pues, con <code>tempel-complete</code>, <code>tempel-expand</code> o <code>tempel-insert</code>, como cualquier otra plantilla de Tempel, y para envolver un texto basta seleccionarlo antes. Los atajos de Oxygen quedan bajo <code>C-c C-y</code> (el prefijo es una opción). Las plantillas con XPath se calculan llamando a <code>oxytempel.py</code>, que el paquete encuentra a su lado. Con <a href="https://github.com/radian-software/straight.el">straight.el</a>, esta forma lo instala desde el repositorio, y Tempel con él, sin nada más:</p>
    <pre><code>(use-package tempel
  :straight t)
(use-package oxytempel
  :straight (:host github :repo "nivaca/py-oxytempel")
  :hook (nxml-mode . oxytempel-mode))</code></pre>
    </details>
  </li>

  <li class="project" id="zotero-cite">
    <h3><a href="https://github.com/{{ site.github_username }}/zotero-cite">zotero-cite</a></h3>
    <p class="project-tagline">Citas de Zotero en Emacs, para LaTeX, Org, Markdown y TEI XML</p>
    <p class="project-role">v0.2.6 · <span class="project-tags">Emacs</span> · <a href="https://github.com/{{ site.github_username }}/zotero-cite">GitHub</a></p>
    <p>Busca en las bibliotecas de Zotero desde Emacs mientras usted escribe, e inserta la cita en la sintaxis del documento: LaTeX, Org, Markdown o TEI XML.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>zotero-cite</b> es un paquete de Emacs que busca en las bibliotecas de Zotero desde el minibuffer, mientras usted escribe, por cualesquiera palabras del autor, del título o del año, en cualquier orden y sin tildes, o por la clave de la cita, e inserta la cita en la sintaxis del documento: LaTeX (biblatex o natbib), Org, Markdown (Pandoc) o TEI XML. Luego vienen las páginas: <code>12-15</code> da <code>[12--15]</code> en LaTeX y <code>pp. 12-15</code> en Org y Markdown, y una obra citada donde ya hay una cita se suma a ella. También edita y quita citas, completa las claves dentro de una cita, inserta referencias con formato y bibliografías enteras en un estilo CSL (en TEI, una <code>&lt;listBibl&gt;</code> a cuyas entradas apuntan las citas), lleva las obras citadas al archivo <code>.bib</code> del documento y abre sus PDF en Zotero o en Emacs. Las plantillas de <a href="https://github.com/minad/tempel">Tempel</a>, si está instalado, también pueden citar: hay plantillas listas para citas en el texto, notas al pie y citas textuales. Solo se comunica con Zotero, en el mismo computador, y nunca cambia las bibliotecas. Lo acompañan un manual y una hoja de referencia de dos páginas, en inglés y en español. Necesita Emacs 31.1 o posterior, sin ningún otro paquete, y Zotero con el complemento Better BibTeX, que le da a cada obra su clave.</p>
    </details>
  </li>
  <li class="project" id="py-svg2tikz">
    <h3><a href="https://github.com/{{ site.github_username }}/py-svg2tikz">py-svg2tikz</a></h3>
    <p class="project-tagline">Dibujos SVG convertidos en código TikZ limpio para LaTeX, y viceversa</p>
    <p class="project-role">v0.5.3 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · <abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-svg2tikz">GitHub</a></p>
    <p>Convierte dibujos SVG en código TikZ que parece escrito a mano: rectángulos, círculos, arcos y nodos en vez de curvas de Bézier, y estilos con nombre. También convierte TikZ en SVG, y tiene una ventana que muestra los dos dibujos lado a lado.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-svg2tikz</b> convierte dibujos SVG en código TikZ para LaTeX, e intenta escribir el código que una persona escribiría a mano, no un montón de curvas de Bézier: un rectángulo se vuelve <code>rectangle</code>, un círculo <code>circle</code>, un arco <code>arc</code> y un texto <code>\node</code>, aun cuando el SVG los dibuje como simples trazados (como hace Inkscape con los círculos), y las opciones que se repiten se vuelven estilos con nombre, el de su clase CSS cuando la tienen. Lee rellenos, trazos, guiones y opacidades de los atributos y de las hojas de estilo CSS, da a los colores su nombre de xcolor o de CSS, convierte los degradados en sombreados de PGF, las puntas de flecha en puntas de arrows.meta, los recortes en <code>scope</code> con <code>\clip</code>, los elementos que se muestran más de una vez en <code>pic</code> y las imágenes en <code>\includegraphics</code>; el texto conserva su anclaje, tamaño, familia, negrita, cursiva y color, con los caracteres especiales de LaTeX escapados y <code>$...$</code> conservado como matemáticas. Cinco niveles de simplificación acortan el código a costa de una pequeña diferencia en el dibujo, y <code>--check</code> compila el resultado con LuaLaTeX. También va en sentido contrario: LaTeX compila el código TikZ y dvisvgm lo escribe como SVG. Es un programa de línea de comandos, con una ventana (<code>py-svg2tikz-gui</code>) que muestra el SVG y su TikZ lado a lado, convierte de nuevo con cada cambio de un ajuste y sigue el SVG a medida que Inkscape lo guarda; tiene manual en inglés y en español y puede usarse también desde Python. Está escrito en Python solo con la biblioteca estándar (fontTools únicamente para dibujar el texto como contornos, PySide6 para la ventana), y viene como paquete de Fedora (en Copr), como wheel o desde el código fuente con Python 3.14 o posterior.</p>
    </details>
  </li>
</ul>

## Otros programas


<ol class="publications">
  {% for pub in site.data.software %}
    {% include publication.html pub=pub %}
  {% endfor %}
</ol>
