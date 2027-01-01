# One Little Elephant: build steps

All audio and visuals are original. The singing voice is the CC0-licensed
Piper "Kathleen" voice (en-us-kathleen-low, rhasspy/piper release v0.0.2),
retimed and retuned to the melody with the WORLD vocoder.

    pip install numpy scipy pyworld piper-tts
    python3 music.py music_raw.wav                         # band
    python3 vocals.py <path>/en-us-kathleen-low.onnx vocals.wav
    python3 mix.py                                         # -> song_raw.wav
    ffmpeg -i song_raw.wav -af loudnorm=I=-14:TP=-1.5 song.wav
    node render.js video 121.8 video_noaudio.mp4          # needs Playwright
    ffmpeg -i video_noaudio.mp4 -i song.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k out.mp4

## Hindi kid-voice version (ek-nanha-haathi-short.mp4)

Voice: AI4Bharat Indic-TTS Hindi FastPitch + HiFi-GAN, female speaker (MIT
licence; hi.zip from the v1-checkpoints-release on GitHub). Run hi_tts.py in a
venv with `coqui-tts[codec]`, torch, torchaudio and six. Its working directory
must contain voice/hi/hi.

    python3 vocals_hi.py words words.json         # then build jobs.json [[word, wavpath], ...]
    python hi_tts.py jobs.json                     # (venv) speaks every word
    python3 vocals_hi.py sing hiwords vocals_hi.wav
    python3 mix.py vocals_hi.wav && ffmpeg -i song_raw.wav -af loudnorm=I=-14:TP=-1.5 song_hi.wav

### Less robotic vocal (current ek-nanha-haathi-short.mp4)

The song is now in C major (`KEY` in music.py; the English video was rendered
in F). Instead of splicing single words, FastPitch sings each whole line: its
per-character durations and pitch are overridden so syllables land on the
notes. WORLD then only re-tunes the pitch (no time-stretching) into the child
register, keeping the voice's own micro-intonation.

    python3 plan_hi.py                                 # -> plan.json
    python sing_fp.py                                  # (venv, needs ../hi_tts.py and voice/) -> fp_lines/, fp_meta.json
    python3 sing_world.py vocals_fp.wav [formant=1.12]
    python3 music.py music_raw.wav && python3 mix.py vocals_fp.wav

### Natural adult voice (current ek-nanha-haathi-short.mp4)

Song in G (`KEY = 392`); the vocal sings an octave below the lead (G3-G4), close
to the voice's natural pitch. No child/formant effect. Tuning uses Praat PSOLA
(`pip install praat-parselmouth`) instead of WORLD.

    python3 plan_hi.py && python sing_fp.py   # (venv)
    python3 sing_praat.py vocals_nat.wav
    python3 music.py music_raw.wav && python3 mix.py vocals_nat.wav

### Rhythmic recitation (current ek-nanha-haathi-short.mp4)

Forced singing made the Hindi voice sound metallic, so the rhyme is now recited:
the voice speaks each line with its own natural pitch and rhythm (small pitch
lift, speaking rate capped at 1.18x), starting on the line's downbeat. The music
carries the melody. anim.html's SPEECH array times the karaoke sweep to the
spoken lines.

    python3 plan_hi.py && python recite_fp.py      # (venv) -> rec_lines/, rec_meta.json
    # place lines -> vocals_rec.wav (see commit), then:
    python3 music.py music_raw.wav && python3 mix.py vocals_rec.wav

## Ninni Aa Gayi lullaby Short (ninni-aa-gayi-short.mp4)

Audio: "Nini Aa Gayi - Nursery Rhymes for Kids" by dkfilms (Pixabay ID 540557,
downloaded by the channel owner; not stored in this repo). First pass of the
song, 0:00-2:31.5, fading out over the last 2.2 s. Visuals are original
(92.7 BPM sway; captions timed from a Whisper transcription).

    bash build_nini.sh                                   # anim.html helpers + nini_scenes.js -> nini.html
    PAGE=nini.html node render2.js video 151.5 nini_noaudio.mp4
    ffmpeg -i nini_noaudio.mp4 -t 151.5 -i <song.mp3> -map 0:v -map 1:a -c:v copy \
      -af "afade=t=out:st=149.3:d=2.2" -c:a aac -b:a 192k -shortest out.mp4

## Jingle Bells Short (jingle-bells-short.mp4)

Audio: "Jingle Bells" by Sascha Ende (ende.app), CC BY 4.0. Credit is required:
it is shown on the end card and must also go in the YouTube description. Uses
audio 0:15.38-3:00.65 (64 bars after the first chorus downbeat at 20.39 s;
bar = 8 x 0.313 s), with a 0.3 s fade-in and a 2.2 s fade-out.

    bash build_jb.sh                                     # -> jb.html
    PAGE=jb.html node render2.js video 165.266 jb_noaudio.mp4
    ffmpeg -i jb_noaudio.mp4 -ss 15.38 -t 165.266 -i <jingle-bells.mp3> -map 0:v -map 1:a -c:v copy \
      -af "afade=t=in:d=0.3,afade=t=out:st=163.066:d=2.2" -c:a aac -b:a 192k -shortest out.mp4

## We Wish You A Merry Christmas Short (we-wish-you-a-merry-christmas-short.mp4)

Audio: "We Wish You A Merry Christmas" (vocal) by Jingle Punks, from the
channel owner's file (not stored here). First full pass of the song, 0:00-2:22,
with a 1.7 s fade at the natural ending. The song is in 3/4: bar 1.405 s, verses
of 16 bars starting at 6.04 s.

    bash build_fam.sh                                    # -> family.html
    PAGE=family.html node render2.js video 142 fam_noaudio.mp4
    ffmpeg -i fam_noaudio.mp4 -t 142 -i <song audio> -map 0:v -map 1:a -c:v copy \
      -af "afade=t=out:st=140.3:d=1.7" -c:a aac -b:a 192k -shortest out.mp4

## O Christmas Tree Short (o-christmas-tree-short.mp4)

Audio: "O Christmas Tree" (vocal) by Jingle Punks, from the channel owner's file
(not stored here), used in full (2:43). 3/4 at 93 BPM: bar 1.935 s, lines of
2 bars, verses of 8 lines starting at 29.91 s. Lyrics are the traditional
public-domain English text.

    bash build_oct.sh                                    # -> octree.html
    PAGE=octree.html node render2.js video 163.4 oct_noaudio.mp4
    ffmpeg -i oct_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Mary Had A Little Lamb, Christmas edition (mary-had-a-little-lamb-christmas-short.mp4)

Audio: "Mary Had A Little Lamb" (vocal) by The Green Orbs, YouTube Audio
Library, from the channel owner's file (not stored here), 0:00-2:16 (the
singing ends at 2:10). 4/4 at 85 BPM: bar 2.824 s, one lyric line per bar,
verses of 8 bars + 2-bar interlude starting at 5.92 s. Lyrics are the
public-domain 1830 text.

    bash build_mary.sh                                   # -> mary.html
    PAGE=mary.html node render2.js video 136 mary_noaudio.mp4
    ffmpeg -i mary_noaudio.mp4 -t 136 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## The Wheels On The Bus (wheels-on-the-bus-short.mp4)

Audio: "Wheels On The Bus" from the channel owner's file (not stored here), used
in full (2:04) and padded with silence to 2:08 for the end card. 4/4, bar
1.52 s; verses of 8 bars start at 12.2, 36.5, 73.0 and 109.5 s. Lyrics are the
traditional public-domain text.

    bash build_bus.sh                                    # -> bus.html
    PAGE=bus.html node render2.js video 128 bus_noaudio.mp4
    ffmpeg -i bus_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -af apad=whole_dur=128 -c:a aac -b:a 192k -t 128 out.mp4

## Old MacDonald Had A Farm (old-macdonald-had-a-farm-short.mp4)

Audio: "Old MacDonald Had A Farm" from the channel owner's file (not stored here),
used in full (2:20) and padded with silence to 2:24 for the end card. Lines are
2 bars (2.6085 s); verses of 8 lines + 2-line interlude start at 7.55 s; the
closing tag starts at 132.8 s. Lyrics are the traditional public-domain text.

    bash build_farm.sh                                   # -> farm.html
    PAGE=farm.html node render2.js video 144 farm_noaudio.mp4
    ffmpeg -i farm_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -af apad=whole_dur=144 -c:a aac -b:a 192k -t 144 out.mp4

## Hickory Dickory Dock (hickory-dickory-dock-short.mp4)

Audio: "Hickory Dickory Dock" from the channel owner's file (not stored here), used
in full (2:08.5). Animal version: mouse (one), bird (two), dog (three), bear
(four), bee (five), hen (six), then a closing "tick tock" outro. One lyric line
= 1 bar (2.125 s); verses start at 4.5 s every 18.06 s; outro at 112.9 s.

    bash build_hdd.sh                                    # -> hdd.html
    PAGE=hdd.html node render2.js video 128.5 hdd_noaudio.mp4
    ffmpeg -i hdd_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Humpty Dumpty (humpty-dumpty-short.mp4)

Audio: "Humpty Dumpty Sat On A Wall" from the channel owner's file (not stored
here), used in full (2:16.6). Lyric lines are 2 bars (3.43 s); full verses start
at 18.4, 47.6 and 90.0 s; single lines at 119.6 and 126.4 s. The instrumental
breaks carry a happy-ending story: the kids bandage Humpty, then add a helmet
and a pillow so the third fall ends in a bounce.

    bash build_hum.sh                                    # -> hum.html
    PAGE=hum.html node render2.js video 136.6 hum_noaudio.mp4
    ffmpeg -i hum_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Twinkle Twinkle Little Star (twinkle-twinkle-little-star-short.mp4)

Audio: "Twinkle Twinkle Little Star" from the channel owner's file (not stored
here), used in full (2:18). One lyric line every 6.0 s; verses start at 11.9,
53.9 and 95.9 s (the third repeats verse 1). Lyrics are the public-domain text.

    bash build_tw.sh                                     # -> tw.html
    PAGE=tw.html node render2.js video 138 tw_noaudio.mp4
    ffmpeg -i tw_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Itsy Bitsy Spider (itsy-bitsy-spider-short.mp4)

Audio: "Itsy Bitsy Spider" from the channel owner's file (not stored here), used
in full (2:08). Lines every 4.8 s; verses start at 19.3, 57.7 and 96.1 s.
Lyrics are the traditional public-domain text. The breaks show Itsy spinning a
web, trying an umbrella and finally reaching the top with her bug friends.

    bash build_sp.sh                                     # -> sp.html
    PAGE=sp.html node render2.js video 128 sp_noaudio.mp4
    ffmpeg -i sp_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Are You Sleeping, Brother John? (are-you-sleeping-brother-john-short.mp4)

Audio: "Are You Sleeping Brother John" from the channel owner's file (not stored
here), used in full (2:03.8). Lines every 4.13 s from 16.0 s; sung verses start
at line 0, 8, 16 and 20 (plus a closing "ding dong" line at 24). Lyrics are the
traditional public-domain English text.

    bash build_bj.sh                                     # -> bj.html
    PAGE=bj.html node render2.js video 123.8 bj_noaudio.mp4
    ffmpeg -i bj_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Hush Little Baby (hush-little-baby-short.mp4)

Audio: "Hush Little Baby" from the channel owner's file (not stored here), used in
full (2:33). Couplets are 2 lines x 4.21 s on a grid from 8.0 s; sung couplet
slots are 0, 1, 3, 4, 6, 7, 10 and 11, with a "la la" outro at 143.5 s.
Lyrics are the traditional public-domain text.

    bash build_hb.sh                                     # -> hb.html
    PAGE=hb.html node render2.js video 153 hb_noaudio.mp4
    ffmpeg -i hb_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## The Muffin Man (the-muffin-man-short.mp4)

Audio: "The Muffin Man" from the channel owner's file (not stored here), used in
full (1:48). Lines every 2.667 s; the question-and-answer verse (8 lines) starts
at 10.0, 42.0 and 74.0 s. Lyrics are the traditional public-domain text.

    bash build_mm.sh                                     # -> mm.html
    PAGE=mm.html node render2.js video 108.1 mm_noaudio.mp4
    ffmpeg -i mm_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## London Bridge Is Falling Down (london-bridge-is-falling-down-short.mp4)

Audio: "London Bridge Is Falling Down" from the channel owner's file (not stored
here), used in full (2:14). Lines every 2.727 s; verses come in pairs (two
4-line verses + a 4-line break) starting at 10.2 s. Lyrics are the traditional
public-domain text. River scenes use a 1.6x camera zoom.

    bash build_lb.sh                                     # -> lb.html
    PAGE=lb.html node render2.js video 134.1 lb_noaudio.mp4
    ffmpeg -i lb_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## A Tisket, A Tasket (a-tisket-a-tasket-short.mp4)

Audio: "A Tisket A Tasket" from the channel owner's file (not stored here), used in
full (2:43.5). Lines every 2.4 s; verses (8 lines) start at 9.8, 38.6 and 81.8 s;
the instrumental ending runs from about 101 s. Lyrics are the traditional
public-domain text. All park scenes use a 1.35x camera zoom.

    bash build_tt.sh                                     # -> tt.html
    PAGE=tt.html node render2.js video 163.5 tt_noaudio.mp4
    ffmpeg -i tt_noaudio.mp4 -i <song audio> -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4

## Rock-a-Bye Baby
- Scenes: `rb_scenes.js` (uses `hb_scenes.js` cradle with new `noRock` option). Build: `build_rb.sh` → `rb.html`.
- Timing: 3/4 at ~108 BPM, bar 1.6665s, 4 bars per line; verses at 13.2 / 52.2 / 89.5s; end card 116.4s, end 122.1s.
- Render: `PAGE=rb.html node render2.js video 122.1 rb_v.mp4`, then mux the user's audio (not committed).

## This Old Man
- Scenes: `om_scenes.js`. Build: `build_om.sh` → `om.html`.
- Timing: 100 BPM 4/4, bar 2.4s; 10 verses of 12s (4 lines × 2.4s + echo bar) starting 9.6s, with 7.2s breaks after verses 4 and 8; end card 142.2s, end 147.8s.
- Render: `PAGE=om.html node render2.js video 147.8 om_v.mp4`, then mux the user's audio (not committed).

## The Farmer in the Dell
- Scenes: `fd_chars.js` (cat, mouse, cheese, nurse) + `fd_scenes.js`, concatenated to `fd_all.js`. Build: `build_fd.sh` → `fd.html`.
- Timing: 120 BPM, 2s lines, 8s verses; verse pairs every 20s starting 8.35s (4s dance break after each pair); end card 106.6s, end 111.1s.
- Render: `PAGE=fd.html node render2.js video 111.1 fd_v.mp4`, then mux the user's audio (not committed).

## Pop Goes the Weasel
- Scenes: `pw_chars.js` (monkey, weasel, mulberry bush, POP burst) + `pw_scenes.js`, concatenated to `pw_all.js`. Build: `build_pw.sh` → `pw.html`.
- Timing: ~110 BPM 6/8, 2.182s lines; verse A at 18.31 / 54.31 / 108.6s, verse B 8.73s after the first two; end card 116.6s, end 119.4s.
- Render: `PAGE=pw.html node render2.js video 119.4 pw_v.mp4`, then mux the user's audio (not committed).

## Row, Row, Row Your Boat
- Scenes: `rr_chars.js` (row boat, river, crocodile, lion) + `rr_scenes.js`, concatenated to `rr_all.js`. Build: `build_rr.sh` → `rr.html`.
- Timing: ~103.5 BPM in 3/4, bar 1.7385s, 2 bars per line; verses at 14.4 / 28.3 / 62.2 / 76.1 / 106.0s; end card 118.8s, end 124.4s.
- Render: `PAGE=rr.html node render2.js video 124.4 rr_v.mp4`, then mux the user's audio (not committed).

## Skip to My Lou
- Scenes: `fd_chars.js` + `sl_chars.js` (fly, churn, wagon) + `sl_scenes.js`, concatenated to `sl_all.js`. Build: `build_sl.sh` → `sl.html`. (`farmBg` gained a `noSun` option.)
- Timing: ~103 BPM 4/4, bar 2.33s, 9.32s sections from 4.54s alternating chorus/verse (fly, cat, cow, wagon, Texas, lost, found) with two music breaks; end card 165.3s, end 169.2s.
- Render: `PAGE=sl.html node render2.js video 169.2 sl_v.mp4`, then mux the user's audio (not committed).

## Spring Time Family Band
- Instrumental track (hummed "la la la", no words), so captions announce each band member as they join.
- Scenes: `sb_chars.js` (drums, guitar, trumpet, xylophone, tambourine, spring garden) + `sb_scenes.js`, concatenated to `sb_all.js`. Build: `build_sb.sh` → `sb.html`.
- Timing: ~97 BPM 4/4, 8-bar phrases of 19.79s from 0.58s; members join every half phrase; rain + rainbow in phrase 6; end card 131.6s, end 138.1s.
- Render: `PAGE=sb.html node render2.js video 138.1 sb_v.mp4`, then mux the user's audio (not committed).

## The Alphabet Song
- Scenes: `sb_chars.js` (xylophone) + `jbthumb_extra.js` (title3d) + `ab_scenes.js`, concatenated to `ab_all.js`. Build: `build_ab.sh` → `ab.html`.
- Timing: 140 BPM (beat 0.4285s); verses at 24.4 / 48.4 / 86.2 / 112.6s, letters on the Twinkle-tune beats (LMNO on half beats); ABC train in the long break; A–Z recap outro; end card 145.3s, end 150.5s.
- Render: `PAGE=ab.html node render2.js video 150.5 ab_v.mp4`, then mux the user's audio (not committed).

## Spooky Dance Song (Halloween)
- Source track downloaded from the user's WeTransfer link (3:02 file; music ends ~148s, then a spoken "subscribe to my channel" promo from the original creator, then silence). Audio is cut at 148.4s with a 1.2s fade so the promo is not included.
- Scenes: `hw_chars.js` (pumpkin, ghost, bat, witch hat, black cat, candy, haunted house, night sky, costume kids) + `hw_scenes.js`, concatenated to `hw_all.js`. Build: `build_hw.sh` → `hw.html`.
- Timing: ~122 BPM, 3.936s lines, 15.74s sections from 0.4s (chorus / bat / chorus / bones / chorus / monster / chorus / bridge / final); end card 138.0s, end 148.4s.
- Render: `PAGE=hw.html node render2.js video 148.4 hw_v.mp4`, then mux with `-af "atrim=0:148.4,afade=t=out:st=147.2:d=1.2"` (audio not committed).

## School Days Song
- Source track from the user's WeTransfer link (3:03 file; music fades out by ~157.4s, then a spoken "subscribe to my channel" promo from the original creator). Audio cut at 157.4s with a 1.2s fade.
- Scenes: `sd_scenes.js` (own school building/classroom without holiday decor, backpack, books, lunchbox, bell, easels, slide, swings). Build: `build_sd.sh` → `sd.html` (needs bus, tw, bj scene files).
- Timing: ~82 BPM (beat 0.7315s); verses (4×2.93s) at 10.70 / 48.73 / 92.61s, choruses (4×5.85s) at 22.40 / 60.43 / 104.31s, action bridge 129.2s, "Bye! Bye!" 145.6s; end card 150.2s, end 157.4s.

## The Animal Fair
- Source track from the user's WeTransfer link (3:01 file; song ends ~157s, then a spoken "subscribe to my channel" promo from the original creator). Audio cut at 157.8s with a 1.2s fade.
- Scenes: `pw_chars.js` (monkey) + `rr_chars.js` (lion) + `sb_chars.js` (drums, birds) + `cl_chars.js` (fair tent, Ferris wheel, bunting, balloons, giraffe, bear, kangaroo, parrot, tiger, panda, peacock, hippo, fox) + `cl_scenes.js`, concatenated to `cl_all.js`. Build: `build_cl.sh` → `cl.html`.
- Timing: ~95 BPM, 5.052s lines; chorus/verse sections every 20.21s from 9.7s (C, V1, C, V2, C, V3), goodbye section 133.49s; end card 154.4s, end 157.8s.

## Healthy Food Song
- Source track from the user's WeTransfer link (3:58 file, song ~3:12 + spoken promo). Too long for a Short, so the audio is edited:
  `atrim=5.6:143.095` (intro shortened) + `atrim=162.295:202.0` (chicken/fish round removed, ends before the promo), 40ms crossfade at the seam, padded to 179.5s.
- Scenes: `nx_scenes.js` (emoji foods, kitchen table chorus). Build: `build_nx.sh` → `nx.html`.
- Timing (edited audio): 100 BPM, 2.4s lines, 19.2s rounds (4 verse + 4 chorus lines) starting 3.095s; end card 176.5s, end 179.5s.

## Name of the Insects Song
- Source track from the user's WeTransfer link (4:21 file, song ~3:50 + spoken promo). Shortened to fit a Short by removing 5 of the 9 identical chorus repeats (all 20 insects kept):
  keep orig 3.9–38.825, 53.225–86.825, 101.225–110.825, 125.225–154.025, 168.425–178.025, 192.425–232.0 (40ms crossfades), padded to 159.0s.
- Scenes: `gx_scenes.js` (20 hand-drawn cute insects with shared face, habitat backgrounds, explorer kid, 20-insect progress strip). Build: `build_gx.sh` → `gx.html`.
- Timing (edited audio): 100 BPM, 2.4s lines; verses at 1.325, 25.325, 34.925, 58.925, 68.525, 78.125, 97.325, 106.925, 116.525, 135.725; final chorus 145.325; end card 155.3s, end 159.0s.

## Bedtime Lullabies compilation (long-form, 16:9)
- 1920x1080, 11:01. Songs (each trimmed just before its own end card): Ninni Aa Gayi 0–140.0s, Twinkle Twinkle 0–132.4s, Rock-a-Bye Baby 0–116.4s, Hush Little Baby 0–147.6s, Row Row Row Your Boat 0–118.8s, then a 6s "Sweet Dreams" end card (Row's outro music).
- Frame: `lull_frame.js` (night sky, title/logo left, "Now playing" playlist right). Build lull.html from anim.html (W=1920,H=1080) + nini_scenes.js + jbthumb_extra.js + lull_frame.js; render 12s seamless loops per song with `node lullrender.js <k|intro|outro> <secs> out.mp4`.
- Compose: loop bg, overlay each vertical short scaled to 608x1080 at x=656, 0.5s fades, concat; final re-encode crf 24 `-tune animation` (74 MB).
- Thumbnail: `lullthumb_extra.js` + `lullthumb.js` (1280x720).

## Nursery Rhymes Collection (long-form, 16:9)
- 1920x1080, 18:34. Songs (trimmed before their own end cards): Hickory Dickory Dock 122.8, Humpty Dumpty 130.6, Wheels on the Bus 121.9, Itsy Bitsy Spider 124.4, Old MacDonald 138.17, London Bridge 131.0, Muffin Man 103.2, Pop Goes the Weasel 116.6, Brother John 119.8; then a 6s "Great Singing!" end card.
- Frame: `nr_frame.js` (daytime sky, 9-song playlist). Same pipeline as Bedtime Lullabies (`nrrender.js`), final re-encode crf 27 `-tune animation`, AAC 160k (90 MB, under GitHub's 100 MB limit).

## Christmas Songs compilation (long-form, 16:9)
- 1920x1080, 9:42. Jingle Bells 0–157.4 (music: "Jingle Bells" by Sascha Ende, ende.app, CC BY 4.0 — credit required), We Wish You A Merry Christmas 0–134.0, O Christmas Tree 0–154.6, Mary Had A Little Lamb (Christmas) 0–130.6, then a 6s "Merry Christmas!" end card.
- Frame: `xm_frame.js` (snowy night, string lights, tree + Santa, 4-song playlist). Same pipeline (`xmrender.js`), final crf 25 `-tune animation`, AAC 160k (90 MB).

## Learning Songs compilation (long-form, 16:9)
- 1920x1080, 15:07. ABC Song 0–145.3, This Old Man 0–142.2, Insects Song 0–155.3, Healthy Food Song 0–176.5, Spring Time Family Band 0–131.6, School Days 0–150.2, then a 6s "Great Learning!" end card.
- Frame: `ls_frame.js` (classroom theme, chalkboard title, 6-song playlist with subtitles). Same pipeline (`lsrender.js`), final crf 27 `-tune animation` (72 MB).

## Baa Baa Black Sheep (Short, 66.5s)
- Source: user's WeTransfer file "Baa Baa Black Sheep – No copyright free to use" (its video is Shaun the Sheep footage, not used; audio provenance unverified — user chose to use it; advised to check for Content ID claims while Private).
- Audio: vocals separated with Demucs (htdemucs, two-stems=vocals); the original backing is NOT used. New original backing composed in code (`bb_backing_synth.py`): bouncy nursery-rhyme style in D major at 145 bpm, locked to the singer's beat grid (beat 0.4138s, bar grid from 4.226s). Chords fitted to the sung melody: verse D|G|D|A|D|G|D|A|G-A|D, bridge A|D|Bm|D|G|A|D. Soft kick (1,3), light clap (2,4), shaker, oom-pah root/fifth bass + off-beat piano, ukulele strums, glockenspiel at line ends. Mix: processed vocals x2.5, backing x0.18 (~12 dB under the voice), limiter, ~-13.5 LUFS. Edit: `atrim=2.9:20.9` + `30.836:48.9` + `58.836:88.6` (6-bar gaps removed, grid stays in phase), 100ms crossfades, padded to 66.5s.
- Scenes: `bb_scenes.js` (sheepC with wool colours, wool bags, master/dame/recipient, lane cottage, sharing bridge). Build: `build_bb.sh` → `bb.html`.

## Johny Johny Yes Papa (Short, 85.2s)
- Source: user's upload "Kids songs Jhony Jhony yes papa - No copyright free to use" (its video is third-party cartoon footage, not used; only the audio is used — check for Content ID claims while Private).
- Timing from Demucs vocal-activity map + Whisper ASR: verses at 8.2 / 31.4 / 70.2s, "Johny Johny! / Yes Papa!" call-and-response at 50.9 / 55.7 / 60.5 / 65.4s, beat 0.606s.
- Scenes (`jj_chars.js`, `jj_scenes.js`, built by `build_jj.sh`): kitchen intro (Johny tiptoes to the sugar jar), verse 1 day kitchen, dance break with dancing sugar cubes, verse 2 at night with Papa's torch, tooth-brushing break, park call-and-response, verse 3 with Mama, end card "Always tell the truth!".
- Audio: original mix was -9 LUFS with +2 dBFS peaks; limited and loudness-normalised to about -13 LUFS / -1 dBTP.
- Thumbnails: `jjthumb_extra.js`.

## Bedtime Lullabies – 1 Hour (long-form, 16:9)
- 1920x1080, 1:00:22, 231 MB (too large for a normal GitHub commit and the LFS host is blocked here, so the MP4 is not in the repo — rebuild with `hr_compose.sh`).
- 0:00 intro (4s) → sung shorts in the lullaby frame (`hr_frame.js`, playlist with "1 HOUR" badge): Ninni Aa Gayi 0–140.0, Twinkle 0–132.4, Rock-a-Bye 0–116.4, Hush Little Baby 0–147.6 (crf 27).
- ~9:00 onward: five ~10-min original music-box arrangements synthesized with `mb.py` (music box + celesta + soft pad + bass, light reverb, auto-harmonised, 4-way variation cycle): Twinkle Twinkle (PD), Brahms' Lullaby (PD), Are You Sleeping (PD, 2-voice round), and two original tunes "Moonlight Lullaby" and "Little Star Dreams". Each normalised to -18 LUFS; full-screen sleepy cloud scene loops (mode `mb0..mb4`, crf 30).
- 8s "Sweet Dreams" outro. Composed by `hr_compose.sh`. Thumbnail `hrthumb_extra.js`.

## Learning Songs – new thumbnails (v2)
- `learning-songs-thumbnail-v2-A.jpg` (blue sunburst, "ABC & 123") and `-v2-B.jpg` (pink, ABC/123 blocks + two kids), from `ls2_extra.js` — for YouTube Test & Compare against the original (0.96% CTR).

## If You're Happy and You Know It (Short, 129.8s — v2, re-synced + remixed)
- Source: user's upload "Kids songs happy happy - No copyright free to use" (its video is Madagascar film footage, not used; audio only — check for Content ID claims while Private). Original audio was -5.6 LUFS with heavy clipping.
- v2 timing fix: v1 assumed a fixed 3.675s line grid from 4.5s, which ran ~2.4s ahead of the singing and drifted further because the singer pauses ~0.2s before verses 2–4. v2 measures the start ("If you're" pickup) of all 32 lines by template-matching the Demucs vocal stem (`HPP` in `hp_scenes.js`); beat = 0.4615s (~130 BPM), actions land on beats 6 and 7 after each pickup (first claps at 9.74 / 10.20s). Captions wipe per phrase, and pops, kid poses, stomp hops, dust, confetti and verse flashes all key off `HPP`.
- v2 audio: Demucs vocals (high-pass 90 Hz, +2 dB at 3.2 kHz) + original instrumental 7 dB down (low-pass 11 kHz, -3 dB at 2.5 kHz to tame the distortion) + `hp_fx_synth.py` layer (x0.6): group hand-claps (3 panned micro-flammed claps), stomp thumps with floor knock, party-popper + slide whistle + sparkle on "Hooray!", clap→stomp→hooray on "do all three", light kick/shaker bed locked to the measured beats, whooshes on verse changes, end-card chime. Alimiter + two-pass loudnorm to -14 LUFS.
- Structure: 4 verses (clap, stomp, hooray, all three) x 8 lines; line n%4==2 is "and you really want to show it". End card at 125.75s, video ends 129.8s.
- Scenes `hp_scenes.js` (build `build_hp.sh`): spring park, fair with monkey + panda, farm stomp + elephants, beach hooray, fair with giraffe + kangaroo, stage finale; two-line karaoke captions, verse badge, clap/stomp/hooray pops, dust + camera shake on stomps, confetti on hooray. Thumbnails `hpthumb_extra.js`.

## Baby Sleep Music – 1 Hour (long-form, 16:9)
- 1920x1080, 1:02:44, 197 MB (not in the repo — over GitHub's 100 MB limit; rebuild with `build_bs.sh` → `bsrender.js` loops → `bs_compose.sh`).
- Audio (`bs_compose_audio.py`): user's upload "Baby Sleeping song – No copyright music" (instrumental, D major, 3:36; its video was a stock photo, not used) looped 4x with 4 s crossfades, alternating with original music boxes from `mb.py` (Brahms, Twinkle). Sections: nursery 0:00, Brahms 14:07, moon 24:14, Twinkle 38:21, nursery 48:31; 6 s equal-power crossfades, all at -18 LUFS, 2 s fade-in / 8 s fade-out.
- All-new scenes (`bs_extra.js`, 12 s seamless loops): moonlit nursery with crib and turning mobile, baby asleep on a rocking crescent moon over the sea, firefly forest with sleeping fox + cub, underwater baby whale with jellyfish. Intro "BABY SLEEP MUSIC", outro "SWEET DREAMS!".
- Thumbnails (`bs_thumb.js`): A "BABY SLEEP MUSIC" (moon + baby), B "LULLABY FOR BABIES" (sleeping foxes).

## Gentle Lullaby – 1 Hour (long-form, 16:9)
- 1920x1080, ~1:02:12 (not in the repo — over 100 MB; rebuild with `build_gl.sh` → `glrender.js` loops → `gl_compose.sh`).
- Audio (`gl_compose_audio.py`): user's upload "Gentle Lullaby For Baby Sleep (Copyright Free)" — a Tunetank free track (C major, 1:51; its video art not used), looped 8x with 4 s crossfades, alternating with two NEW original music-box tunes added to `mb.py`: "Little Cloud Lullaby" (3/4) and "Starry Boat Lullaby" (4/4). Sections: star-boat 0:00, Little Cloud 14:15, igloo 24:01, Starry Boat 38:16, star-boat 47:51; -18 LUFS.
- All-new scenes and characters (`gl_extra.js`, 12 s loops): puppy asleep in a sailboat on a starry lake with rising lanterns, penguin family by an igloo under the aurora with snowfall, kitten in a basket by a crackling fireplace with rain on the window, mother duck + ducklings on a moonlit pond with cattails and a sleeping frog. New ribbon caption style. Thumbnails `gl_thumb.js`: A "GENTLE LULLABY" (boat), B "SLEEPY LULLABY" (penguins).

## Are You Sleeping – 1 Hour (long-form, 16:9)
- 1920x1080, 1:00:47, 184 MB (not in the repo; rebuild with `build_ay.sh` → `ayrender.js` (song renders `ay0`/`ay1` for exactly 124.0333 s = 3721 frames; loops `aymb0`/`aymb1`/intro/outro 12/4/8 s) → `ay_compose.sh`).
- Audio (`ay_compose_audio.py`): "Are You Sleeping" by The Green Orbs (YouTube Audio Library artist; sung, E major, ~63 bpm, 2:04) repeated back-to-back at its exact length (7 + 7 + 6 times) so karaoke stays in sync; between blocks two NEW original music-box tunes from `mb.py`: "Sleepy Sloth Lullaby" (3/4) and "Little Turtle Tide" (4/4). 6 s crossfades, -17 LUFS.
- Lyric timing (Demucs vocal map + Whisper): verses at 16.7 / 49.8 / 83.0 / 99.6 s, 4.15 s per line, final "Ding, dang, dong" 116.2–121 s.
- Scenes (`ay_song.js`, `ay_mb.js`): bear cub "Brother John" asleep while the village bell tower rings, raccoon in a hammock with wind chimes and drifting dandelion seeds, sloth in a moonlit jungle with glowing butterflies, baby turtle on an island with a turning lighthouse. Thumbnails `ay_thumb.js`.

## Christmas Lullaby (1 hour)
- Music: six **original** music-box tunes written for this video (`mb.py` names `xdeer`, `xtree`, `xsnow`, `xglobe`, `xginger`, `xsleigh`), with soft sleigh bells and glockenspiel. No carol melodies, to avoid Content ID composition claims.
- Scenes (`xl_extra.js`, 12 s seamless loops; sleigh scene 36 s): reindeer by a log cabin, teddy under the Christmas tree, polar cub under northern lights, snow globe village, gingerbread cottage, sleigh across the moon.
- Build: `bash build_xl.sh` (in a folder with hr.html), render loops with `xlrender.js`, `python xl_compose_audio.py`, `bash xl_compose.sh`.

## Hindi Lori – 1 hour (hindi-lori-1-hour.mp4)
- A general Hindi lullaby collection: "Nini Aa Gayi" by dkfilms (Pixabay ID 540557, Pixabay Content License) plays twice (260.4 s each, with Hindi karaoke captions `HNCAPS`; the song repeats itself from 128.6 s, so captions are the Short's `CAPS` plus the same list shifted by 128.6 s).
- Five **original** instrumental loris (`hn_mb.py`): Chanda Mama Lori (`hchanda`), River Lori (`hnadiya`, Yaman-style), Little Elephant Lori (`hhaathi`), Little Doll Lori (`hgudiya`), Lori of the Stars (`htaare`), with a bansuri-like flute, music box and soft tanpura drone.
- Scenes (`hn_extra.js`): song scenes (cloth jhoola in a diya-lit courtyard; baby on a lotus leaf) are rendered for the full 260.4 s; lori scenes are 12 s loops (peacock on a palace jharokha, bunny in a boat by the river ghats, baby elephant under a banyan, baby and rag doll on a rooftop charpai, parrots in a mango tree).
- Build: `bash build_hn.sh`, render with `hnrender.js`, `python hn_compose_audio.py`, `bash hn_compose.sh`.

## Hindi Lori v2 – 1 hour (hindi-lori-1-hour-v2.mp4)
- Why: v1 averaged 57 s per view (710 of 957 views on upload day, then ~10/day). It opened with a 4 s title card and the sung, rhythmic "Ninni Aa Gayi".
- v2 is calm from the first frame: no title card, no sung song. Six **original** loris (`hn_mb.py`): Jhoola Lori (`hjhoola`, new, opens the video), Chanda Mama, River, Little Elephant, Little Doll, Lori of the Stars. Scenes are modes `hv0..hv5` in `hn_extra.js` (12 s loops); `hvoutro` is a quiet 8 s "शुभ रात्रि" card; thumbnails `hvthumbA/B`.
- Build: `bash build_hr_base.sh` (recreates hr.html from anim.html), `bash build_hn.sh`, render with `hnrender.js` (lullrender.js pointed at hn.html), `python hn2_compose_audio.py <dir>`, `bash hn2_compose.sh <dir> out.mp4`.
