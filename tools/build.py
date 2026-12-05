"""Gera dist/jogo-das-noivas.html: um arquivo só, com tudo dentro (funciona sem internet).

Rodar:  python3 tools/build.py
"""
import base64
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIME = {'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2', '.webp': 'image/webp'}


def data_uri(path):
    ext = os.path.splitext(path)[1].lower()
    with open(path, 'rb') as f:
        return f'data:{MIME[ext]};base64,' + base64.b64encode(f.read()).decode()


def build(entry, outname):
    html = open(os.path.join(ROOT, entry), encoding='utf-8').read()
    block = re.search(r'<!--BUILD:SCRIPTS-->(.*?)<!--/BUILD:SCRIPTS-->', html, re.S)
    scripts = re.findall(r'<script src="([^"]+)"></script>', block.group(1))
    assets = {n: data_uri(os.path.join(ROOT, 'assets', n)) for n in sorted(os.listdir(os.path.join(ROOT, 'assets')))
              if os.path.splitext(n)[1].lower() in MIME}
    # fotos citadas no config.js e nas jornadas dos maridos (caminhos relativos à pasta do jogo)
    cfg = ''.join(open(os.path.join(ROOT, s), encoding='utf-8').read() for s in scripts
                  if s == 'config.js' or s.startswith('maridos/'))
    photos = {}
    for m in re.finditer(r"foto:\s*'([^']+)'", cfg):
        p = os.path.join(ROOT, m.group(1))
        if os.path.exists(p):
            photos[m.group(1)] = data_uri(p)
    parts = ['<script>window.ASSET_DATA=' + json.dumps(assets) + ';window.ASSET=(n)=>window.ASSET_DATA[n];'
             'window.PHOTO_DATA=' + json.dumps(photos) + ';window.PHOTO=(p)=>window.PHOTO_DATA[p]||p;</script>']
    for s in scripts:
        code = open(os.path.join(ROOT, s), encoding='utf-8').read().replace('</script', '<\\/script')
        parts.append(f'<script>/* {s} */\n{code}\n</script>')
    out = html.replace(block.group(0), '\n'.join(parts))
    out = out.replace("<script>window.ASSET = (n) => 'assets/' + n;</script>", '')
    out = out.replace("window.ASSET = (n) => 'assets/' + n;", '')
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    dst = os.path.join(ROOT, 'dist', outname)
    with open(dst, 'w', encoding='utf-8') as f:
        f.write(out)
    print(dst, round(os.path.getsize(dst) / 1e6, 1), 'MB')


if __name__ == '__main__':
    build('index.html', 'jogo-das-noivas.html')
    build('index-solo.html', 'jogo-celular.html')
