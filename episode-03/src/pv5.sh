cd /tmp/claude-0/s/310911442315/scratchpad/web; python3 build5.py && npx esbuild main5.js --bundle --minify-syntax --outfile=m5.js --log-level=error || exit 1
timeout 100 node st5.cjs 0 title || exit 1
mkdir -p ../st5; rm -f ../st5/*; for w in 0 1 2 3; do timeout 100 node st5.cjs $w "$@" & done; wait; cd ../st5; ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=${SZ:-230}:-2,tile=${TL:-9x5}" -frames:v 1 ../sheet.png
