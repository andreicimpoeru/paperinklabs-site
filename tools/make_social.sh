#!/usr/bin/env bash
# Render the social preview cards (Open Graph / Twitter, 1200x630) from tools/social/*.html into images/,
# and the 180x180 apple-touch-icon.png.
set -euo pipefail
cd "$(dirname "$0")/.."
CHROME="${CHROME:-google-chrome}"
for card in site ink-sort ink-solitaire ink-maze; do
	"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
		--window-size=1200,630 --allow-file-access-from-files \
		--screenshot="$PWD/images/social-$card.png" "file://$PWD/tools/social/$card.html" 2>/dev/null
done
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
	--window-size=180,180 --allow-file-access-from-files \
	--screenshot="$PWD/apple-touch-icon.png" "file://$PWD/tools/social/touch-icon.html" 2>/dev/null
ls -la images/social-*.png apple-touch-icon.png
