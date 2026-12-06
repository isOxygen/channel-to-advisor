# Confere as citações `id [mm:ss]` da doutrina contra os fichamentos.
# Para cada id citado: o fichamento existe? Cada [mm:ss] colado ao id (em sequência, "[a] [b]" ou "[a]–[b]") aparece no fichamento desse id?
# Uso (de <corpus>/): python3 -I _build/conferir_doutrina.py ../doctrine.md
import re, sys, os
doc = sys.argv[1] if len(sys.argv) > 1 else '../doctrine.md'
fich = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fichamentos')
txt = open(doc, encoding='utf-8').read()
cit = re.compile(r'(?<![A-Za-z0-9_-])([A-Za-z0-9_-]{11})((?:\s*(?:–|-|,)?\s*\[\d{1,3}:\d{2}\])+)')
ts = re.compile(r'\[(\d{1,3}:\d{2})\]')
cache, total, falhas = {}, 0, []
for m in cit.finditer(txt):
    vid = m.group(1)
    if not re.search(r'[A-Z0-9_-]', vid):  # palavra comum de 11 letras minúsculas
        continue
    path = os.path.join(fich, vid + '.md')
    if vid not in cache:
        cache[vid] = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    linha = txt.count('\n', 0, m.start()) + 1
    for t in ts.findall(m.group(2)):
        total += 1
        if cache[vid] is None:
            falhas.append(f'linha {linha}: {vid} sem fichamento')
        elif f'[{t}]' not in cache[vid]:
            falhas.append(f'linha {linha}: {vid} [{t}] não está no fichamento')
print(f'{total} citações id [mm:ss] conferidas, {len(set(cache))} vídeos distintos, {len(falhas)} falhas')
for f in falhas: print('  ' + f)
sys.exit(1 if falhas else 0)
