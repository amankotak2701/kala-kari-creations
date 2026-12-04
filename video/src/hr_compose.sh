set -e
V=/home/user/kala-kari-creations/video; H=../hr; O=hrv
S=(ninni-aa-gayi twinkle-twinkle-little-star rock-a-bye-baby hush-little-baby); E=(140.0 132.4 116.4 147.6)
ENC="-r 30 -c:v libx264 -preset medium -tune animation -pix_fmt yuv420p -c:a aac -b:a 160k -ac 2 -ar 44100"
ffmpeg -v error -y -i $O/intro.mp4 -i $H/mb_brahms.wav -filter_complex "[0:v]trim=0:4,setpts=PTS-STARTPTS,fade=t=out:st=3.5:d=0.5[o];[1:a]atrim=0:4,volume=-5dB,afade=t=out:st=2.8:d=1.2[a]" -map "[o]" -map "[a]" -t 4 -crf 26 $ENC $O/s00.mp4
for k in 0 1 2 3; do e=${E[$k]}; fo=$(python3 -c "print($e-1.2)"); vfo=$(python3 -c "print($e-0.6)")
ffmpeg -v error -y -stream_loop -1 -i $O/bg$k.mp4 -i $V/${S[$k]}-short.mp4 -filter_complex "[1:v]trim=0:$e,setpts=PTS-STARTPTS,scale=608:1080,fade=t=in:st=0:d=0.5,fade=t=out:st=$vfo:d=0.6[v];[0:v]trim=0:$e,setpts=PTS-STARTPTS[b];[b][v]overlay=656:0,format=yuv420p[o];[1:a]atrim=0:$e,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st=$fo:d=1.2[a]" -map "[o]" -map "[a]" -t $e -crf 27 $ENC $O/s1$k.mp4; done
N=(twinkle brahms jacques moon dreams); i=0
for n in ${N[@]}; do I=$(ffmpeg -i $H/mb_$n.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}'); gdb=$(python3 -c "print(-18-($I))"); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $H/mb_$n.wav)
ffmpeg -v error -y -stream_loop -1 -i $O/bgmb$i.mp4 -i $H/mb_$n.wav -filter_complex "[0:v]trim=0:$d,setpts=PTS-STARTPTS,fade=t=in:st=0:d=1,fade=t=out:st=$(python3 -c "print($d-1)"):d=1[o];[1:a]volume=${gdb}dB[a]" -map "[o]" -map "[a]" -t $d -crf 30 $ENC $O/s2$i.mp4; i=$((i+1)); done
ffmpeg -v error -y -i $O/outro.mp4 -f lavfi -i anullsrc=r=44100:cl=stereo -filter_complex "[0:v]trim=0:8,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.5,fade=t=out:st=7:d=1[o]" -map "[o]" -map 1:a -t 8 -crf 26 $ENC $O/s30.mp4
cd $O; ls s*.mp4 | sort | sed "s/.*/file '&'/" > list.txt; ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy -movflags +faststart ../bedtime-lullabies-1-hour.mp4
ffprobe -v error -show_entries format=duration:format=size -of csv=p=0 ../bedtime-lullabies-1-hour.mp4
