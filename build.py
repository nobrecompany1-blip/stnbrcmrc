"""Monta a pasta `publicar/` com só os arquivos que o site usa.

Rode depois de qualquer mudança no index.html ou nas imagens:

    python build.py

Depois faça commit e push; no cPanel, em Git Version Control, clique em
"Deploy HEAD Commit". O .cpanel.yml copia `publicar/` para o public_html.
"""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'publicar')

# pastas do kit que os scripts carregam sozinhos (por import), não pelo HTML
KIT_FOLDERS = ['assets/ui']
EXTRA_FILES = ['share.jpg']


def main():
    html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    refs = sorted(set(m for m in re.findall(r'(?:src|href)="([^"#:]+)"', html) if m.startswith('assets/')))

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)

    missing = []
    for rel in refs + EXTRA_FILES:
        src = os.path.join(ROOT, rel)
        if not os.path.isfile(src):
            missing.append(rel)
            continue
        dst = os.path.join(OUT, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)

    for rel in KIT_FOLDERS:
        shutil.copytree(os.path.join(ROOT, rel), os.path.join(OUT, rel), dirs_exist_ok=True)

    shutil.copy2(os.path.join(ROOT, 'index.html'), os.path.join(OUT, 'index.html'))

    files = sum(len(f) for _, _, f in os.walk(OUT))
    size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(OUT) for f in fs)
    print(f'publicar/: {files} arquivos, {size / 1024 / 1024:.1f} MB')
    if missing:
        print('FALTANDO (o HTML cita, mas o arquivo não existe):')
        for m in missing:
            print('  ', m)
        raise SystemExit(1)


if __name__ == '__main__':
    main()
