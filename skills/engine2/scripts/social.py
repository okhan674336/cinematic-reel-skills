"""Lighter copy for browser uploads, in pieces under the browser tool's 3.8 MB limit. usage: social.py FINAL.mp4 OUTDIR [keep]
"keep" cuts the original as it is.   social.py FINAL.mp4 OUT.mp4 phone   makes one file under 30 MB to send to a phone. Prints the checksum that the joined file must have."""
import base
import hashlib, os, shutil, subprocess as sp, sys

if len(sys.argv) == 4 and sys.argv[3] == 'phone':
    src, out = sys.argv[1:3]
    sec = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    rate = int(26e6 * 8 / sec / 1000) - 128  # kilobits a second for a file of about 26 MB
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{rate}k', '-maxrate', f'{int(rate * 1.3)}k',
            '-bufsize', f'{rate * 2}k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], check=True)
    sys.exit(print(out, f'{os.path.getsize(out) / 1e6:.1f} MB, for watching on a phone; post the full file, not this one'))
if len(sys.argv) not in (3, 4):
    sys.exit(__doc__)
src, d = sys.argv[1:3]
if os.path.exists(d):
    sys.exit(f'{d} exists; give a new folder')
os.makedirs(d)
up = os.path.join(d, 'upload.mp4')
if sys.argv[3:] == ['keep']:
    shutil.copy(src, up)
else:
    sp.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-c:v', 'libx264', '-preset', 'medium', '-b:v', '5000k', '-maxrate', '7500k',
            '-bufsize', '10000k', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
            '-movflags', '+faststart', up], check=True)
h, k = hashlib.sha256(), 0
with open(up, 'rb') as f:
    while piece := f.read(3700000):
        h.update(piece)
        with open(os.path.join(d, f'part_{k:02d}.bin'), 'wb') as o:
            o.write(piece)
        k += 1
print(k, 'pieces,', os.path.getsize(up), 'bytes, sha256', h.hexdigest())
