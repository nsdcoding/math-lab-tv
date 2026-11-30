#!/bin/bash
# quick low-quality render for QA iteration: ./qrender.sh stem
cd "$(dirname "$0")"
for f in "$@"; do c=$(grep -oP 'class \K\w+(?=\(Base\))' scenes/$f.py | head -1)
  manim -ql --disable_caching --media_dir build/media scenes/$f.py $c > build/q_$f.log 2>&1 && echo "$c ok $(tr -d ' \n' < build/qa/$c.json)" || { echo "$c FAILED"; tail -15 build/q_$f.log; } &
done; wait
