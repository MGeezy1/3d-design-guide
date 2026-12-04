"""Turn an HTML export of the guide doc into the GitHub Pages site (index.html).

Usage: python3 build.py <exported.html>

- swaps each diagram embed for its PNG in images/
- fills the empty ```toc``` block with links to the section headings
- drops the byline (it holds an internal account id)
- wraps everything in a styled, printable page
"""
import html as h
import re
import sys

DIAGRAMS = {
    "f5228e24-044d": "workflow",
    "ed54ec3d-1417": "overhang-clearance",
    "4c597d1c-3a2e": "phone-stand",
    "bdb6c65a-69f9": "walls-infill-layers",
    "3a08b635-872a": "first-layer",
    "76c1d04e-63a6": "cnc-basics",
}

CSS = """
body{font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;max-width:820px;margin:2rem auto;padding:0 1.2rem;line-height:1.65;color:#1f2328;font-size:17px}
h1{font-size:2rem;line-height:1.25;margin-bottom:.3rem}
h2{margin-top:3rem;padding:.4rem 0 .4rem .8rem;border-left:5px solid #0969da;background:#f6f8fa;border-radius:0 6px 6px 0}
h3{margin-top:1.8rem;color:#24292f}
blockquote{margin:1rem 0;padding:.8rem 1rem;background:#ddf4ff;border-left:4px solid #0969da;border-radius:0 6px 6px 0}
blockquote p{margin:0;font-weight:500}
table{border-collapse:collapse;width:100%;margin:1rem 0;font-size:.92rem;display:block;overflow-x:auto}
th,td{border:1px solid #d0d7de;padding:.5rem .65rem;text-align:left;vertical-align:top}
th{background:#f6f8fa}tr:nth-child(even) td{background:#fbfcfd}
figure{margin:1.8rem 0}figure img{max-width:100%;border:1px solid #eaeef2;border-radius:8px}
figcaption{color:#57606a;font-size:.85rem;text-align:center;margin-top:.3rem}
code{background:#f6f8fa;padding:.1rem .3rem;border-radius:4px;font-size:.9em}
li{margin:.25rem 0}li p{margin:0}
ul:has(input[type=checkbox]){list-style:none;padding-left:.5rem}
nav.toc{background:#f6f8fa;border:1px solid #d0d7de;border-radius:8px;padding:.6rem 1.2rem}
nav.toc ol{margin:.3rem 0;padding-left:1.4rem;columns:2}
.meta{color:#57606a;margin-top:0}a{color:#0969da}
@media (max-width:640px){nav.toc ol{columns:1}}
@media print{body{max-width:none;font-size:12pt}h2{break-after:avoid}figure,table,blockquote{break-inside:avoid}nav.toc{display:none}}
"""


def main(src):
    s = open(src, encoding="utf-8").read()

    def embed(m):
        name, cap = DIAGRAMS[m.group(1)], m.group(2)
        return f'<figure><img src="images/{name}.png" alt="{cap}"><figcaption>{cap}</figcaption></figure>'

    s, n = re.subn(r'<figure data-embed="node/([\w-]+)"><figcaption>(.*?)</figcaption></figure>', embed, s)
    if n != len(DIAGRAMS):
        sys.exit(f"expected {len(DIAGRAMS)} diagrams, found {n}: update DIAGRAMS")

    s = re.sub(r'<p><time data-atom="date".*?</p>\n', '<p class="meta">Last updated December 2026</p>\n', s, count=1)

    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', s)
    items = "".join(
        f'<li><a href="#{i}">{re.sub(r"^[0-9]+[.] *", "", t)}</a></li>'
        for i, t in heads if not t.startswith("Welcome"))
    toc = '<p><strong>Contents</strong></p>\n<pre><code class="language-toc"></code></pre>'
    if toc not in s:
        sys.exit("contents block not found in export")
    s = s.replace(toc, f'<nav class="toc"><strong>Contents</strong><ol>{items}</ol></nav>')

    title = h.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", s).group(1))
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h.escape(title)}</title><style>{CSS}</style></head><body>
{s}
</body></html>"""
    open("index.html", "w", encoding="utf-8").write(page)
    print(f"index.html written: {n} diagrams, {len(heads)} sections")


if __name__ == "__main__":
    main(sys.argv[1])
