#!/bin/sh
# Usage: sh scene.sh NEW_DIRECTORY
set -eu
mkdir "$1"
cd "$1"
mkdir orders profile notes
cat > orders/runs.csv <<'CSV'
build,ms
old,100
old,120
old,110
new,80
new,90
new,85
CSV
echo 'The new checkout sends orders to a queue. A worker takes each order and sends a receipt. Local timings only. Live receipt delivery has not been observed.' > orders/delivery.md
for version in before after; do
    color='#636771'
    action=''
    if [ "$version" = after ]; then
        color='#1856d5'
        action='onclick="this.nextElementSibling.textContent=&quot;Saved&quot;"'
    fi
    cat > "profile/$version.html" <<HTML
<!doctype html>
<meta charset="utf-8">
<title>Profile preferences</title>
<style>
:root { color-scheme:light dark; font:18px system-ui }
main { margin:12vh auto; max-width:24rem; padding:2rem; border:1px solid #8888; border-radius:16px }
h1 { font-size:1.4rem; margin:0 0 1.5rem }
label { display:block; margin-bottom:1.5rem }
input { display:block; width:100%; box-sizing:border-box; margin-top:.5rem; padding:.7rem; border:1px solid #888; border-radius:6px; font:inherit }
button { font:inherit; font-weight:600; border:none; background:$color; color:white; border-radius:8px; padding:.65rem 1.7rem; cursor:pointer }
button:active { transform:scale(.94) }
button:focus { outline:3px solid #6596fa; outline-offset:3px }
output { margin-left:1rem }
</style>
<main><h1>Profile preferences</h1>
<label>Display name<input value="River"></label>
<button $action>Save</button><output></output></main>
HTML
done
