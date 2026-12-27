#!/bin/bash
set -eu
export HOME="$PWD/preview/home" XDG_SESSION_TYPE=x11
mkdir -p "$HOME/.config/clipharbor"
printf '[main]\nauto_zoom=false\nclick_sound=false\nminimize_to_tray=false\n' > "$HOME/.config/clipharbor/config.ini"
app=package/usr/bin/clipharbor
"$app" --show &
pid=$!
sleep 4
kill -0 "$pid"
import -window root -trim +repage preview/console.png
"$app" --screenshot
sleep 2
"$app" --start
sleep 6
"$app" --stop
sleep 4
"$app" --quit
find "$HOME" -name '*.png' -size +0 | grep .
video=$(find "$HOME" -name '*.mp4' | head -1)
ffprobe -v error -select_streams v -show_entries stream=codec_name "$video"
ffmpeg -v error -i "$video" -f null -
wait "$pid"
python3 -m unittest test_clips
/usr/bin/python3 package/usr/share/clipharbor/clips.py &
tool=$!
sleep 4
kill -0 "$tool"
import -window root -trim +repage preview/tools.png
kill "$tool"
