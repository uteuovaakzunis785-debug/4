cd "$(dirname "$0")"; npx esbuild main8.js --bundle --minify-syntax --outfile=m8.js --log-level=error || exit 1
mkdir -p st8; rm -f st8/*; for w in 0 1 2 3; do timeout 100 node st8.cjs $w "$@" & done; wait; ffmpeg -v error -y -pattern_type glob -i 'st8/*.jpg' -vf "scale=${SZ:-260}:-2,tile=${TL:-7x3}" -frames:v 1 sheet.png
