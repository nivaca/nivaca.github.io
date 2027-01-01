---
layout: page
ref: py-slowdown
title: py-slowdown
subtitle: Reproducir música más lenta o más rápida sin cambiarle la altura, en el escritorio y en Android
permalink: /es/programacion/py-slowdown/
description: py-slowdown, un reproductor de Nicolás Vaughan que cambia la velocidad de la música sin cambiarle la altura, en Linux, Windows, macOS y Android; cómo instalarlo y sus versiones.
---

py-slowdown reproduce audio más lento o más rápido sin cambiarle la altura. Está hecho para la música: para practicar una pieza y sacarla de oído, oyendo un pasaje una y otra vez a una velocidad que usted pueda seguir. El archivo se ve como una forma de onda, los mandos de siempre lo recorren y los marcadores guardan los lugares a los que se quiere volver. El audio de un video de YouTube se abre desde su enlace, o se manda desde Firefox. Sus demás funciones, como la cuenta previa, el tempo o la altura en semitonos, están pensadas para músicos, y no para transcribir la voz hablada. Funciona en Linux, Windows y macOS, y Slowdown, su versión para Android, hace casi lo mismo en el teléfono.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-slowdown/releases"><i class="fas fa-download" aria-hidden="true"></i> Descargas</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/slowdown-android/releases"><i class="fab fa-android" aria-hidden="true"></i> Aplicación para Android</a>
</div>

<dl class="facts">
  <dt>Versión</dt><dd>2.4.3 (28 de diciembre de 2026); Slowdown para Android 2.3 (13 de diciembre de 2026)</dd>
  <dt>Programas</dt><dd>una ventana para Linux, Windows y macOS; una aplicación para Android</dd>
  <dt>Motor</dt><dd>la biblioteca Rubber Band, con su motor R3, el de mayor calidad</dd>
  <dt>Interfaz</dt><dd>inglés y español</dd>
  <dt>Requisitos</dt><dd>nada más, con los instaladores y los paquetes (traen su propio Python, Qt, FFmpeg y Rubber Band); yt-dlp, solo para abrir videos de YouTube; desde el código fuente, Python 3.14 o posterior y la biblioteca Rubber Band; en el teléfono, Android 12 o posterior en un dispositivo ARM de 64 bits</dd>
  <dt>Licencia</dt><dd>Licencia Pública General de GNU, versión 3 o posterior</dd>
  <dt>Código</dt><dd>py-slowdown en <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a>; Slowdown para Android en <a href="https://github.com/{{ site.github_username }}/slowdown-android">GitHub</a></dd>
</dl>

<figure class="screenshot">
  <img src="{{ "/images/py-slowdown/main_es.webp" | relative_url }}" alt="La ventana de py-slowdown, con una grabación al 75 % y dos marcadores, Segunda estrofa y Solo de guitarra" loading="lazy">
  <figcaption>Una grabación al 75 %, con dos marcadores.</figcaption>
</figure>

## Lo que hace

Abre archivos de audio y el sonido de los de video: MP3, M4A, MP4, FLAC, WAV, AIFF, Ogg, Opus, WMA y lo demás que lea FFmpeg. El archivo aparece como forma de onda, con una regla de tiempos, donde un clic mueve la posición y la rueda desplaza la vista y la acerca o aleja. Un archivo largo se puede reproducir mientras todavía se lee, y la segunda vez toda su forma de onda aparece enseguida.

Archivo &gt; Abrir de YouTube toma el enlace de un video de YouTube o de YouTube Music, descarga su audio con [yt-dlp](https://github.com/yt-dlp/yt-dlp), un programa aparte que los paquetes recomiendan, y lo abre; Ctrl+V con un enlace copiado, o un enlace soltado sobre la ventana, hace lo mismo. El audio se guarda tal como lo manda YouTube, en Opus o AAC, en la carpeta que usted elija, y un video ya descargado se abre de allí enseguida. En Configuración &gt; YouTube… se le puede prestar a yt-dlp la cuenta de un navegador (Firefox o Google Chrome) en el que usted haya entrado a YouTube, sin dar la contraseña. Así se abren también los videos que piden una cuenta, y con Premium el audio es mejor.

Una extensión de Firefox, “Abrir en py-slowdown”, añade *Abrir en py-slowdown* al menú del enlace de un video de YouTube y al de la página de un video, y un botón que abre el video que muestra la pestaña. El enlace va a la ventana que ya está abierta, o a una nueva; `py-slowdown LINK` hace lo mismo desde la línea de comandos. La extensión viene con cada versión desde la 2.3.0, firmada por Mozilla, y necesita un pequeño puente, que el RPM y el .deb instalan para todos y `py-slowdown firefox-bridge install` instala para un usuario. Funciona con el Firefox de los paquetes de la distribución o de Mozilla, no con el Snap ni con el Flatpak, que no pueden iniciar programas fuera de su caja.

La velocidad va de 0,25× a 3× y se cambia mientras suena, con una perilla o desde una lista de velocidades que usted elige (50 %, 75 %, 100 %…). El estiramiento lo hace la [biblioteca Rubber Band](https://breakfastquay.com/rubberband/), con su motor R3, por medio de un enlace pequeño, hecho para py-slowdown; a 1× el archivo suena tal cual, muestra por muestra, sin pasar por Rubber Band. Se puede elegir, en cambio, una calidad más liviana, que usa la mitad del procesador, o el motor anterior, R2, de ataques más nítidos. La altura sube o baja con dos perillas, en semitonos (de −12 a +12) y en cents (de −50 a +50, para afinar una grabación con un instrumento), sin cambiar la velocidad. Una voz o un instrumento puede conservar sus formantes y, con ellos, su timbre.

Una pausa lleva la posición de vuelta adonde empezó a sonar, para que Espacio toque otra vez el mismo pasaje. Una selección se repite sin fin y sin cortes, a cualquier velocidad: el final del pasaje entra en su principio con un fundido breve. Las selecciones pueden guardarse como bucles con un nombre. Los marcadores, cada uno con su nombre, se ponen en la posición de reproducción o en cualquier punto de la forma de onda, se listan en un panel lateral y se exportan como texto.

Para trabajar una pieza tiene algunas herramientas más:

- **Oír** deja oír una parte de la mezcla: un canal, los dos en uno, la mezcla sin su centro (donde suelen estar la voz y el solo), solo los graves, o todo menos los graves. Un ecualizador de cinco bandas, de 60 Hz a 12 kHz, sube o baja cada una con su perilla.
- **Cuenta previa** da los golpes de un metrónomo antes de tocar. Su tempo puede seguir la velocidad, y se puede medir marcando el pulso. Si se marca el primer pulso de la grabación, esta entra en el pulso más cercano, empiece donde empiece.
- **Exportar el audio** guarda la grabación, o la selección, como suena (a la velocidad y la altura elegidas y, si se quiere, con la manera de oír elegida), en WAV, FLAC, MP3 u Opus.
- **Notas** halla la nota principal de un pasaje, con sus cents y el espectro de la selección; sigue su altura nota por nota, dibujada como una curva sobre la forma de onda, con el detector de altura de [py-tuner]({{ "/es/programacion/audio/" | relative_url }}#py-tuner); y hace sonar un tono de referencia, solo o con un acorde. El La4 puede fijarse entre 415 y 446 Hz.

De cada archivo recuerda sus marcadores, sus bucles, el punto donde se dejó y cómo se tocó, y la próxima vez continúa desde allí. Todo eso se escribe también en un archivo con el nombre de la grabación y la extensión `.slx`, junto a ella o en la carpeta que usted elija, de modo que viaja con la grabación; abrir el `.slx` abre la grabación. El programa abre también los archivos de Transcribe! (`.xsc`), con sus secciones como marcadores, sus bucles, su primer pulso y su tempo, y su velocidad. Todo se puede hacer con el teclado, y las teclas se pueden cambiar, también para un pedal que mande teclas.

## En Android

[Slowdown para Android](https://github.com/{{ site.github_username }}/slowdown-android) (versión 2.3) es el mismo programa para el teléfono. Tiene el mismo motor, lee y escribe los mismos archivos `.slx`, y su ventana tiene la disposición y los colores de la de py-slowdown: la forma de onda, los botones de la reproducción, las perillas de la velocidad, el volumen y la altura, y el panel de los marcadores y los bucles. Un toque en la forma de onda mueve la posición, arrastrar desplaza la vista y pellizcar acerca o aleja alrededor de los dedos. Cambia la velocidad y la altura como el programa de escritorio, repite una selección o el archivo entero sin cortes, guarda bucles y marcadores con nombre y recuerda cómo se tocó cada archivo. MP3, FLAC, WAV y AIFF los decodifica la aplicación misma, una canción de cinco minutos en medio segundo, y también AAC y Opus, el audio que manda YouTube. De los demás formatos se ocupan los códecs de Android, más despacio. Se puede usar un teclado o un pedal, con las mismas teclas que en py-slowdown, y el botón de los auriculares reproduce y pausa. Su pestaña Notas halla la nota, sigue la altura y hace sonar el tono de referencia, como el programa de escritorio.

Desde la versión 1.2 tiene también la cuenta previa, las maneras de oír y la exportación del audio (en WAV o M4A), sigue sonando con la pantalla apagada, y sus archivos `.slx` pueden exportarse y cargarse, o guardarse en la carpeta que usted elija, junto a las grabaciones. Desde la 2.0 abre también videos de YouTube: comparta un video desde la aplicación de YouTube o desde el navegador y elija Slowdown, o use Menú &gt; Abrir de YouTube después de copiar un enlace. yt-dlp viene dentro de la aplicación, y Menú &gt; Poner al día yt-dlp trae su versión más nueva, porque YouTube cambia a menudo. Es lo único para lo que la aplicación pide el permiso de Internet. A diferencia del programa de escritorio, no puede usar su cuenta. Menú &gt; Abrir una grabación reciente muestra las últimas que se abrieron. Está escrita en Kotlin, con el motor de sonido en C++, y necesita Android 12 o posterior en un dispositivo ARM de 64 bits. Se instala desde sus [versiones publicadas en GitHub](https://github.com/{{ site.github_username }}/slowdown-android/releases), con [Obtainium](https://github.com/ImranR98/Obtainium) o desde mi propio repositorio de F-Droid, [nicolasvaughan.org/fdroid](https://nicolasvaughan.org/fdroid/). Los tres usan el mismo APK firmado, de modo que cualquiera de ellos actualiza a los otros.

## Cómo instalarlo

Cada versión está firmada y se publica en [GitHub](https://github.com/{{ site.github_username }}/py-slowdown/releases). Los instaladores traen todo lo que el programa necesita.

| Sistema | Cómo |
|---|---|
| Windows, macOS | un instalador que se construye en ese sistema a partir del código fuente, con `tools/bundle-installer.py` (el README explica cómo) |
| Fedora | `sudo dnf copr enable nivaca/py-slowdown` y luego `sudo dnf install py-slowdown` |
| Debian 12, Ubuntu 22.04 y posteriores | el `.deb` de una versión, o mi repositorio APT firmado, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Cualquier Linux | un instalador (`.run`), o una AppImage, que no necesita instalarse |
| Firefox | la extensión de una versión publicada (`py-slowdown-firefox-VERSION.xpi`), abierta en Firefox, con el puente (véase arriba) |
| Android 12 o posterior | la aplicación, desde sus versiones publicadas, Obtainium o F-Droid (véase arriba) |
| Desde el código fuente | Python 3.14 o posterior y la biblioteca Rubber Band: `uv run py-slowdown`, o `install/install.sh` en Linux y macOS |

Un instalador hecho así no está firmado por Microsoft ni por Apple, así que la primera vez el sistema pregunta si se debe abrir; el README explica qué hacer.

## Documentación

- El manual de usuario, en PDF: [inglés](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_en.pdf), [español](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_es.pdf); `man py-slowdown` una vez instalado el RPM o el paquete de Debian.
- El README, que lo explica todo por extenso, con los atajos de teclado y dónde se guarda cada cosa: [inglés](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README.md), [español](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README_es.md); el de la aplicación para Android: [inglés](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README.md), [español](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README_es.md).
- [Cómo se hizo py-slowdown](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/DESCRIPTION.md) (en inglés), su [descripción en español](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/DESCRIPCI%C3%93N_es.md), y los registros de cambios de [py-slowdown](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG_es.md) y de [la aplicación para Android](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/CHANGELOG_es.md).

## Versiones

Estos son los pasos principales, desde la primera versión hasta la actual. El [registro de cambios](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG_es.md) tiene todas las versiones.

<ul class="history">
  <li><span class="when">0.1.0<br>24 nov. 2026</span><span>La primera versión: la forma de onda, los mandos de siempre, la velocidad de 0,25× a 3× con Rubber Band, marcadores, la interfaz en inglés y en español; un RPM firmado, una AppImage y un paquete de Debian.</span></li>
  <li><span class="when">0.2.0</span><span>Instaladores para Windows, macOS y cualquier Linux; la repetición de una selección sin cortes; la cuenta previa.</span></li>
  <li><span class="when">1.0.0</span><span>La primera versión estable: la altura en semitonos; el tempo marcado con el pulso; el primer pulso de la grabación; la reapertura del último archivo.</span></li>
  <li><span class="when">1.1.0</span><span>La exportación del audio; la escucha de una parte de la mezcla; los formantes, conservados; los bucles; atajos de teclado propios; cada archivo como se tocó; archivos leídos varias veces más rápido.</span></li>
  <li><span class="when">1.2.0</span><span>La configuración de cada grabación en un archivo propio, junto a ella; velocidades propias; la elección de la calidad de reproducción; los menús Oír y Cuenta previa.</span></li>
  <li><span class="when">1.3.0, 1.3.1</span><span>Una pausa vuelve adonde empezó a sonar; la altura en semitonos y cents, con dos perillas; el primer pulso como marcador; los archivos <code>.slx</code>, que abre el programa.</span></li>
  <li><span class="when">Android 1.0<br>25 nov.</span><span>Slowdown para Android, la ventana de py-slowdown 1.3 para el teléfono, con el mismo motor y los mismos archivos <code>.slx</code>.</span></li>
  <li><span class="when">1.4.0</span><span>Perillas para la velocidad y el volumen; un ecualizador de cinco bandas, en un panel lateral, Sonido; los bucles sobre la forma de onda; un reloj de compases y pulsos; un modo compacto; una pantalla de inicio; iconos propios del programa.</span></li>
  <li><span class="when">Android 1.1, 1.2</span><span>El idioma, elegido aparte del que tenga el teléfono; los archivos <code>.slx</code>, exportados y cargados, también en una carpeta elegida; la reproducción con la pantalla apagada; la cuenta previa, las maneras de oír y la exportación del audio, como en py-slowdown.</span></li>
  <li><span class="when">1.5.0–1.6.1<br>25–26 nov.</span><span>Seleccionar el archivo entero (Ctrl+A); los archivos de Transcribe! (<code>.xsc</code>), que se abren con sus secciones, sus bucles y su tempo, y un script que convierte muchos a la vez; el tempo, a la vista mientras se marca.</span></li>
  <li><span class="when">1.7.0–1.9.0<br>26 nov.</span><span>Tocar desde la última pausa; un <code>.slx</code> cuya grabación está en dos lugares pregunta cuál abrir; Importar .xsc, fuera del menú (los archivos de Transcribe! se siguen abriendo con Archivo &gt; Abrir); un arrastre sobre la forma de onda selecciona; un menú Notas, con la nota de un pasaje y un tono de referencia.</span></li>
  <li><span class="when">Android 1.3–1.5<br>26 nov.</span><span>Lo que ganó py-slowdown de la 1.4 a la 1.7, donde un teléfono puede tenerlo: el ecualizador, los bucles sobre la forma de onda, una pantalla de inicio, el reloj de compases y pulsos, un menú en cada perilla; una pausa vuelve adonde empezó a sonar; la lectura de los archivos de Transcribe!, que se retiró después.</span></li>
  <li><span class="when">2.0.0<br>27 nov.</span><span>La altura de un pasaje, seguida nota por nota y dibujada como una curva sobre la forma de onda, con el detector de altura de py-tuner; la nota hallada, medida hasta centésimas de cent; el espectro de la selección.</span></li>
  <li><span class="when">2.1.0, 2.1.1<br>29 nov.</span><span>Controles más grandes, para una pantalla vista desde el atril o una pantalla táctil; un velocímetro en el botón de las velocidades.</span></li>
  <li><span class="when">Android 1.6–1.8<br>29 nov.</span><span>La pestaña Notas de py-slowdown 1.9 y 2.0, con un tono de referencia que sigue sonando con la pantalla bloqueada; controles más grandes; el velocímetro.</span></li>
  <li><span class="when">2.1.2; Android 1.9<br>1 dic.</span><span>Las versiones del programa y de la aplicación de Android, solo en GitHub.</span></li>
  <li><span class="when">2.2.0, 2.3.0<br>7 dic.</span><span>Archivo &gt; Abrir de YouTube, el audio de un video a partir de su enlace, con yt-dlp, también con la cuenta de Firefox o de Google Chrome; la extensión de Firefox “Abrir en py-slowdown”, firmada por Mozilla; un enlace mandado a la ventana que ya está abierta.</span></li>
  <li><span class="when">Android 2.0–2.2<br>7–8 dic.</span><span>Abrir de YouTube, también desde Compartir en la aplicación de YouTube, con yt-dlp dentro de la aplicación; AAC y Opus, decodificados por la aplicación misma, y descargas cinco veces más rápidas; Abrir una grabación reciente.</span></li>
  <li><span class="when">2.3.1<br>9 dic.</span><span>El instalador para Linux y macOS, escrito en Python.</span></li>
  <li><span class="when">2.4.0–2.4.3<br>14–28 dic.</span><span>Ecualizador &gt; Ajustes guardados &gt; Cambiar el nombre de un ajuste, para los ajustes propios; lo mismo en Slowdown para Android 2.3.</span></li>
</ul>
