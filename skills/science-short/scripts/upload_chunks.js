// Browser snippets for getting a >3.8 MB video into YouTube Studio through Claude in Chrome.
// Run each block with javascript_tool (action javascript_exec) on the studio.youtube.com tab.

// ---- 1. RECEIVER: run once on the Studio tab (before opening the upload dialog is fine).
//      Adds a hidden file input; every file put into it is stored in window.__chunks by name.
(() => {
  window.__chunks = window.__chunks || {};
  let el = document.getElementById('__kyun_chunk');
  if (!el) {
    el = document.createElement('input');
    el.type = 'file';
    el.multiple = true;
    el.id = '__kyun_chunk';
    el.setAttribute('aria-label', 'kyun chunk receiver');
    el.style.cssText = 'position:fixed;left:0;top:0;width:1px;height:1px;opacity:0.01';
    document.body.appendChild(el);
    el.addEventListener('change', async () => {
      for (const f of el.files) window.__chunks[f.name] = await f.arrayBuffer();
    });
  }
  return Object.keys(window.__chunks);
})();
// Then: find "kyun chunk receiver file input" to get its ref, and call file_upload once per part
// (origin https://studio.youtube.com, paths ["/home/claude/<short>/upload/part_00"], that ref).
// One part per call: each call may carry at most 3.8 MB.

// ---- 2. STATUS: check every part arrived (names + byte sizes).
Object.entries(window.__chunks || {}).map(([n, b]) => [n, b.byteLength]);

// ---- 3. ASSEMBLE + HAND TO YOUTUBE: open Create -> Upload videos first, so input[name=Filedata] exists.
//      Set FILENAME to the real file name (it becomes the default title and shows in Studio).
(async () => {
  const FILENAME = 'ShortNN_topic.mp4';
  const names = Object.keys(window.__chunks).sort();
  const blob = new Blob(names.map(n => window.__chunks[n]), { type: 'video/mp4' });
  const digest = await crypto.subtle.digest('SHA-256', await blob.arrayBuffer());
  const sha16 = [...new Uint8Array(digest)].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
  const inp = document.querySelector('input[name=Filedata]');
  if (!inp) return { error: 'open Create -> Upload videos first', parts: names.length, sha16 };
  const dt = new DataTransfer();
  dt.items.add(new File([blob], FILENAME, { type: 'video/mp4' }));
  inp.files = dt.files;
  inp.dispatchEvent(new Event('change', { bubbles: true }));
  return { parts: names.length, bytes: blob.size, sha16 };   // sha16 must equal split_for_upload.py's sha256_16
})();

// ---- 4. AFTER PUBLISHING: free the memory.
delete window.__chunks;
