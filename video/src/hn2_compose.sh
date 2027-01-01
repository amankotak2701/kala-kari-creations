# usage: bash hn2_compose.sh <workdir with sections.txt, full.wav and hvv/ clips> <out.mp4>
set -e
W=$1;OUT=$2;O=$W/hvv;ENC="-r 30 -c:v libx264 -preset medium -tune animation -pix_fmt yuv420p -an"
mapfile -t L < $W/sections.txt
T=$(echo "${L[-1]}" | awk '{print $2}')
cuts=(0);modes=()
for ((i=0;i<${#L[@]}-1;i++)); do m=$(echo "${L[$i]}"|awk '{print $1}'); s=$(echo "${L[$i]}"|awk '{print $2}'); [ $i -gt 0 ] && cuts+=($(python3 -c "print(round($s+3,4))")); modes+=($m); done
cuts+=($(python3 -c "print(round($T-8,4))") $T);modes+=(outro)
rm -f $O/list.txt
for ((k=0;k<${#modes[@]};k++)); do m=${modes[$k]}; a=${cuts[$k]}; b=${cuts[$((k+1))]}
  d=$(python3 -c "print(round(round(($b-$a)*30)/30,4))"); fo=$(python3 -c "print(max(0,$d-0.8))")
  fi_=0.8; [ $k -eq 0 ] && fi_=0.3
  case $m in outro) src=$O/outro.mp4;; *) src=$O/bg_$m.mp4;; esac
  ffmpeg -v error -y -stream_loop -1 -i $src -vf "trim=duration=$d,setpts=PTS-STARTPTS,fade=t=in:st=0:d=$fi_,fade=t=out:st=$fo:d=0.8" -t $d -crf 29 $ENC $O/v$(printf %02d $k).mp4
  echo "file 'v$(printf %02d $k).mp4'" >> $O/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $O/list.txt -c copy $O/video_only.mp4
ffmpeg -v error -y -i $O/video_only.mp4 -i $W/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart $OUT
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $OUT
