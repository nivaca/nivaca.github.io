---
layout: page
ref: coding-audio
title: Music and audio
permalink: /coding/audio/
description: "Programs by Nicolás Vaughan for musicians and for sound: playing music slower, tuning, keeping time, recording and tagging."
---

These programs came from playing music: learning a piece by ear, tuning, keeping time, recording a take and putting the files in order. Some run on the desktop, some on Android, a few on both. They are all in English and Spanish, and their code is on [GitHub](https://github.com/{{ site.github_username }}); the other programs are on [the Coding page]({{ "/coding/" | relative_url }}).

<h2 class="visually-hidden">The programs</h2>

<ul class="projects project-grid">
  <li class="project" id="py-slowdown">
    <h3><a href="https://github.com/{{ site.github_username }}/py-slowdown">py-slowdown</a></h3>
    <p class="project-tagline">Play music slower or faster without changing its pitch</p>
    <p class="project-role">v2.4.3 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · Android · Firefox</span> · <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a></p>
    <p>Plays music slower or faster without changing its pitch, for practising a piece and learning it by ear. It has loops and a count-in, finds the note of a passage, and opens the audio of YouTube videos (also from Firefox, with its own extension). There is an Android version that opens the same files.</p>
    <p><a class="button button-primary" href="{{ "/coding/py-slowdown/" | relative_url }}"><i class="fas fa-info-circle" aria-hidden="true"></i> More about it</a></p>
  </li>

  <li class="project" id="py-tuner">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tuner">py-tuner</a></h3>
    <p class="project-tagline">An accurate tuner for strings, with a needle and a strobe</p>
    <p class="project-role">v0.7.1 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-tuner">GitHub</a></p>
    <p>A tuner for guitar, bass, double bass and violin, or chromatic, with a needle and a strobe. It finds the fundamental from all the harmonics, so it tunes well even a low string heard through a small microphone.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-tuner</b> is a tuner for guitar, bass, double bass and violin, with a chromatic mode for any other instrument. It shows a needle with the in-tune zone in green, a strobe of three bands, or both, and it runs in a window, in a full-screen terminal or as a single line on the command line. It finds the fundamental from all the harmonics of the string, with their inharmonicity, so it reads a low string well even when a small microphone hardly picks up its fundamental. On a steady string the reading stays within about a tenth of a cent, even with some noise. It knows the usual tunings and others (Drop D, DADGAD and the open tunings, the five- and six-string bass, the solo tuning of the double bass, two scordature of the violin), takes your own tunings, and compares the sound with the nearest string or with a locked one. The reference A can be set from 380 to 480 Hz in tenths of a hertz, and the notes can be named in English, Latin (Do Re Mi) or German (with H and B). It can also measure a WAV recording note by note, and sound a tuning fork, a note that goes on until it is stopped. It is in English and Spanish, and is written in Python with PySide6, NumPy and sounddevice. It comes as an AppImage, as a Fedora package (also in Copr), as a wheel, or from the source with Python 3.14 or later.</p>
    </details>
  </li>

  <li class="project" id="py-metronome">
    <h3><a href="https://github.com/{{ site.github_username }}/py-metronome">py-metronome</a></h3>
    <p class="project-tagline">A metronome with accents, subdivisions and tap tempo</p>
    <p class="project-role">v0.1.4 · <span class="project-tags"><abbr title="in a window">GUI</abbr> · <abbr title="in a full-screen terminal">TUI</abbr> · <abbr title="on the command line">CLI</abbr></span> · <a href="https://github.com/{{ site.github_username }}/py-metronome">GitHub</a></p>
    <p>A metronome with accents, subdivisions, seven sounds and tap tempo. Each click falls on its exact sample, and an animation shows the beat.</p>
    <div class="project-companion" id="py-metronome-android">
      <h4><a href="https://github.com/{{ site.github_username }}/py-metronome-android">py-metronome for Android</a></h4>
      <p class="project-role">v1.3 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-metronome-android">GitHub</a></p>
      <p>The same metronome on the phone; it keeps playing with the screen off.</p>
    </div>
    <details>
      <summary>Read more</summary>
    <p><b>py-metronome</b> is a metronome that runs in a window, in a full-screen terminal or as a single line on the command line. The tempo goes from 20 to 300 BPM. It is set with a slider or the keys, or tapped with the beat, and its Italian marking (Largo, Andante, Allegro…) is shown beside it. A bar has from 1 to 16 beats, the first one accented or not, and the beat can be divided into eighths, triplets or sixteenths, which have a softer click. It has seven sounds (wood, woodblock, cowbell, claves, hi-hat, beep and click) and a boost for playing over a loud instrument. Each click falls on its exact sample, so that no rounding error accumulates at any tempo. The beat is shown when it is heard, taking into account the delay of the sound card, and every change is heard from the next click, without stopping. An animation goes with the beat: a pendulum, a bouncing ball, a sweep, a ring that fills through the bar, a flash or a conductor’s beat pattern. A very faint noise between the clicks keeps Bluetooth headphones from falling silent, and the clicks can also be written to a WAV file. It is in English and Spanish, and is written in Python with PySide6, NumPy and sounddevice. It comes as an AppImage, a Fedora package (also in Copr), a Debian package, a wheel, or from the source with Python 3.14 or later.</p>
    <p><b>py-metronome for Android</b> is the Android version of <a href="#py-metronome">py-metronome</a>, with the same clicks, written again in Kotlin, and the same settings. Each click is placed at its exact sample in the sound that goes to the speaker, and does not depend on a clock that the phone may wake late. Hence the tempo does not drift at any speed from 20 to 300 BPM. The beat is shown when it leaves the speaker, also through Bluetooth headphones, which delay the sound by a fraction of a second. The tempo is set with − and +, a slider, by typing it or by tapping with the beat (the median of the last taps, so one uneven tap does not move it). It has from 1 to 16 beats in a bar, the first accented or not, eighths, triplets or sixteenths, the seven sounds of the desktop program, a volume boost, and one animation at a time: the pendulum of a mechanical metronome, a bouncing ball, a sweep, a ring that fills through the bar, a flash or a conductor’s pattern. It keeps playing when the screen is off or you leave the app, with a notification that shows the tempo and has a Stop button, and it stops when the headphones are disconnected. With a keyboard, the keys are those of the desktop program. The only permission it asks for is to show that notification, and it does not use the internet. It needs Android 10 or later; the signed APK is in the releases, and the app can also be installed, and kept up to date, with Obtainium or from my <a href="https://nicolasvaughan.org/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>

  <li class="project" id="py-record">
    <h3><a href="https://github.com/{{ site.github_username }}/py-record">py-record</a></h3>
    <p class="project-tagline">Records music on Android as it comes, with no effects</p>
    <p class="project-role">v1.1 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-record">GitHub</a></p>
    <p>An Android app that records music from the phone’s microphone, or from one plugged in, in WAV or lossless FLAC, with no automatic gain, no effects and no compression.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-record</b> records music on Android as it reaches the microphone. Most recording apps take the sound as the phone prepares it for a call: with a gain that moves the level up and down, with noise suppression, and sometimes with a limiter. py-record asks Android for the unprocessed input, turns off any effect still on, and writes the samples without touching them. Under the meters it says what Android really does: the input in use, its format and any effect, with a warning if Android converts the sample rate. It writes WAV (16-bit, 24-bit or 32-bit float, RF64 past 4 GB) or lossless FLAC, with its own encoder, and offers only the sample rates and channels that the chosen input takes: the phone’s microphone, a USB microphone or audio interface, a headset. Five presets go from HQ music to LQ voice. The level meters, in dBFS, mark the peak and show CLIP in red when a sample reaches full scale. A touch starts recording and another one stops it; if you prefer, a setting makes you hold the button to stop, so that a touch in the wrong place does not cut a take. It keeps recording with the screen off, and a recording cut short by a failure is repaired the next time the app opens. From the list of recordings you can play, rename, share and delete them. It is in English and Spanish, written in Kotlin with no other library, does not use the internet, and needs Android 10 or later. The signed APK is in the releases, and the app can also be installed, and kept up to date, with Obtainium or from my <a href="https://nicolasvaughan.org/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>

  <li class="project" id="py-tagger">
    <h3><a href="https://github.com/{{ site.github_username }}/py-tagger">py-tagger</a></h3>
    <p class="project-tagline">Edits the tags of music files on Android, never their sound</p>
    <p class="project-role">v1.1 · <span class="project-tags">Android</span> · <a href="https://github.com/{{ site.github_username }}/py-tagger">GitHub</a></p>
    <p>An Android app that edits the tags of music files (MP3, M4A, FLAC, Ogg Vorbis and Opus), one or many at once, covers included, and never touches their sound.</p>
    <details>
      <summary>Read more</summary>
    <p><b>py-tagger</b> edits the tags of music files on Android: MP3 (ID3v2, and ID3v1 where a file already has it), M4A (AAC and ALAC), FLAC, Ogg Vorbis and Opus. A tag editor writes into files that are often irreplaceable. So py-tagger reads and writes the tags with its own code, with one reader and one writer for each format, and leaves the audio where it is whenever the new tags fit in the place of the old ones. After each save it reads the file again and checks that the sound is the same as before, bit for bit; if it is not, it puts the file back as it was. The last save can also be undone. It browses a folder that you choose once, and also opens the files that other apps send it. It edits the usual fields and a dozen more (composer, conductor, BPM, ISRC, lyrics…), with several values in a field, and the cover, embedded as it is. An advanced view shows every tag of a file under the key of its format, to edit, delete or add; the tags that the app does not know are kept. Several files can be edited together, and their tracks numbered in the order of the list. The tags can be taken from the file names, or the names made from the tags, with a pattern such as <code>%track% - %artist% - %title%</code> and a preview. Before each save it shows the list of the changes. MP3 tags are written as ID3v2.3 or 2.4. Since version 1.1 you can select whole folders, find and replace in the tags, copy them from one file to others, or fill them from other fields. Folders can also be renamed from the tags of their files, and it writes <code>.m3u</code> playlists. It is in English and Spanish, written in Kotlin with no other library, does not use the internet, and needs Android 10 or later. The signed APK is in the releases, and the app can also be installed, and kept up to date, with Obtainium or from my <a href="https://nicolasvaughan.org/fdroid/">F-Droid repository</a>.</p>
    </details>
  </li>
</ul>
