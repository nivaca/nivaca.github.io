---
layout: page
ref: py-slowdown
title: py-slowdown
subtitle: Play music slower or faster without changing its pitch, on the desktop and on Android
permalink: /coding/py-slowdown/
description: py-slowdown, a player by Nicolás Vaughan that changes the speed of music without changing its pitch, on Linux, Windows, macOS and Android; how to install it, and its versions.
---

py-slowdown plays audio slower or faster without changing its pitch. It is made for music: for practising a piece and learning it by ear, by hearing a passage again and again at a speed you can follow. The file is shown as a waveform, the usual player controls move through it, and bookmarks keep the places to which you want to return. The audio of a YouTube video can be opened from its link, or sent from Firefox. Its other functions, such as the count-in, the tempo or the pitch in semitones, are meant for musicians, and not for transcribing speech. It runs on Linux, Windows and macOS, and Slowdown, its Android version, does most of the same on a phone.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-slowdown/releases"><i class="fas fa-download" aria-hidden="true"></i> Downloads</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/slowdown-android/releases"><i class="fab fa-android" aria-hidden="true"></i> Android app</a>
</div>

<dl class="facts">
  <dt>Version</dt><dd>2.4.3 (28 December 2026); Slowdown for Android 2.3 (13 December 2026)</dd>
  <dt>Programs</dt><dd>a window for Linux, Windows and macOS; an app for Android</dd>
  <dt>Engine</dt><dd>the Rubber Band Library, with its R3 engine, the one of highest quality</dd>
  <dt>Interface</dt><dd>English and Spanish</dd>
  <dt>Needs</dt><dd>nothing else, with the installers and packages (they bring their own Python, Qt, FFmpeg and Rubber Band); yt-dlp, only to open YouTube videos; from the source, Python 3.14 or later and the Rubber Band Library; on a phone, Android 12 or later on a 64-bit ARM device</dd>
  <dt>Licence</dt><dd>GNU General Public License, version 3 or later</dd>
  <dt>Code</dt><dd>py-slowdown on <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a>; Slowdown for Android on <a href="https://github.com/{{ site.github_username }}/slowdown-android">GitHub</a></dd>
</dl>

<figure class="screenshot">
  <img src="{{ "/images/py-slowdown/main_en.webp" | relative_url }}" alt="The window of py-slowdown, with a recording at 75% and two bookmarks, Second verse and Guitar solo" loading="lazy">
  <figcaption>A recording at 75%, with two bookmarks.</figcaption>
</figure>

## What it does

It opens audio files and the sound of video files: MP3, M4A, MP4, FLAC, WAV, AIFF, Ogg, Opus, WMA and whatever else FFmpeg reads. The file appears as a waveform with a time ruler, where a click moves the position and the wheel scrolls and zooms. A long file can be played while it is still being read, and the second time its whole waveform appears at once.

File &gt; Open from YouTube takes the link of a video on YouTube or YouTube Music, downloads its audio with [yt-dlp](https://github.com/yt-dlp/yt-dlp), a separate program that the packages recommend, and opens it; pressing Ctrl+V after copying a link, or dropping a link on the window, does the same. The audio is kept as YouTube sends it, Opus or AAC, in a folder of your choice, and a video already downloaded opens from there at once. In Settings &gt; YouTube… you can lend yt-dlp the account of a browser signed in to YouTube (Firefox or Google Chrome), without giving a password. Videos that need an account then open too, and with Premium the audio is better.

A Firefox extension, “Open in py-slowdown”, adds *Open in py-slowdown* to the menu of a link to a YouTube video and to that of the page of a video, and a button that opens the video shown in the tab. The link goes to the window already open, or to a new one; `py-slowdown LINK` does the same from the command line. The extension comes with each release from 2.3.0 on, signed by Mozilla, and needs a small bridge, which the RPM and the .deb install for everyone and `py-slowdown firefox-bridge install` installs for one user. It works with Firefox from the distribution’s packages or from Mozilla, not with the Snap or the Flatpak, which cannot start programs outside their box.

The speed goes from 0.25× to 3× and can be changed while it plays, on a knob or from your own list of speeds (50%, 75%, 100%…). The stretching is done by the [Rubber Band Library](https://breakfastquay.com/rubberband/), with its R3 engine, called through a small binding of its own; at 1× the file is played as it is, sample for sample, without going through Rubber Band. A lighter quality, which needs half the processor, or the older R2 engine, with crisper attacks, can be chosen instead. The pitch moves up or down on two knobs, in semitones (−12 to +12) and in cents (−50 to +50, to tune a recording to an instrument), without changing the speed. A voice or an instrument can keep its formants, and thus its timbre.

A pause takes the position back to where playing started, so that Space plays the same passage again. A selection repeats endlessly and without a gap, at any speed: the end of the passage runs into its start through a short fade. Selections can be kept as loops with a name. Bookmarks, each with a label, are added at the playing position or anywhere on the waveform, listed in a side panel and exported as text.

It has a few more tools for working on a piece:

- **Hear** plays one part of the mix: one channel, the two in one, the mix without its centre (where the voice and the solo usually are), only the bass, or everything but the bass. A five-band equaliser, from 60 Hz to 12 kHz, raises or lowers each band on its own knob.
- **Count-in** gives a metronome’s clicks before playing. Their tempo can follow the speed, and can be measured by tapping with the beat. If you mark the first beat of the recording, it comes in on the nearest beat, wherever playing starts.
- **Export the audio** saves the recording, or the selection, as it sounds (at the chosen speed and pitch and, if you wish, with the chosen way of hearing it), as WAV, FLAC, MP3 or Opus.
- **Notes** finds the main note of a passage, with its cents and the spectrum of the selection; follows its pitch note by note, drawn as a curve over the waveform, with the pitch detector of [py-tuner]({{ "/coding/audio/" | relative_url }}#py-tuner); and sounds a reference tone, alone or with a chord on it. A4 can be set from 415 to 446 Hz.

For each file it remembers its bookmarks, its loops, the point where you left it and how it was played, and goes on from there the next time. All this is also written in a file with the recording’s name and the extension `.slx`, beside it or in a folder you choose, so that it travels with the recording; opening the `.slx` opens the recording. It also opens the files of Transcribe! (`.xsc`), with their sections as bookmarks, their loops, their first beat and tempo, and their speed. Everything can be done from the keyboard, and the keys can be changed, also for a foot pedal that sends keys.

## On Android

[Slowdown for Android](https://github.com/{{ site.github_username }}/slowdown-android) (version 2.3) is the same program for a phone. It has the same engine, reads and writes the same `.slx` files, and its window has the layout and the colours of py-slowdown: the waveform, the player’s buttons, the knobs of the speed, the volume and the pitch, and the panel of the bookmarks and the loops. A tap on the waveform moves the position, dragging scrolls, and pinching zooms around the fingers. It changes the speed and the pitch as the desktop program does, repeats a selection or the whole file without a gap, keeps loops and bookmarks with names, and remembers how each file was played. MP3, FLAC, WAV and AIFF are decoded by the app itself, a five-minute song in half a second, and so are AAC and Opus, the audio that YouTube sends. Other formats are decoded by Android’s codecs, more slowly. A keyboard or a foot pedal works with the keys of py-slowdown, and the play button of headphones plays and pauses. Its tab Notes finds the note, follows the pitch and sounds the reference tone, as the desktop program does.

Since version 1.2 it also has the count-in, the ways of hearing and the export of the audio (as WAV or M4A), plays on with the screen off, and its `.slx` files can be exported and loaded, or kept in a folder of your choice, beside the recordings. Since 2.0 it opens YouTube videos too: share a video from the YouTube app or the browser and choose Slowdown, or use Menu &gt; Open from YouTube after copying a link. yt-dlp comes inside the app, and Menu &gt; Update yt-dlp brings its newest release, since YouTube changes often. It is the only reason why the app asks for the Internet permission. Unlike the desktop program, it cannot use your account. Menu &gt; Open a recent recording lists the last ones opened. It is written in Kotlin, with the sound engine in C++, and needs Android 12 or later on a 64-bit ARM device. It can be installed from its [releases on GitHub](https://github.com/{{ site.github_username }}/slowdown-android/releases), with [Obtainium](https://github.com/ImranR98/Obtainium), or from my own F-Droid repository, [nicolasvaughan.org/fdroid](https://nicolasvaughan.org/fdroid/); all three use the same signed APK, so any one of them updates the others.

## Installing it

Every release is signed, and is on [GitHub](https://github.com/{{ site.github_username }}/py-slowdown/releases). The installers carry everything the program needs.

| System | How |
|---|---|
| Windows, macOS | an installer built on that system from the source, with `tools/bundle-installer.py` (the README says how) |
| Fedora | `sudo dnf copr enable nivaca/py-slowdown`, then `sudo dnf install py-slowdown` |
| Debian 12, Ubuntu 22.04 and later | the `.deb` of a release, or my signed APT repository, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Any Linux | an installer (`.run`), or an AppImage, which need not be installed |
| Firefox | the extension of a release (`py-slowdown-firefox-VERSION.xpi`), opened in Firefox, with the bridge (see above) |
| Android 12 or later | the app, from its releases, Obtainium or F-Droid (see above) |
| From the source | Python 3.14 or later and the Rubber Band Library: `uv run py-slowdown`, or `install/install.sh` on Linux and macOS |

An installer built this way is not signed by Microsoft or Apple, so the first time the system asks whether to open it; the README says what to do.

## Documentation

- The user manual, in PDF: [English](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_en.pdf), [Spanish](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_es.pdf); `man py-slowdown` once the RPM or the Debian package is installed.
- The README, which explains everything at length, with the keyboard shortcuts and the place where each thing is kept: [English](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README.md), [Spanish](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README_es.md); that of the Android app: [English](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README.md), [Spanish](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README_es.md).
- [How py-slowdown was made](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/DESCRIPTION.md), and the changelogs of [py-slowdown](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG.md) and of [the Android app](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/CHANGELOG.md).

## Versions

These are the main steps, from the first version to the present one. The [changelog](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG.md) has every version.

<ul class="history">
  <li><span class="when">0.1.0<br>24 Nov. 2026</span><span>The first version: the waveform, the usual controls, the speed from 0.25× to 3× by Rubber Band, bookmarks, an interface in English and Spanish; a signed RPM, an AppImage and a Debian package.</span></li>
  <li><span class="when">0.2.0</span><span>Installers for Windows, macOS and any Linux; repeating a selection without a gap; the count-in.</span></li>
  <li><span class="when">1.0.0</span><span>The first stable version: the pitch in semitones; tapping the tempo; the recording’s first beat; reopening the last file.</span></li>
  <li><span class="when">1.1.0</span><span>Exporting the audio; hearing one part of the mix; keeping the formants; loops; your own keyboard shortcuts; each file as it was played; files read several times faster.</span></li>
  <li><span class="when">1.2.0</span><span>The settings of each recording in a separate file, beside it; your own speeds; a choice of playback quality; menus Hear and Count-in.</span></li>
  <li><span class="when">1.3.0, 1.3.1</span><span>A pause goes back to where playing started; the pitch in semitones and cents, on two knobs; the first beat as a bookmark; the <code>.slx</code> files, opened by the program.</span></li>
  <li><span class="when">Android 1.0<br>25 Nov.</span><span>Slowdown for Android, the window of py-slowdown 1.3 for a phone, with the same engine and the same <code>.slx</code> files.</span></li>
  <li><span class="when">1.4.0</span><span>Knobs for the speed and the volume; a five-band equaliser, in a side panel, Sound; the loops on the waveform; a clock of bars and beats; a compact mode; a start screen; icons of the program’s own.</span></li>
  <li><span class="when">Android 1.1, 1.2</span><span>The language chosen apart from the phone’s; the <code>.slx</code> files exported and loaded, also in a folder of your choice; playing with the screen off; the count-in, the ways of hearing and exporting the audio, as in py-slowdown.</span></li>
  <li><span class="when">1.5.0–1.6.1<br>25–26 Nov.</span><span>Selecting the whole file (Ctrl+A); the files of Transcribe! (<code>.xsc</code>) opened, with their sections, loops and tempo, and a script to convert many at once; the tempo shown while tapping.</span></li>
  <li><span class="when">1.7.0–1.9.0<br>26 Nov.</span><span>Play from the last pause; a <code>.slx</code> whose recording is in two places asks which to open; Import .xsc gone from the menu (the files of Transcribe! still opened with File &gt; Open); dragging on the waveform selects; a menu Notes, with the note of a passage and a reference tone.</span></li>
  <li><span class="when">Android 1.3–1.5<br>26 Nov.</span><span>What py-slowdown 1.4 to 1.7 gained, where a phone can have it: the equaliser, the loops on the waveform, a start screen, the clock of bars and beats, a menu on every knob; a pause goes back to where playing started; the files of Transcribe! read, and then no longer.</span></li>
  <li><span class="when">2.0.0<br>27 Nov.</span><span>The pitch of a passage followed note by note and drawn as a curve over the waveform, with the pitch detector of py-tuner; the note found measured to hundredths of a cent; the spectrum of the selection.</span></li>
  <li><span class="when">2.1.0, 2.1.1<br>29 Nov.</span><span>Larger controls, for a screen seen from the music stand or a touch screen; a speedometer on the button of the speeds.</span></li>
  <li><span class="when">Android 1.6–1.8<br>29 Nov.</span><span>The tab Notes of py-slowdown 1.9 and 2.0, with a reference tone that goes on with the screen locked; larger controls; the speedometer.</span></li>
  <li><span class="when">2.1.2; Android 1.9<br>1 Dec.</span><span>Releases of the program and of the Android app on GitHub only.</span></li>
  <li><span class="when">2.2.0, 2.3.0<br>7 Dec.</span><span>File &gt; Open from YouTube, the audio of a video from its link, with yt-dlp, also with the account of Firefox or Google Chrome; the Firefox extension “Open in py-slowdown”, signed by Mozilla; a link sent to the window already open.</span></li>
  <li><span class="when">Android 2.0–2.2<br>7–8 Dec.</span><span>Open from YouTube, also from Share in the YouTube app, with yt-dlp inside the app; AAC and Opus decoded by the app itself, and downloads five times faster; Open a recent recording.</span></li>
  <li><span class="when">2.3.1<br>9 Dec.</span><span>The installer for Linux and macOS written in Python.</span></li>
  <li><span class="when">2.4.0–2.4.3<br>14–28 Dec.</span><span>Equalizer &gt; Presets &gt; Rename a preset, for your own presets; the same in Slowdown for Android 2.3.</span></li>
</ul>
