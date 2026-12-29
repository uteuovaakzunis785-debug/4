cd /tmp/claude-0/s/310911442315/scratchpad/web; python3 build7.py && npx esbuild main7.js --bundle --minify-syntax --outfile=m7.js --log-level=error || exit 1
timeout 200 node st7.cjs 0 title || exit 1
mkdir -p ../st7; rm -f ../st7/*; for w in 0 1 2 3; do timeout 200 node st7.cjs $w "$@" & done; wait; cd ../st7; ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=${SZ:-230}:-2,tile=${TL:-9x5}" -frames:v 1 ../sheet.png
