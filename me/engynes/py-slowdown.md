---
layout: page
ref: py-slowdown
title: py-slowdown
subtitle: Pleyen muſyk more ſlowely or more ſwiftly wiþouten chaungynge of þe heiȝte of þe ſoun, on þe computour and on Android
permalink: /me/engynes/py-slowdown/
description: py-slowdown, a pleyere maad by Nicolás Vaughan þat chaungeþ þe ſpede of muſyk wiþouten chaungynge of þe heiȝte of þe ſoun, on Linux, Windows, macOS and Android; how to ſetten it vp, and his verſiouns.
---

py-slowdown pleyeþ ſoun more ſlowely or more ſwiftly, wiþouten chaungynge of þe heiȝte of þe ſoun. It is maad for muſyk: for to ſtudien a pece and lernen it by ere, herynge a paſſage aȝeyn and aȝeyn at a ſpede þat oon may folwen. Þe file is ſhewed as a figure of þe wawes, þe vſuel botouns of a pleyere moeuen þurgh it, and merkes kepen þe places þat oon wol come aȝeyn to. Þe ſoun of a video of YouTube may be opened from his lynk, or ſent from Firefox. Þat which it makeþ biſides pleyynge, as þe countynge bifore, þe temps or þe heiȝte in ſemitones, is ment for mynſtrales; it is no tole for to writen doun ſpeche. It renneþ on Linux, Windows and macOS, and Slowdown, his verſioun for Android, dooþ mooſt of þe ſame on a telephoun.

<div class="buttons">
  <a class="button button-primary" href="https://github.com/{{ site.github_username }}/py-slowdown/releases"><i class="fas fa-download" aria-hidden="true"></i> Drawen doun</a>
  <a class="button" href="https://github.com/{{ site.github_username }}/slowdown-android/releases"><i class="fab fa-android" aria-hidden="true"></i> Engyn for Android</a>
</div>

<dl class="facts">
  <dt>Verſioun</dt><dd>2.3.0 (þe .vii. day of Decembre, .mmxxvi.); Slowdown for Android 2.2 (þe .viii. day of Decembre, .mmxxvi.)</dd>
  <dt>Engynes</dt><dd>a wyndowe for Linux, Windows and macOS; an engyn for Android</dd>
  <dt>Gyn</dt><dd>þe librarie Rubber Band, wiþ his gyn R3, þat of þe hieſte qualitee</dd>
  <dt>Interface</dt><dd>Engliſſh and Spaigniſſh</dd>
  <dt>Nedeþ</dt><dd>noþyng elles, wiþ þe ſetteres vp and þe pakkes (þei bryngen hir owene Python, Qt, FFmpeg and Rubber Band); yt-dlp, oonly for to opene videos of YouTube; from þe ſources, Python 3.14 or later and þe librarie Rubber Band; on a telephoun, Android 12 or later on an ARM inſtrument of 64 bits</dd>
  <dt>Licence</dt><dd>GNU General Public License, verſioun 3 or later</dd>
  <dt>Code</dt><dd>py-slowdown on <a href="https://github.com/{{ site.github_username }}/py-slowdown">GitHub</a>; Slowdown for Android on <a href="https://github.com/{{ site.github_username }}/slowdown-android">GitHub</a></dd>
</dl>

<figure class="screenshot">
  <img src="{{ "/images/py-slowdown/main_en.webp" | relative_url }}" alt="Þe wyndowe of py-slowdown, wiþ a recordynge at 75% and two merkes, Second verse and Guitar solo" loading="lazy">
  <figcaption>A recordynge at 75%, wiþ two merkes (þe interface in Engliſſh).</figcaption>
</figure>

## What it dooþ

It openeþ files of ſoun and þe ſoun of files of video: MP3, M4A, MP4, FLAC, WAV, AIFF, Ogg, Opus, WMA and what ſo elles FFmpeg redeþ. Þe file ſheweþ hym as a figure of þe wawes wiþ a rule of tyme, where a clik moeueþ þe place and þe whele rolleþ it forþ and bryngeþ it neer or ferre; a long file may be pleyed whil it is ȝit in redynge, and þe ſecounde tyme his hool figure of þe wawes is þere at ones.

File &gt; Open from YouTube takeþ þe lynk of a video on YouTube or YouTube Music, draweþ doun his ſoun wiþ [yt-dlp](https://github.com/yt-dlp/yt-dlp), a ſeparat engyn þat þe pakkes recomaunden, and openeþ it; Ctrl+V wiþ a lynk ycopied, or a lynk lat falle on þe wyndowe, dooþ þe ſame. Þe ſoun is kept as YouTube ſendeþ it, Opus or AAC, in a folder of youre choys, and a video ones drawen doun openeþ from þere anon. Settings &gt; YouTube… may lene to yt-dlp þe acount of a browſer þat is entred by name in YouTube, Firefox or Google Chrome, wiþouten axynge of a ſecree word: videos þat neden an acount þanne openen alſo, and wiþ Premium þe ſoun is bettre.

An extenſioun of Firefox, “Open in py-slowdown”, addeþ *Open in py-slowdown* to þe rolle of a lynk to a video of YouTube and to þat of þe page of a video, and a botoun þat openeþ þe video ſhewed in þe tablet. Þe lynk gooþ to þe wyndowe þat is open al redy, or to a newe; `py-slowdown LINK` dooþ þe ſame from þe lyne of comaundementz. Þe extenſioun comeþ wiþ euery edicioun from 2.3.0 forþ, ſigned by Mozilla, and nedeþ a litel brigge, which þe RPM and þe .deb ſetten vp for alle and `py-slowdown firefox-bridge install` ſetteþ vp for oon vſere. It werkeþ wiþ Firefox from þe pakkes of þe diſtribucioun or from Mozilla, nat wiþ þe Snap or þe Flatpak, whiche may nat ſtarten engynes out of hir box.

Þe ſpede gooþ from 0.25× to 3× and may be chaunged whil it pleyeþ, on a knoppe or from a liſte of ſpedes of youre owene (50%, 75%, 100%…). Þe ſtretchynge is doon by þe [librarie Rubber Band](https://breakfastquay.com/rubberband/), wiþ his gyn R3, cleped þurgh a ſmal byndynge þat py-slowdown haþ of his owene; at 1× þe file is pleyed as it is, ſample for ſample, wiþouten paſſynge þurgh Rubber Band. A liȝter qualitee, þat nedeþ half þe proceſſour, or þe elder gyn R2, wiþ clerer bigynnynges of þe notes, may be choſen in ſtede. Þe heiȝte of þe ſoun moeueþ vp or doun on two knoppes, in ſemitones (−12 to +12) and in cents (−50 to +50, for to tempren a recordynge to an inſtrument), wiþouten chaungynge of þe ſpede, and a vois or an inſtrument may kepen his formantes, and ſo þe colour of his ſoun.

A pauſe bryngeþ þe place aȝeyn to þere as pleyynge bigan, ſo þat Space pleyeþ þe ſame paſſage eft. A ſeleccioun repeteþ wiþouten ende and wiþouten gappe, þe ende of þe paſſage rennynge into his bigynnynge þurgh a ſhort fadynge, at any ſpede, and ſelecciouns may be kept as cercles wiþ a name. Merkes, ech wiþ a title, ben ſet at þe place þat pleyeþ or any where on þe figure of þe wawes, writen in a liſte in a panel at þe ſyde, and ſent out as text.

For to werken on a pece it haþ a fewe mo toles:

- **Hear** pleyeþ oo part of þe medlee: oon chanel, þe two in oon, þe medlee wiþouten his myddel (þere as þe vois and þe ſolo ben mooſt comunly), oonly þe baſſe, or al ſaue þe baſſe. A temprour of fyue bandes (equalizer), from 60 Hz to 12 kHz, reyſeþ or loweþ ech bande on his owene knoppe.
- **Count-in** ȝeueþ þe cliks of a metronome bifore pleyynge. Hir temps may folwen þe ſpede, and may be meſured by tappynge wiþ þe beet. Whan þe firſte beet of þe recordynge is ymarked, þe recordynge comeþ in on þe nexte beet, where ſo euere pleyynge bigynneþ.
- **Export the audio** ſaueþ þe recordynge, or þe ſeleccioun, as it ſowneþ (at þe ſpede and þe heiȝte choſen, and as it is herd, ȝif it be axed), as WAV, FLAC, MP3 or Opus.
- **Notes** fyndeþ þe principal note of a paſſage, wiþ his cents and þe ſpectre of þe ſeleccioun; folweþ his heiȝte note by note, drawen as a crooked lyne ouer þe figure of þe wawes, wiþ þe fyndere of heiȝte of [py-tuner]({{ "/me/engynes/" | relative_url }}#py-tuner); and ſowneþ a note to tempren by, allone or wiþ an acord on it. A4 may be ſet from 415 to 446 Hz.

For ech file it remembreþ his merkes, his cercles, þe poynt where it was left and how it was pleyed, and gooþ on from þere þe nexte tyme. Al þat is eek writen in a file wiþ þe name of þe recordynge and þe extenſioun `.slx`, biſyde it or in a folder choſen, ſo þat it trauaileþ wiþ þe recordynge; who ſo openeþ þe `.slx` openeþ þe recordynge. Files of Transcribe! (`.xsc`) ben opened alſo, wiþ hir ſecciouns as merkes, hir cercles, hir firſte beet and temps, and hir ſpede. Euery þing may be doon from þe keyborde, and þe keyes may be chaunged, alſo for a pedal of þe foot þat ſendeþ keyes.

## On Android

[Slowdown for Android](https://github.com/{{ site.github_username }}/slowdown-android) (verſioun 2.2) is þe ſame engyn for a telephoun. It haþ þe ſame gyn, redeþ and writeþ þe ſame `.slx` files, and his wyndowe is ordeyned and coloured lyk þat of py-slowdown: þe figure of þe wawes, þe botouns of þe pleyere, þe knoppes of þe ſpede, of þe ſtrengþe of þe ſoun and of þe heiȝte, and þe panel of þe merkes and þe cercles. A touche on þe figure of þe wawes moeueþ þe place, drawynge rolleþ it forþ, and pynchynge bryngeþ it neer or ferre aboute þe fyngres. It chaungeþ þe ſpede and þe heiȝte as þe engyn of þe computour chaungeþ hem, repeteþ a ſeleccioun or þe hool file wiþouten gappe, kepeþ cercles and merkes wiþ names, and remembreþ how ech file was pleyed. MP3, FLAC, WAV and AIFF ben decoded by þe engyn itſelf, a ſong of fyue mynutes in half a ſecounde, and ſo ben AAC and Opus, þe ſoun þat YouTube ſendeþ; oþer formes by þe codecs of Android, more ſlowely. A keyborde or a pedal of þe foot werkeþ wiþ þe keyes of py-slowdown, and þe botoun of pleyynge of þe heedphones pleyeþ and pauſeþ. His tablet Notes fyndeþ þe note, folweþ þe heiȝte and ſowneþ þe note to tempren by, as þe engyn of þe computour dooþ alſo.

Siþ verſioun 1.2 it haþ alſo þe countynge bifore, þe weyes of herynge and þe ſendynge out of þe ſoun (as WAV or M4A), pleyeþ on wiþ þe ſcreene derk, and his `.slx` files may be ſent out and taken in, or kept in a folder of youre choys, biſyde þe recordynges. Siþ 2.0 it openeþ videos of YouTube alſo: ſhareþ a video from þe engyn of YouTube or from þe browſer and cheſeþ Slowdown, or vſeþ Menu &gt; Open from YouTube wiþ a lynk ycopied. yt-dlp comeþ wiþinne þe engyn, and Menu &gt; Update yt-dlp bryngeþ his neweſte edicioun, for YouTube chaungeþ ofte; it is þe oonly þing for which þe engyn axeþ þe leue of þe Internet, and it vſeþ noon acount, as þe engyn of þe computour may. Menu &gt; Open a recent recording ſheweþ in a liſte þe laſte opened. It is writen in Kotlin, wiþ þe gyn of þe ſoun in C++, and nedeþ Android 12 or later on an ARM inſtrument of 64 bits. It may be ſet vp from his [ediciouns on GitHub](https://github.com/{{ site.github_username }}/slowdown-android/releases), wiþ [Obtainium](https://github.com/ImranR98/Obtainium), or from myn owene repoſitorie of F-Droid, [nivaca.codeberg.page/fdroid](https://nivaca.codeberg.page/fdroid/); alle þre vſen þe ſame ſigned APK, ſo þat any oon of hem reneweþ þat þe oþere ſetten vp.

## How to ſetten it vp

Euery edicioun is ſigned, and is on [GitHub](https://github.com/{{ site.github_username }}/py-slowdown/releases). Þe ſetteres vp beren al þat þe engyn nedeþ, ſo þat noþyng elles moot be ſet vp.

| Syſteme | How |
|---|---|
| Windows, macOS | a ſettere vp ymaad on þat ſyſteme from þe ſources, wiþ `tools/bundle-installer.py` (þe README telleþ how) |
| Fedora | `sudo dnf copr enable nivaca/py-slowdown`, þanne `sudo dnf install py-slowdown` |
| Debian 12, Ubuntu 22.04 and later | þe `.deb` of an edicioun, or myn owene ſigned repoſitorie of APT, [github.com/nivaca/apt](https://github.com/{{ site.github_username }}/apt) |
| Any Linux | a ſettere vp (`.run`), or an AppImage, þat nedeþ no ſettynge vp |
| Firefox | þe extenſioun of an edicioun (`py-slowdown-firefox-VERSION.xpi`), opened in Firefox, wiþ þe brigge (ſee aboue) |
| Android 12 or later | þe engyn, from his ediciouns, Obtainium or F-Droid (ſee aboue) |
| From þe ſources | Python 3.14 or later and þe librarie Rubber Band: `uv run py-slowdown`, or `install/install.sh` on Linux and macOS |

A ſettere vp ymaad in þis wiſe is nat ſigned by Microsoft or Apple, ſo þat þe firſte tyme þe ſyſteme axeþ wheþer it ſholde opene it; þe README ſeiþ what is to doon.

## Writtes þerof

- Þe book of þe vſere, in PDF: [Engliſſh](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_en.pdf), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/MANUAL_es.pdf); `man py-slowdown` whan þe RPM or þe pakke of Debian is ſet vp.
- Þe README, wiþ euery þing at lengþe, þe ſhorte weyes of þe keyborde and where ech þing is kept: [Engliſſh](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/README_es.md); þat of þe engyn for Android: [Engliſſh](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README.md), [Spaigniſſh](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/README_es.md).
- [How py-slowdown was maad](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/docs/DESCRIPTION.md) (in Engliſſh), and þe regiſtres of chaunges of [py-slowdown](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG.md) and of [þe engyn for Android](https://github.com/{{ site.github_username }}/slowdown-android/blob/main/CHANGELOG.md).

## Verſiouns

Þe principal ſteppes, from þe firſte verſioun to þis preſent. Þe [regiſtre of chaunges](https://github.com/{{ site.github_username }}/py-slowdown/blob/main/CHANGELOG.md) haþ euery verſioun.

<ul class="history">
  <li><span class="when">0.1.0<br>.xxiiii. Nou. .mmxxvi.</span><span>Þe firſte verſioun: þe figure of þe wawes, þe vſuel botouns, þe ſpede from 0.25× to 3× by Rubber Band, merkes, an interface in Engliſſh and Spaigniſſh; a ſigned RPM, an AppImage and a pakke of Debian.</span></li>
  <li><span class="when">0.2.0</span><span>Setteres vp for Windows, macOS and any Linux; þe repetynge of a ſeleccioun wiþouten gappe; þe countynge bifore.</span></li>
  <li><span class="when">1.0.0</span><span>Þe firſte ſtable verſioun: þe heiȝte of þe ſoun in ſemitones; þe tappynge of þe temps; þe firſte beet of þe recordynge; þe laſte file opened aȝeyn.</span></li>
  <li><span class="when">1.1.0</span><span>Þe ſendynge out of þe ſoun; þe herynge of oo part of þe medlee; þe kepynge of þe formantes; cercles; keyes of youre owene; ech file as it was pleyed; files rad many tymes ſwifter.</span></li>
  <li><span class="when">1.2.0</span><span>Þe ſettynges of ech recordynge in a file of his owene, biſyde it; ſpedes of youre owene; a choys of qualitee in pleyynge; þe rolles Hear and Count-in.</span></li>
  <li><span class="when">1.3.0, 1.3.1</span><span>A pauſe gooþ bak to þere as pleyynge bigan; þe heiȝte in ſemitones and cents, on two knoppes; þe firſte beet as a merk; þe <code>.slx</code> files, opened by þe engyn.</span></li>
  <li><span class="when">Android 1.0<br>.xxv. Nou.</span><span>Slowdown for Android, þe wyndowe of py-slowdown 1.3 for a telephoun, wiþ þe ſame gyn and þe ſame <code>.slx</code> files.</span></li>
  <li><span class="when">1.4.0</span><span>Knoppes for þe ſpede and þe ſtrengþe of þe ſoun; a temprour of fyue bandes, in a panel at þe ſyde, Sound; þe cercles on þe figure of þe wawes; a clokke of meſures and beetes; a ſtreite mode (Compact mode); a ſcreene of bigynnynge (Start screen); ymages þat ben þe engynes owene.</span></li>
  <li><span class="when">Android 1.1, 1.2</span><span>Þe langage choſen apart from þat of þe telephoun; þe <code>.slx</code> files ſent out and taken in, alſo in a folder of youre choys; pleyynge wiþ þe ſcreene derk; þe countynge bifore, þe weyes of herynge and þe ſendynge out of þe ſoun, as in py-slowdown.</span></li>
  <li><span class="when">1.5.0–1.6.1<br>.xxv.–.xxvi. Nou.</span><span>Þe ſeleccioun of þe hool file (Ctrl+A); þe files of Transcribe! (<code>.xsc</code>) opened, wiþ hir ſecciouns, cercles and temps, and a ſcript for to turnen many at ones; þe temps ſhewed whil oon tappeþ.</span></li>
  <li><span class="when">1.7.0–1.9.0<br>.xxvi. Nou.</span><span>Pleyynge from þe laſte pauſe; a <code>.slx</code> whos recordynge is in two places axeþ which to opene; Import .xsc goon out of þe rolle (þe files of Transcribe! ben ȝit opened wiþ File &gt; Open); drawynge on þe figure of þe wawes cheſeþ a ſeleccioun; a rolle Notes, wiþ þe note of a paſſage and a note to tempren by.</span></li>
  <li><span class="when">Android 1.3–1.5<br>.xxvi. Nou.</span><span>Þat which py-slowdown 1.4 to 1.7 wan, þere as a telephoun may haue it: þe temprour of þe bandes, þe cercles on þe figure of þe wawes, a ſcreene of bigynnynge, þe clokke of meſures and beetes, a rolle on euery knoppe; a pauſe gooþ bak to þere as pleyynge bigan; þe files of Transcribe! rad, and þanne no lenger.</span></li>
  <li><span class="when">2.0.0<br>.xxvii. Nou.</span><span>Þe heiȝte of a paſſage folwed note by note and drawen as a crooked lyne ouer þe figure of þe wawes, wiþ þe fyndere of heiȝte of py-tuner; þe note yfounde meſured to þe hundred part of a cent; þe ſpectre of þe ſeleccioun.</span></li>
  <li><span class="when">2.1.0, 2.1.1<br>.xxviiii. Nou.</span><span>Gretter knoppes and botouns, for a ſcreene ſeyn from þe lettrone of þe muſyk or a ſcreene of touchynge; a meſure of ſpede (speedometer) on þe botoun of þe ſpedes.</span></li>
  <li><span class="when">Android 1.6–1.8<br>.xxviiii. Nou.</span><span>Þe tablet Notes of py-slowdown 1.9 and 2.0, wiþ a note to tempren by þat gooþ on wiþ þe ſcreene ylokked; gretter knoppes and botouns; þe meſure of ſpede.</span></li>
  <li><span class="when">2.1.2; Android 1.9<br>.i. Dec.</span><span>Ediciouns of þe engyn and of þe engyn for Android on GitHub oonly.</span></li>
  <li><span class="when">2.2.0, 2.3.0<br>.vii. Dec.</span><span>File &gt; Open from YouTube, þe ſoun of a video from his lynk, wiþ yt-dlp, alſo wiþ þe acount of Firefox or Google Chrome; þe extenſioun of Firefox “Open in py-slowdown”, ſigned by Mozilla; a lynk ſent to þe wyndowe þat is open al redy.</span></li>
  <li><span class="when">Android 2.0–2.2<br>.vii.–.viii. Dec.</span><span>Open from YouTube, alſo from Share in þe engyn of YouTube, wiþ yt-dlp wiþinne þe engyn; AAC and Opus decoded by þe engyn itſelf, and drawynges doun fyue tymes ſwifter; Open a recent recording.</span></li>
</ul>
