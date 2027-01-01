---
layout: page
ref: py-pdftools
title: py-pdftools
subtitle: Anotar, censurar, foliar e imponer documentos PDF, y leerlos con OCR, en un solo programa
permalink: /es/programacion/py-pdftools/
description: py-pdftools, un programa de Nicolás Vaughan para anotar, censurar, foliar e imponer documentos PDF y leerlos con OCR, con sus modos, su línea de comandos, cómo instalarlo y sus versiones.
---

py-pdftools edita documentos PDF. Los anota y los censura; cambia sus etiquetas de página, sus encabezados, sus pies de página, sus marcas de agua y el orden de sus páginas; los impone para imprenta; lee el texto de sus páginas escaneadas y cambia el texto y las imágenes de las páginas mismas. Tiene una ventana y una línea de comandos, ambas en inglés y en español, y funciona en Linux, Windows y macOS.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-pdftools/releases"><i class="fas fa-download" aria-hidden="true"></i> Descargas</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf"><i class="fas fa-file-pdf" aria-hidden="true"></i> Manual</a>
</div>

<dl class="facts">
  <dt>Versión</dt><dd>1.65.3 (31 de diciembre de 2026)</dd>
  <dt>Programas</dt><dd>una ventana (<code>py-pdftools-gui</code>) y una línea de comandos (<code>py-pdftools</code>)</dd>
  <dt>Interfaz</dt><dd>inglés y español</dd>
  <dt>Escrito en</dt><dd>Python, con PyMuPDF, pikepdf, reportlab y PySide6 (Qt)</dd>
  <dt>Requisitos</dt><dd>Python 3.14 o posterior (la AppImage, el Flatpak, los paquetes y los instaladores que se construyen para Windows y macOS traen lo que necesitan); Ghostscript para PDF/A y PDF/X, tesseract para el OCR, pyHanko para las firmas digitales</dd>
  <dt>Licencia</dt><dd>Licencia Pública General de GNU, versión 3 o posterior</dd>
  <dt>Código</dt><dd><a href="https://github.com/{{ site.github_username }}/py-pdftools">GitHub</a></dd>
</dl>

## De dónde viene

py-pdftools nació de seis programas que escribí antes, cada uno para un tipo de trabajo con documentos PDF. Habían crecido uno al lado del otro y tenían mucho en común: la traducción de la interfaz, la configuración, la conversión a PDF/A y PDF/X, el empaquetado. Y un mismo documento solía pasar por varios de ellos: lo anotaba, lo censuraba, le ponía sus etiquetas de página y por último lo imponía para imprenta. Así que los reuní en noviembre de 2026. Su código se copió en py-pdftools, que no necesita tenerlos instalados; cada uno sigue como estaba, con su propio repositorio.

| Programa | Lo que llegó a ser en py-pdftools |
|---|---|
| [py-annotate](https://github.com/{{ site.github_username }}/py-annotate) | el modo Anotar, y la ventana misma: sus páginas, miniaturas y paneles |
| [py-redact](https://github.com/{{ site.github_username }}/py-redact) | el modo Censurar |
| [py-foliation](https://github.com/{{ site.github_username }}/py-foliation) | el modo Foliar, y los comandos `labels`, `view`, `header-footer`, `watermark` y `pages` |
| [py-imposition](https://github.com/{{ site.github_username }}/py-imposition) | el modo Imponer, y los comandos que van bajo `impose` |
| [py-pdfocr](https://github.com/{{ site.github_username }}/py-pdfocr) | el modo OCR, y el comando `ocr` |
| [pdf-word-finder](https://github.com/{{ site.github_username }}/pdf-word-finder) | Herramientas > Índice de palabras, y el comando `find-words` |

Un séptimo, [pdf2iso](https://github.com/{{ site.github_username }}/pdf2iso), entró entero: hace las copias en PDF/A y PDF/X, y ya no se instala aparte. Los documentos hechos con los programas anteriores se leen como antes.

## Los modos

Una barra en la parte de arriba de la ventana (o Ctrl+1 a Ctrl+6) elige qué hace la ventana. Cada modo conserva su propia disposición de barras de herramientas y paneles de una sesión a otra. Pero hay un solo historial para todos: Deshacer recorre todo lo que se le hizo al documento, en cualquier modo.

- **Leer**: las páginas y sus miniaturas, con las herramientas para buscar, recorrer las páginas y cambiar el tamaño.
- **OCR**: tesseract lee el texto de las páginas escaneadas, y ese texto se escribe en el documento, invisible, bajo las imágenes de las páginas, para que se pueda buscar, copiar y marcar. Las palabras de las que tesseract no estuvo seguro se muestran junto a sus imágenes, para corregirlas antes. Las páginas escaneadas de lado o al revés pueden girarse, y los modelos más precisos de tesseract se descargan desde el propio programa.
- **Censurar**: recuadros sobre lo que debe quitarse, dibujados a mano, puestos sobre un texto o hallados con una búsqueda, con códigos de censura. Se guardan como las marcas de censura del propio PDF, y nada se quita hasta que usted elige Aplicar censuras, que borra lo que hay bajo ellas en el documento abierto, tras una sola pregunta. En el resultado se comprueba que bajo ningún recuadro quede texto legible, y Deshacer lo devuelve todo mientras no se guarde el documento. Buscar texto cubierto encuentra el texto que solo parece censurado y sigue en el archivo bajo un recuadro negro o una imagen.
- **Anotar**: resaltados, notas, cuadros de texto, formas, dibujos, enlaces y sellos (los estándar, y los suyos propios, hechos con una imagen o una página), escritos como anotaciones PDF corrientes, con un panel que las lista, las busca, las filtra y las ordena.
- **Foliar**: etiquetas de página (números romanos, folios, prefijos), encabezados y pies de página con números Bates, marcas de agua, la vista al abrir el documento y el orden de las páginas, y todo se ve en cuanto se hace.
- **Imponer**: folletos, n-up, paso y repetición, sangrados y marcas de corte, secuencias y carpetas vigiladas, con una vista previa antes de guardarlos o aplicarlos.

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/annotate_es.webp" | relative_url }}" alt="py-pdftools en el modo Anotar" loading="lazy">
  <figcaption>El modo Anotar.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/redact_es.webp" | relative_url }}" alt="py-pdftools en el modo Censurar, con un recuadro sobre un renglón" loading="lazy">
  <figcaption>El modo Censurar: un recuadro sobre un renglón, que va en todas las páginas desde la segunda.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/pages_es.webp" | relative_url }}" alt="py-pdftools en el modo Foliar, con los intervalos de etiquetas de página" loading="lazy">
  <figcaption>El modo Foliar: la portada sin etiqueta, luego 1, 2, 3, y la etiqueta en el pie de página.</figcaption>
</figure>

<figure class="screenshot">
  <img src="{{ "/images/py-pdftools/impose_es.webp" | relative_url }}" alt="py-pdftools en el modo Imponer, haciendo un folleto" loading="lazy">
  <figcaption>El modo Imponer: un folleto.</figcaption>
</figure>

## Más allá de los seis programas

py-pdftools hace también muchas cosas que no hacía ninguno de los programas anteriores:

- rellena formularios, con sus números y fechas comprobados y sus sumas calculadas sin JavaScript, y exporta e importa sus valores (JSON, CSV, XFDF, FDF);
- firma documentos con un ID digital, de forma visible o no, y comprueba sus firmas: si cada una está intacta y es válida, quién firmó y qué cambió después;
- protege documentos con contraseñas, cifrados con AES-256;
- edita marcadores y enlaces, y lista, abre y añade archivos adjuntos;
- combina archivos, o algunas de sus páginas, hace PDF de imágenes, divide documentos (cada tantas páginas, en sus marcadores o por tamaño) y ordena las páginas en una cuadrícula de miniaturas grandes;
- exporta las páginas como imágenes, las imágenes del documento o su texto (Markdown, HTML o texto simple), y hace copias más pequeñas o copias como otra versión de PDF;
- cambia la página misma: su texto, sus imágenes y sus dibujos pueden moverse, cambiar de tamaño o de color, borrarse o reemplazarse, y Editar texto reescribe palabras con la fuente, el tamaño y el color del propio texto;
- compara dos PDF página por página, y aplica los mismos pasos (OCR, un encabezado, una marca de agua, un tamaño menor, PDF/A) a muchos archivos a la vez;
- encuentra las páginas en que aparece cada palabra de una lista, según sus etiquetas, en renglones listos para el índice de un libro.

La ventana abre los documentos en pestañas, puede mostrar dos lado a lado y tiene una búsqueda rápida que encuentra las palabras mientras usted las escribe. Puede seguir funcionando en segundo plano, con un icono en la bandeja, para que los documentos se abran al instante.

Desde la versión 1.43.0, Archivo &gt; Abrir un PDF en línea baja un PDF desde su dirección web y lo abre, después de examinarlo con ClamAV si Configuración &gt; Documentos lo pide. Una extensión de Firefox, “Abrir en py-pdftools”, añade *Abrir el enlace en py-pdftools* al menú de los enlaces y un botón que abre el PDF que muestra la pestaña. La extensión le pasa la dirección del PDF a py-pdftools, que lo baja. Si el sitio solo le entrega el PDF al navegador (porque tiene una página de inicio de sesión, por ejemplo), lo baja Firefox, con las cookies del sitio, y se lo da a un pequeño puente que se instala con el programa y lo abre en la ventana. Una opción de la extensión, *Abrir todos los PDF en py-pdftools*, abre en el programa todo PDF que una pestaña vaya a mostrar. Los sitios que figuren en la página de opciones de la extensión quedan para Firefox (uno por línea, con `*` por cualquier parte de un nombre, como en `*annas*`). La extensión, firmada por Mozilla, viene con las versiones en que cambió, y las notas de las demás dicen cuál trae la más reciente; funciona con el Firefox de los paquetes de la distribución o de Mozilla, no con el Snap ni con el Flatpak, que no pueden iniciar programas fuera de su caja.

## La línea de comandos

Los comandos van por grupos, y `py-pdftools COMMAND -h` explica cada uno:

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

`py-pdftools pdf2iso` es la línea de comandos propia de pdf2iso, y `py-pdftools completion bash|fish|zsh` escribe un script de completado para el shell.

## Instalación

Cada versión se publica en [GitHub](https://github.com/{{ site.github_username }}/py-pdftools/releases). Cada archivo y cada etiqueta de git están firmados con la misma clave, y cada versión trae las sumas de verificación de sus archivos.

| Sistema | Cómo |
|---|---|
| Windows, macOS | un instalador que se construye en ese sistema a partir del código fuente, con `tools/bundle-installer.py` (el README explica cómo) |
| Fedora 45 y posteriores | `sudo dnf copr enable nivaca/py-pdftools` y luego `sudo dnf install py-pdftools` |
| Debian 12, Ubuntu 22.04 y posteriores | el `.deb` de una versión, o mi repositorio APT firmado, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Cualquier Linux | la AppImage, que trae su propio Python, Qt y bibliotecas |
| Cualquier Linux | un Flatpak que se construye a partir del código fuente, con `tools/bundle-flatpak.py` (el README explica cómo; la 1.65.2 fue la última versión que lo trajo), sobre el runtime de Freedesktop, que Flatpak trae de Flathub; luego, `flatpak run io.github.nivaca.py-pdftools` (desde su caja no llega a LaTeX, Tesseract, Ghostscript ni a otros programas instalados fuera de ella) |
| Linux, macOS, Windows | los scripts de instalación del código fuente (`install/install.sh`, `install\install.bat`), con Python 3.14 o posterior |
| Desde el código fuente | `uv run py-pdftools-gui`, con [uv](https://docs.astral.sh/uv/) |

## Documentación

- El manual de usuario, en PDF, con imágenes de la ventana y de sus diálogos: [español](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_es.pdf), [inglés](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/MANUAL_en.pdf).
- El README: [español](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README_es.md), [inglés](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/README.md).
- La [descripción de py-pdftools](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/docs/DESCRIPCI%C3%93N_es.md) y el [registro de cambios](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG_es.md).

## Versiones

py-pdftools es joven: su primera versión salió el 19 de noviembre de 2026. Estos son los pasos principales desde entonces; el [registro de cambios](https://github.com/{{ site.github_username }}/py-pdftools/blob/main/CHANGELOG_es.md) tiene todas las versiones.

<ul class="history">
  <li><span class="when">0.1.0<br>19 nov.</span><span>py-annotate, py-redact, py-foliation y py-imposition en una sola ventana y una sola línea de comandos, en inglés y en español.</span></li>
  <li><span class="when">0.2.0</span><span>Cinco modos, en el orden del trabajo sobre un documento (Leer, Censurar, Anotar, Foliar, Imponer), cada uno con su propia disposición de la ventana; entra pdf2iso.</span></li>
  <li><span class="when">0.4.0–1.0.0<br>20 nov.</span><span>El OCR, tomado de py-pdfocr, y luego el modo OCR; la selección de texto; el funcionamiento en segundo plano.</span></li>
  <li><span class="when">1.1.0–1.4.0<br>20 nov.</span><span>Marcadores, enlaces, pestañas y una vista dividida; la búsqueda de texto cubierto; contraseñas; la combinación de archivos y los PDF de imágenes; copias más pequeñas, formularios y firmas digitales.</span></li>
  <li><span class="when">1.5.0–1.7.0<br>21 nov.</span><span>Los menús, por grupos; un arranque más rápido, con el programa iniciado junto con la sesión; la navegación por las páginas y las propiedades de un documento.</span></li>
  <li><span class="when">1.8.0</span><span>El índice de palabras, tomado de pdf-word-finder: el sexto programa.</span></li>
  <li><span class="when">1.10.0–1.12.0<br>23 nov.</span><span>Archivos adjuntos; un menú Herramientas, con el clasificador de páginas, los pasos aplicados a varios archivos y el historial de cambios; sellos propios; la búsqueda mientras se escribe.</span></li>
  <li><span class="when">1.13.0</span><span>Un menú Buscar, con todas las búsquedas, en todos los modos.</span></li>
  <li><span class="when">1.14.0<br>24 nov.</span><span>La firma digital, en tres pasos sencillos, con un ID digital creado en el mismo diálogo si no hay ninguno.</span></li>
  <li><span class="when">1.15.0<br>24 nov.</span><span>Todas las búsquedas, tan rápidas como la búsqueda mientras se escribe: cada página se lee una sola vez, en un único índice del documento.</span></li>
  <li><span class="when">1.16.0<br>25 nov.</span><span>Instaladores para Windows y macOS que no necesitan nada más; el menú Anotar en submenús; una señal para los comentarios; anotaciones legibles en páginas escaneadas grandes.</span></li>
  <li><span class="when">1.17.0–1.19.0<br>25 nov.</span><span>Copias con las páginas como imágenes; Cerrar el documento (Ctrl+W) cierra el documento y no el programa; copias más pequeñas que conservan todos los colores; la lectura en voz alta, con la voz del sistema; cuatro temas de color más y la elección de los iconos.</span></li>
  <li><span class="when">1.20.0–1.22.1<br>26–27 nov.</span><span>Las anotaciones, si se quiere, en un archivo aparte junto al PDF, y el PDF queda exactamente como estaba; la importación de las notas de Skim; las anotaciones aplanadas en la página, con sus comentarios en el margen; páginas copiadas o movidas a un PDF nuevo; páginas que se dibujan y vuelven a mostrarse más rápido.</span></li>
  <li><span class="when">1.23.0–1.25.0<br>27–28 nov.</span><span>Con Pandoc, las anotaciones y el texto de las páginas exportados como Word, ODT, EPUB, HTML o LaTeX, y PDF nuevos hechos a partir de esos documentos; las anotaciones exportadas para Skim; las páginas dibujadas con MuPDF, PDFium o Poppler; copias linealizadas para la web.</span></li>
  <li><span class="when">1.26.0–1.27.1<br>28–29 nov.</span><span>Nuevas maneras de moverse por un documento con el teclado (una marca, por mitades, los enlaces por sus letras); el texto seleccionado buscado en la web; la herramienta Imagen de una zona; las páginas recortadas en el archivo, y otro PDF puesto encima o debajo de ellas; una barra de lectura; EPUB, MOBI, FB2, CBZ y XPS abiertos como PDF; una página de ayuda para cada página de Configuración.</span></li>
  <li><span class="when">1.28.0, 1.28.1<br>29 nov.</span><span>Tablas exportadas como Markdown o CSV; OCR con una lista propia de palabras, y con las páginas enderezadas y limpiadas antes; las palabras mal escritas, subrayadas en las notas; SyncTeX con LaTeX; escaneos de texto en blanco y negro, de cinco a diez veces más pequeños; una revisión de la accesibilidad; el texto, las imágenes y los dibujos de la propia página, movidos y cambiados; preguntas sobre la selección a un modelo de lenguaje en el propio computador; PDF desde un escáner.</span></li>
  <li><span class="when">1.29.0, 1.29.1<br>29 nov.</span><span>Archivo &gt; Revertir; tres, cuatro o seis páginas lado a lado; una fórmula de LaTeX como sello; el texto de una página leído por columnas; Leer en voz alta, retirado; los instaladores usan Python 3.14 cuando está instalado.</span></li>
  <li><span class="when">1.30.0, 1.31.0<br>29 nov.</span><span>El texto del OCR en griego, cirílico, hebreo o árabe, conservado y ya no guardado como puntos; el panel de la izquierda, cerrado arrastrando su borde; más rapidez con miles de anotaciones y al comparar; los marcadores guardados como archivo de texto y leídos de uno; escaneos con un OCR anterior deficiente, leídos de nuevo; comentarios propios puestos en una página con el clic derecho; una página de índice hecha con los marcadores; Ayuda &gt; Novedades.</span></li>
  <li><span class="when">1.32.0–1.34.0<br>29–30 nov.</span><span>El recuento de palabras; las imágenes y su resolución; una copia con los campos del formulario bloqueados o desbloqueados, o sin sus firmas; Archivo &gt; Este archivo (el PDF siguiente o el anterior de la carpeta, renombrar, enviar a la papelera); páginas de derecha a izquierda; las teclas de cada comando en Configuración &gt; Atajos; LaTeX, Pandoc y los demás programas, hallados cuando el programa se abre desde el menú del escritorio y fijados en Configuración &gt; Programas; varios archivos abiertos a la vez, en pestañas; zoom con dos dedos; Deshacer dice qué deshace, y un aviso deshace lo borrado; el manual dentro del programa (Mayús+F1).</span></li>
  <li><span class="when">1.35.0, 1.36.0<br>30 nov.</span><span>Los diálogos de copias y exportaciones recuerdan lo elegido; una barra Color y grosor en Anotar; Ver &gt; Pantalla completa para leer (Ctrl+F11), con las herramientas a mano; zoom en la pantalla completa de F11.</span></li>
  <li><span class="when">1.37.0–1.38.1<br>30 nov.</span><span>El programa sigue esperando en la bandeja después de Archivo &gt; Salir, salvo que se configure otra cosa; un zoom más suave; páginas arrastradas en las miniaturas, y copiadas entre documentos; los trabajos largos, con su avance a la vista y la opción de cancelarlos.</span></li>
  <li><span class="when">1.39.0, 1.39.1<br>1 dic.</span><span>El ajuste al dibujar; el botón lateral del lápiz como herramienta; botones de las barras movidos con Mayús y un arrastre; brillo, contraste y gamma para los escaneos desvaídos; copias en colores de lectura, o con todas las fuentes incrustadas; Vigilar una carpeta; Ver &gt; Zoom &gt; Leer por columnas (Ctrl+Alt+C).</span></li>
  <li><span class="when">1.40.0–1.42.3<br>1–2 dic.</span><span>Editar texto conserva la fuente, el tamaño y el color del propio texto, dentro de los márgenes; varios marcadores elegidos a la vez; las teclas de Okular, Skim, Evince, Papers o SumatraPDF; los documentos, abiertos en el modo Leer; nueve temas de color más; la primera página, antes; las versiones publicadas, ya sin instaladores para Windows y macOS, y solo en GitHub; los documentos con muchos enlaces, abiertos antes.</span></li>
  <li><span class="when">1.43.0–1.45.0<br>2 dic.</span><span>Archivo &gt; Abrir un PDF en línea, y la extensión de Firefox “Abrir en py-pdftools”, que puede abrir en el programa todos los PDF; Ayuda &gt; Buscar una orden, en todos los modos; un aviso cuando un documento declara seguir PDF/A, PDF/X, PDF/UA o PDF/E; Renombrar… en el menú de una pestaña.</span></li>
  <li><span class="when">1.46.0, 1.47.0<br>2–3 dic.</span><span>Sitios que siempre quedan para Firefox, en las opciones de la extensión; un Flatpak con cada versión.</span></li>
  <li><span class="when">1.48.0<br>4 dic.</span><span>Texto seleccionado y marcado letra por letra; una columna marcada con Alt y un arrastre; un resaltado y su nota en un solo paso; una marca pasada a otro texto; nuevos valores por omisión (el programa en segundo plano, la última sesión abierta de nuevo, pestañas).</span></li>
  <li><span class="when">1.49.0–1.51.0<br>4–5 dic.</span><span>Archivos para imprenta (PDF/X) con sus anotaciones aparte, y una pregunta antes de cambiar sus páginas; Aplicar censuras, que quita en el documento abierto el texto bajo las marcas, con Deshacer; una cuenta regresiva antes de que la extensión de Firefox abra un PDF; el escaneo, retirado.</span></li>
  <li><span class="when">1.52.0<br>9 dic.</span><span>Configuración &gt; Desplazamiento: la velocidad y el deslizamiento de la rueda del ratón, que puede acelerarse cuando gira rápido, y del touchpad, que puede seguir deslizándose después de soltarlo; la rueda, a su velocidad justa en Wayland.</span></li>
  <li><span class="when">1.53.0<br>10 dic.</span><span>Una revisión de su seguridad: los documentos convertidos en PDF ya no pueden leer otros archivos ni la red, la extensión de Firefox solo acepta PDF verdaderos, las contraseñas no pasan por la línea de comandos, los archivos guardados conservan sus permisos y el texto de un documento se muestra siempre como texto plano.</span></li>
  <li><span class="when">1.54.0<br>11 dic.</span><span>Configuración &gt; Documentos &gt; Herramienta predeterminada, con la que se abre un documento y a la que vuelve Escape; el texto se selecciona en el orden justo en las páginas guardadas de lado, como suelen estar los escaneos con OCR; mejores copias para pantallas pequeñas de escaneos con OCR.</span></li>
  <li><span class="when">1.55.0–1.56.0<br>13 dic.</span><span>Copias más pequeñas que conservan nítidas las imágenes donde se muestran más grandes, y las de blanco y negro sin pérdida; los trabajos largos (copias más pequeñas, OCR, censuras, pasos sobre varios archivos) dicen en qué paso van, con una barra que cuenta todo el trabajo y el tiempo que falta.</span></li>
  <li><span class="when">1.57.0–1.59.0<br>13–15 dic.</span><span>Más rapidez: un documento abre antes, primero las páginas a la vista, y con miles de anotaciones abre y se desplaza sin tropiezos; el programa arranca antes, y un documento abierto desde el gestor de archivos muestra su primera página en un tercio del tiempo; la extensión de Firefox lleva una versión propia.</span></li>
  <li><span class="when">1.60.0–1.62.0<br>16–17 dic.</span><span>Ver &gt; Disposición de página gana la vista de una sola página y Página a página, y la barra de estado dice la disposición en uso; un menú más completo en la bandeja, con Abrir…, los documentos recientes y la configuración; Herramientas &gt; Índice de palabras rehace su informe al instante, con los términos en negrita y cada lugar resaltado.</span></li>
  <li><span class="when">1.63.0–1.64.0<br>17 dic.</span><span>Los documentos de Word 97-2003 (.doc) también se hacen PDF, y los documentos se hacen PDF en la mitad del tiempo; al aplanar, las anotaciones conservan su aspecto; la AppImage abre en sistemas sin las bibliotecas de X11 que pide Qt.</span></li>
  <li><span class="when">1.65.0–1.65.3<br>30–31 dic.</span><span>Los documentos abren antes y las ventanas se crean más rápido; un documento abierto desde el gestor de archivos pasa al frente en Wayland; con PyMuPDF 2.3, las formas y los cuadros de texto ya no se encogen cada vez que se guarda; un PDF que aún se está escribiendo (con LaTeX, o una descarga) ya no hace fallar la ventana; desde la 1.65.3 las versiones no traen Flatpak, pero puede construirse con el código fuente.</span></li>
</ul>
