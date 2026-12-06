# Converte as legendas da janela (janela.txt) em transcricoes/<id>-<slug>.txt e grava ../inventario.tsv em ordem cronológica.
# Uso: python3 -I montar.py  (rodar de <corpus>/_build)
import re, pathlib, unicodedata, sys
sys.path.insert(0, '.')
from vtt2txt import parse
lista = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open('lista-videos.tsv', encoding='utf-8')}
datas = dict(l.rstrip('\n').split('\t') for l in open('datas.tsv', encoding='utf-8'))
out = pathlib.Path('../transcricoes'); out.mkdir(exist_ok=True)
def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:60]
rows = []; falta = []
for vid in open('janela.txt').read().split():
    _, dur, views, titulo = lista[vid]
    vtt = next((p for p in (pathlib.Path(f'subs/{vid}.en-orig.vtt'), pathlib.Path(f'subs/{vid}.en.vtt')) if p.exists() and p.stat().st_size), None)
    if not vtt: falta.append(vid); continue
    arq = f'{vid}-{slug(titulo)}.txt'
    txt = parse(vtt); (out/arq).write_text(txt, encoding='utf-8')
    d = datas[vid]; rows.append((f'{d[:4]}-{d[4:6]}-{d[6:]}', vid, dur, views, str(len(txt.split())), titulo, arq))
rows.sort()
with open('../inventario.tsv', 'w', encoding='utf-8') as f:
    f.write('data\tid\tduracao_s\tviews\tpalavras\ttitulo\tarquivo\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print('transcritos:', len(rows), '| sem legenda:', len(falta), falta)
print('horas:', round(sum(float(r[2]) for r in rows) / 3600, 1), '| palavras:', sum(int(r[4]) for r in rows))
