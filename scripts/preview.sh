#!/bin/sh
# Render README.md with GitHub's own Markdown renderer into preview.html
# (a GitHub-like page, dark or light to match the system) so it can be checked before pushing.
cd "$(dirname "$0")/.." || exit 1
BODY=$(gh api markdown -f mode=gfm -f context=rahulsalunke-design/rahulsalunke-design -f text="$(cat README.md)")
cat > preview.html <<HTML
<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Profile preview</title>
<style>
body{margin:0;background:#0d1117;color:#e6edf3;font:16px -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
.box{max-width:880px;margin:32px auto;box-sizing:border-box;border:1px solid #30363d;border-radius:6px;padding:24px}
.hdr{font-size:12px;color:#8b949e;margin:-8px 0 16px}
img{max-width:100%;box-sizing:border-box}
@media (max-width:767px){.box{margin:12px;padding:12px}}a{color:#4493f8}p{margin:0 0 16px}
@media (prefers-color-scheme:light){body{background:#fff;color:#1f2328}.box{border-color:#d1d9e0}.hdr{color:#59636e}a{color:#0969da}}
</style>
<div class="box"><div class="hdr">rahulsalunke-design / README.md</div>
$BODY
</div>
HTML
echo "wrote preview.html"
