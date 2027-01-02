cd "$(dirname "$0")"; python3 build9.py && npx esbuild main9.js --bundle --minify-syntax --outfile=m9.js --log-level=error || exit 1
mkdir -p st9; rm -f st9/*; for w in 0 1 2 3; do timeout 100 node st9.cjs $w "$@" & done; wait; ffmpeg -v error -y -pattern_type glob -i 'st9/*.jpg' -vf "scale=${SZ:-260}:-2,tile=${TL:-7x3}" -frames:v 1 sheet.png
