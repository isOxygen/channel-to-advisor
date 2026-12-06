# Junta, de cada fichamento, as seções de doutrina num arquivo único (indice-doutrina.md), em ordem cronológica.
# Uso: python3 -I _build/digest.py  (rodar de <corpus>/)
import re, pathlib
base = pathlib.Path('.')
inv = [l.rstrip('\n').split('\t') for l in open(base/'inventario.tsv', encoding='utf-8')][1:]
KEEP = ('Pergunta', 'Regras', 'Conceitos', 'Ressalvas', 'Tensão', 'Uma linha', 'Pitch')
out = []
falt = []
for data, vid, dur, views, palavras, titulo, arq in inv:
    f = base/'fichamentos'/f'{vid}.md'
    if not f.exists():
        falt.append(vid); continue
    txt = f.read_text(encoding='utf-8')
    secs = re.split(r'\n(?=## )', txt)
    keep = [s.strip() for s in secs if s.startswith('## ') and s[3:].startswith(KEEP)]
    keep = [re.sub(r'^## ', '### ', s) for s in keep]
    meta = [l.strip() for l in txt.split('\n') if l.startswith(('Tipo:', 'Voz:'))]
    keep = (['\n'.join(meta)] if meta else []) + keep
    out.append(f'## {vid} · {data} · {titulo}\n\n' + '\n\n'.join(keep))
(base/'_build'/'indice-doutrina.md').write_text('\n\n---\n\n'.join(out), encoding='utf-8')
print('videos no indice:', len(out), '| faltam:', len(falt), falt[:10])
print('palavras:', len((base/'_build'/'indice-doutrina.md').read_text().split()))
