cd /tmp/claude-0/s/310911442315/scratchpad/web; python3 build6.py && npx esbuild main6.js --bundle --minify-syntax --outfile=m6.js --log-level=error || exit 1
timeout 200 node st6.cjs 0 title || exit 1
mkdir -p ../st6; rm -f ../st6/*; for w in 0 1 2 3; do timeout 200 node st6.cjs $w "$@" & done; wait; cd ../st6; ffmpeg -v error -y -pattern_type glob -i '*.jpg' -vf "scale=${SZ:-230}:-2,tile=${TL:-9x5}" -frames:v 1 ../sheet.png
