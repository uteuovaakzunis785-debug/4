cd /tmp/claude-0/s/310911442315/scratchpad/web; python3 build4.py && npx esbuild main4.js --bundle --minify-syntax --outfile=m4.js --log-level=error || exit 1
timeout 60 node st4.cjs 0 title || exit 1
mkdir -p ../st4; rm -f ../st4/*; for w in 0 1 2 3; do timeout 100 node st4.cjs $w "$@" & done; wait; cd ../st4; ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=${SZ:-230}:-2,tile=${TL:-9x5}" -frames:v 1 ../sheet.png
