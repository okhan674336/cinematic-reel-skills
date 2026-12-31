#!/usr/bin/env bash
# Full render with two workers; safe to run again, it only draws missing frames. usage: render.sh [seconds to wait]
# Background work may only move while a command is running, so call this again until it prints ALL DONE.
W=${1:-540}; cd "$(dirname "$0")"
pgrep -f "rend.py [01] 2" >/dev/null || { FILM_PORT=8123 setsid nohup python3 rend.py 0 2 > r0.log 2>&1 & FILM_PORT=8133 setsid nohup python3 rend.py 1 2 > r1.log 2>&1 & }
for ((i=0;i<W;i+=5)); do grep -q DONE r0.log 2>/dev/null && grep -q DONE r1.log 2>/dev/null && { echo ALL DONE; break; }; sleep 5; done
ls fr/*.jpg 2>/dev/null | wc -l; tail -n 1 r0.log; tail -n 1 r1.log
