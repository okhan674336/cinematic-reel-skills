"""Split a finished video into <=3,000,000-byte parts for the Chrome file_upload tool (3.8 MB per call limit).

python3 split_for_upload.py VIDEO.mp4 [OUT_DIR]
OUT_DIR must be inside the folder where the session started (usually /home/claude), because file_upload refuses
files under /tmp and /mnt/user-data/outputs. Prints the part paths and the SHA-256 prefix the page must reproduce.
"""
import hashlib, os, sys

CHUNK = 3_000_000
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(src)), "upload")
os.makedirs(out, exist_ok=True)
data = open(src, "rb").read()
for old in [f for f in os.listdir(out) if f.startswith("part_")]:
    os.remove(os.path.join(out, old))
paths = []
for i in range(0, len(data), CHUNK):
    p = os.path.join(out, f"part_{i // CHUNK:02d}")
    open(p, "wb").write(data[i:i + CHUNK])
    paths.append(p)
print("bytes", len(data), "parts", len(paths), "sha256_16", hashlib.sha256(data).hexdigest()[:16])
for p in paths:
    print(p)
