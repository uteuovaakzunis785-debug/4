cd /tmp/claude-0/s/310911442315/scratchpad
ffmpeg -v error -y -framerate 30 -i all/%05d.jpg -i full.wav -vf "noise=alls=3:allf=t,format=yuv420p" -c:v libx264 -preset veryfast -crf 21 -maxrate 3.5M -bufsize 7M -af loudnorm=I=-15:TP=-3,alimiter=limit=0.8:level=false -ar 48000 -c:a aac -b:a 192k -movflags +faststart -t 179.2 ep1full.mp4
