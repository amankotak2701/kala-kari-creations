set -e
O=bsv;ENC="-r 30 -c:v libx264 -preset medium -tune animation -pix_fmt yuv420p -an"
mapfile -t L < ../bs/sections.txt
T=$(echo "${L[-1]}" | awk '{print $2}')
# cut points: intro end 4s, mid of each 6 s crossfade, outro start T-8
cuts=(0 4); modes=(intro)
for ((i=0;i<${#L[@]}-1;i++)); do m=$(echo "${L[$i]}"|awk '{print $1}'); s=$(echo "${L[$i]}"|awk '{print $2}'); if [ $i -gt 0 ]; then cuts+=($(python3 -c "print(round($s+3,3))")); fi; modes+=($m); done
cuts+=($(python3 -c "print(round($T-8,3))") $T); modes+=(outro)
echo "${cuts[@]}"; echo "${modes[@]}"
rm -f $O/list.txt
for ((k=0;k<${#modes[@]};k++)); do m=${modes[$k]}; a=${cuts[$k]}; b=${cuts[$((k+1))]}
  d=$(python3 -c "print(round(round(($b-$a)*30)/30,4))"); fo=$(python3 -c "print(max(0,$d-0.8))")
  case $m in intro) src=$O/intro.mp4;; outro) src=$O/outro.mp4;; *) src=$O/bg_$m.mp4;; esac
  ffmpeg -v error -y -stream_loop -1 -i $src -vf "trim=0:$d,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.8,fade=t=out:st=$fo:d=0.8" -t $d -crf 30 $ENC $O/v$(printf %02d $k).mp4
  echo "file 'v$(printf %02d $k).mp4'" >> $O/list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i $O/list.txt -c copy $O/video_only.mp4
ffmpeg -v error -y -i $O/video_only.mp4 -i ../bs/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart baby-sleep-music-1-hour.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 baby-sleep-music-1-hour.mp4
