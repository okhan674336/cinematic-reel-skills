"""Check YouTube limits for meta.json ({"title", "desc", "tags"}) before pasting into Studio.

python3 check_meta.py meta.json
"""
import json, sys

m = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "meta.json", encoding="utf-8"))
title, desc, tags = m["title"], m["desc"], m["tags"]
tag_chars = sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)   # YouTube counts quotes on multi-word tags
hashtags = [w for w in desc.split() if w.startswith("#")]
problems = []
if len(title) > 100: problems.append(f"title {len(title)} > 100 chars")
if "<" in title + desc or ">" in title + desc: problems.append("< or > is not allowed in title/description")
if len(desc) > 5000: problems.append(f"description {len(desc)} > 5000 chars")
if tag_chars > 500: problems.append(f"tags {tag_chars} > 500 chars")
if len(hashtags) > 15: problems.append(f"{len(hashtags)} hashtags: YouTube ignores all of them above 15")
if "elevenlabs" not in desc.lower(): problems.append("missing the ElevenLabs voiceover credit line")
print(f"title {len(title)}/100  desc {len(desc)}/5000  tags {len(tags)} ({tag_chars}/500 chars)  hashtags {len(hashtags)}")
print("OK" if not problems else "FIX: " + "; ".join(problems))
