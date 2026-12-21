import base64, os, re, subprocess, html, shutil, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
# Logos come from the usama.dev repo; point USAMA_DEV at your clone (default: a sibling folder).
USAMA_DEV = os.environ.get("USAMA_DEV", os.path.join(HERE, "..", "..", "usama.dev"))
PUB = os.path.join(USAMA_DEV, "public")
OUT = os.path.join(HERE, "..", "assets", "cards")
TMP = tempfile.mkdtemp()
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)

def data_uri(path):
    src = PUB + path
    ext = path.rsplit('.', 1)[1].lower()
    if ext in ('png', 'jpg', 'jpeg'):
        dst = f"{TMP}/{os.path.basename(path)}.png"
        subprocess.run(['sips', '-s', 'format', 'png', '-Z', '128', src, '--out', dst], capture_output=True, check=True)
        return 'data:image/png;base64,' + base64.b64encode(open(dst, 'rb').read()).decode()
    return 'data:image/svg+xml;base64,' + base64.b64encode(open(src, 'rb').read()).decode()

STYLE = """<style>
.bg{fill:#ffffff;stroke:#d1d9e0}.t{fill:#1f2328}.m{fill:#59636e}.a{fill:#8250df}.dk{display:none}
@media (prefers-color-scheme: dark){.bg{fill:#151b23;stroke:#3d444d}.t{fill:#f0f6fc}.m{fill:#9198a1}.a{fill:#c297ff}.lt{display:none}.dk{display:inline}}
text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}
</style>"""

def esc(s): return html.escape(s, quote=True)

def wrap(text, max_px, px_per_char):
    words, lines, cur = text.split(), [], ''
    for w in words:
        nxt = (cur + ' ' + w).strip()
        if len(nxt) * px_per_char <= max_px or not cur: cur = nxt
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def logo_el(path, dark, x, y, s):
    if dark:
        return (f'<image class="lt" href="{data_uri(path)}" x="{x}" y="{y}" width="{s}" height="{s}" preserveAspectRatio="xMidYMid meet"/>'
                f'<image class="dk" href="{data_uri(dark)}" x="{x}" y="{y}" width="{s}" height="{s}" preserveAspectRatio="xMidYMid meet"/>')
    return f'<image href="{data_uri(path)}" x="{x}" y="{y}" width="{s}" height="{s}" preserveAspectRatio="xMidYMid meet"/>'

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>{STYLE}<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>{body}</svg>')

def vcard(name, lines, path, dark=None, w=160, h=148, logo=44):
    """Logo on top, centred title (up to 2 lines), then small muted lines."""
    body = logo_el(path, dark, (w - logo) / 2, 16, logo)
    y = 16 + logo + 22
    for ln in wrap(name, w - 16, 7.6)[:2]:
        body += f'<text class="t" x="{w/2}" y="{y}" text-anchor="middle" font-size="13" font-weight="600">{esc(ln)}</text>'; y += 17
    for ln in lines:
        body += f'<text class="m" x="{w/2}" y="{y+1}" text-anchor="middle" font-size="11">{esc(ln)}</text>'; y += 15
    return svg(w, h, body, name)

def hcard(title, sub, path, w=272, h=76, logo=36, accent=False):
    """Logo left, title wrapped to 2 lines, muted subtitle."""
    body = logo_el(path, None, 16, (h - logo) / 2, logo)
    tl = wrap(title, w - 80, 7.2)[:2]
    y = 30 if len(tl) == 1 else 24
    for ln in tl:
        body += f'<text class="{"a" if accent else "t"}" x="66" y="{y}" font-size="13" font-weight="600">{esc(ln)}</text>'; y += 17
    body += f'<text class="m" x="66" y="{y+2}" font-size="11">{esc(sub)}</text>'
    return svg(w, h, body, title)

def stat(value, label, w=160, h=72):
    body = (f'<text class="a" x="{w/2}" y="36" text-anchor="middle" font-size="24" font-weight="700">{esc(value)}</text>'
            f'<text class="m" x="{w/2}" y="56" text-anchor="middle" font-size="11">{esc(label)}</text>')
    return svg(w, h, body, f'{value} {label}')

def write(name, content):
    open(f'{OUT}/{name}.svg', 'w').write(content); return f'assets/cards/{name}.svg'
