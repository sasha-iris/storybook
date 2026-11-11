#!/bin/bash
# Headless Chrome screenshots: desktop 1440 wide and mobile 390 wide, first ~3 screens.
# Reads urls.tsv (company<TAB>NN_page<TAB>url). Skips files that exist. 45 s limit per shot.
cd "$(dirname "$0")"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MOB="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"
shot() { # out size url [ua]
  [ -s "$1" ] && return
  perl -e 'alarm 45; exec @ARGV' "$CH" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=8000 \
    --user-data-dir=/private/tmp/claude-501/chshot ${4:+--user-agent="$4"} --window-size="$2" --screenshot="$1" "$3" >/dev/null 2>&1
}
while IFS=$'\t' read -r co page url; do
  [ -z "$co" ] && continue; mkdir -p "screenshots/$co"
  shot "screenshots/$co/${co}_${page}_desktop.png" 1440,2700 "$url"
  shot "screenshots/$co/${co}_${page}_mobile.png" 390,2500 "$url" "$MOB"
  echo "$co $page $( [ -s screenshots/$co/${co}_${page}_desktop.png ] && echo ok || echo FAILED )"
done < urls.tsv
