---
layout: page
ref: coding-audio
title: Música y audio
permalink: /es/programacion/audio/
description: "Programas de Nicolás Vaughan para músicos y para el sonido: reproducir música más lenta, afinar, llevar el tempo, grabar y etiquetar."
---

Estos programas nacieron de tocar música: aprender una pieza de oído, afinar, llevar el tempo, grabar una toma y poner en orden los archivos. Unos funcionan en el escritorio, otros en Android, y algunos en los dos. Todos están en inglés y en español, y su código está en [GitHub](https://github.com/{{ site.github_username }}); los demás programas están en [la página de programación]({{ "/es/programacion/" | relative_url }}).

<h2 class="visually-hidden">Los programas</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">Reproducir música más lenta o más rápida sin cambiarle la altura</p>
    <p class="project-role">v2.4.3 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Toca música más lenta o más rápida sin cambiarle la altura, para estudiar una pieza y aprenderla de oído. Tiene bucles, halla la nota de un pasaje, hace la cuenta previa y abre el audio de los videos de YouTube (también desde Firefox, con una extensión propia); su versión para Android abre los mismos archivos.</p>
    <p><a class="button button-primary" href="{{ "/es/programacion/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> Más información</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">Un afinador preciso para instrumentos de cuerda, con aguja y estroboscopio</p>
    <p class="project-role">v0.7.1 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · <abbr title="en la terminal, a pantalla completa">TUI</abbr> · <abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>Un afinador para guitarra, bajo, contrabajo y violín, o cromático, con aguja y estroboscopio. Halla la fundamental a partir de todos los armónicos, así que lee bien incluso una cuerda grave captada por un micrófono pequeño.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-tuner</b> es un afinador para guitarra, bajo, contrabajo y violín, con un modo cromático para cualquier otro instrumento. Muestra una aguja con la zona afinada en verde, un estroboscopio de tres bandas, o los dos, y funciona en una ventana, en la terminal a pantalla completa o como una sola línea en la línea de comandos. Halla la fundamental a partir de todos los armónicos de la cuerda, con su inarmonicidad, así que lee bien una cuerda grave aunque un micrófono pequeño apenas recoja su fundamental. En una cuerda estable, la lectura queda a una décima de cent, más o menos, aun con algo de ruido. Conoce las afinaciones habituales y otras (Drop D, DADGAD y las abiertas, el bajo de cinco y de seis cuerdas, la afinación solista del contrabajo, dos scordature del violín), admite las afinaciones que usted defina y compara el sonido con la cuerda más cercana o con una fija. El La de referencia va de 380 a 480 Hz en décimas de hercio, y las notas pueden nombrarse en inglés, a la latina (Do Re Mi) o a la alemana (con H y B). También mide una grabación WAV nota por nota, y hace de diapasón: da una nota que suena hasta que se la detiene. Está en inglés y en español, escrito en Python con PySide6, NumPy y sounddevice, y viene como AppImage, como paquete de Fedora (también en Copr), como wheel o desde el código fuente con Python 3.14 o posterior.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">Un metrónomo con acentos, subdivisiones y tempo marcado a golpes</p>
    <p class="project-role">v0.1.4 · <span class="project-tags"><abbr title="en una ventana">GUI</abbr> · <abbr title="en la terminal, a pantalla completa">TUI</abbr> · <abbr title="en la línea de comandos">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>Un metrónomo con acentos, subdivisiones, siete sonidos y tempo marcado a golpes. Cada golpe cae en su muestra exacta, y una animación marca el pulso.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome para Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>El mismo metrónomo en el teléfono; sigue sonando con la pantalla apagada.</p>
    </div>
    <details>
      <summary>Leer más</summary>
    <p><b>py-metronome</b> es un metrónomo que funciona en una ventana, en la terminal a pantalla completa o como una sola línea en la línea de comandos. El tempo va de 20 a 300 BPM, y se fija con una barra o con las teclas, o marcando el pulso a golpes; a su lado se muestra su indicación italiana (Largo, Andante, Allegro…). Un compás tiene de 1 a 16 pulsos, el primero acentuado o no, y el pulso puede dividirse en corcheas, tresillos o semicorcheas, con un golpe propio, más suave. Tiene siete sonidos (madera, caja china, cencerro, claves, hi-hat, pitido y clic) y un refuerzo del volumen para tocar junto a un instrumento fuerte. Cada golpe cae en su muestra exacta, de modo que a ningún tempo se acumulan errores de redondeo. El pulso se muestra cuando se oye, pues se descuenta el retardo de la tarjeta de sonido, y todo cambio se oye desde el golpe siguiente, sin parar. Una animación acompaña cada pulso: un péndulo, una pelota que rebota, un barrido, un anillo que se llena a lo largo del compás, un destello o el gesto de un director. Un ruido muy débil entre los golpes evita que los auriculares Bluetooth se apaguen, y los golpes pueden también escribirse en un archivo WAV. Está en inglés y en español, escrito en Python con PySide6, NumPy y sounddevice, y viene como AppImage, como paquete de Fedora (también en Copr), como paquete de Debian, como wheel o desde el código fuente con Python 3.14 o posterior.</p>
    <p><b>py-metronome para Android</b> es la versión para Android de <a href="#py-metronome">py-metronome</a>: los mismos golpes, escritos de nuevo en Kotlin, y la misma configuración. Cada golpe se pone en su muestra exacta dentro del sonido que va al altavoz, y no depende de un reloj que el teléfono pueda despertar tarde. De ahí que el tempo no se desvíe a ninguna velocidad, de 20 a 300 BPM. El pulso se muestra cuando sale por el altavoz, también con auriculares Bluetooth, que retrasan el sonido una fracción de segundo. El tempo se fija con − y +, con una barra, escribiéndolo o marcándolo a golpes (cuenta la mediana de los últimos, así que un golpe desigual no lo mueve). Tiene de 1 a 16 pulsos por compás, el primero acentuado o no, corcheas, tresillos o semicorcheas, los siete sonidos del programa de escritorio, un refuerzo del volumen y una animación a la vez: el péndulo de un metrónomo mecánico, una pelota que rebota, un barrido, un anillo que se llena a lo largo del compás, un destello o el gesto del director. Sigue sonando con la pantalla apagada o cuando usted sale de la aplicación, con una notificación que muestra el tempo y tiene un botón Parar, y se detiene cuando se desconectan los auriculares. Con un teclado, las teclas son las del programa de escritorio. El único permiso que pide es el de mostrar esa notificación, y no usa internet. Necesita Android 10 o posterior; el APK firmado está en las versiones publicadas, y la aplicación también puede instalarse, y mantenerse al día, con Obtainium o desde mi <a href="https://nicolasvaughan.org/fdroid/">repositorio de F-Droid</a>.</p>
    </details>
  </li>

  <li class="project" id="py-record">
    <h3><a href="https://github.com/{{ site.github_username }}/py-record">py-record</a></h3>
    <p class="project-tagline">Grabar música en Android tal como llega, sin efectos</p>
    <p class="project-role">v1.1 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-record">GitHub</a></p>
    <p>Una aplicación de Android que graba música con el micrófono del teléfono, o con uno conectado, en WAV o en FLAC sin pérdida, sin ganancia automática, sin efectos y sin compresión.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-record</b> graba música en Android tal como llega al micrófono. Casi todas las aplicaciones de grabación toman el sonido tal como el teléfono lo prepara para una llamada: con una ganancia que sube y baja el nivel, con supresión de ruido y, a veces, con un limitador. py-record le pide a Android la entrada sin procesar, apaga cualquier efecto que siga activo y escribe las muestras sin tocarlas. Debajo de los medidores dice lo que Android hace de verdad: la entrada en uso, su formato y cualquier efecto, con una advertencia si Android convierte la frecuencia de muestreo. Escribe WAV (de 16 o 24 bits, o de 32 bits en coma flotante; RF64 pasados los 4 GB) o FLAC sin pérdida, con un codificador propio, y solo ofrece las frecuencias de muestreo y los canales que acepta la entrada elegida: el micrófono del teléfono, un micrófono o una interfaz de audio USB, el de unos auriculares. Cinco preajustes van de la música en alta calidad a la voz en baja calidad. Los medidores de nivel, en dBFS, marcan el pico y muestran CLIP en rojo cuando una muestra llega al máximo. Un toque empieza a grabar y otro detiene la grabación; si se prefiere, un ajuste obliga a mantener pulsado el botón para detenerla, de modo que un toque fuera de lugar no corte una toma. Sigue grabando con la pantalla apagada, y una grabación interrumpida por un fallo se repara la próxima vez que se abre la aplicación. Desde una lista, las grabaciones se pueden reproducir, renombrar, compartir y borrar. Está en inglés y en español, escrita en Kotlin sin otras bibliotecas, no usa internet y necesita Android 10 o posterior; el APK firmado está en las versiones publicadas, y la aplicación también puede instalarse, y mantenerse al día, con Obtainium o desde mi <a href="https://nicolasvaughan.org/fdroid/">repositorio de F-Droid</a>.</p>
    </details>
  </li>

  <li class="project" id="py-tagger">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tagger">py-tagger</a></h3>
    <p class="project-tagline">Editar las etiquetas de los archivos de música en Android, nunca su sonido</p>
    <p class="project-role">v1.1 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-tagger">GitHub</a></p>
    <p>Una aplicación de Android que edita las etiquetas de los archivos de música (MP3, M4A, FLAC, Ogg Vorbis y Opus), de uno o de muchos a la vez, carátulas incluidas, sin tocar nunca su sonido.</p>
    <details>
      <summary>Leer más</summary>
    <p><b>py-tagger</b> edita en Android las etiquetas de los archivos de música: MP3 (ID3v2, e ID3v1 donde el archivo ya lo tiene), M4A (AAC y ALAC), FLAC, Ogg Vorbis y Opus. Un editor de etiquetas escribe en archivos que muchas veces no tienen reemplazo. Por eso py-tagger lee y escribe las etiquetas con código propio, con un lector y un escritor para cada formato, y deja el audio donde está siempre que las etiquetas nuevas quepan en el espacio de las viejas. Después de cada guardado vuelve a leer el archivo y comprueba que el sonido sea el mismo, bit a bit; si no lo es, deja el archivo como estaba. El último guardado también se puede deshacer. Recorre una carpeta que usted elige una sola vez, y abre también los archivos que le envían otras aplicaciones. Edita los campos de siempre y una docena más (compositor, director, BPM, ISRC, letra…), con varios valores en un campo, y la carátula, que incrusta tal como está. Una vista avanzada muestra todas las etiquetas de un archivo con la clave de su formato, para editarlas, borrarlas o añadir otras, y conserva las que no conoce. Puede editar varios archivos juntos y numerar sus pistas en el orden de la lista. Las etiquetas pueden tomarse del nombre del archivo, o los nombres hacerse con las etiquetas, según un patrón como <code>%track% - %artist% - %title%</code> y con una vista previa. Antes de cada guardado muestra la lista de los cambios. Escribe las etiquetas de MP3 como ID3v2.3 o 2.4. Desde la versión 1.1 pueden seleccionarse carpetas enteras como si fueran archivos, buscar y reemplazar en las etiquetas, copiarlas de un archivo a otros o llenar unos campos con otros. También se pueden renombrar carpetas con las etiquetas de sus archivos y escribir listas de reproducción <code>.m3u</code>. Está en inglés y en español, escrita en Kotlin sin otras bibliotecas, no usa internet y necesita Android 10 o posterior; el APK firmado está en las versiones publicadas, y la aplicación también puede instalarse, y mantenerse al día, con Obtainium o desde mi <a href="https://nicolasvaughan.org/fdroid/">repositorio de F-Droid</a>.</p>
    </details>
  </li>
</ul>
