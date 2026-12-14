import sys, re, pathlib
# Converte VTT (auto-legenda do YouTube, com linhas repetidas/rolling) em texto limpo com carimbo [mm:ss] a cada ~30s.
def clean(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'&nbsp;|&amp;', lambda m: {'&nbsp;':' ','&amp;':'&'}[m.group(0)], s)
    return s.strip()
def parse(path):
    txt = pathlib.Path(path).read_text(encoding='utf-8', errors='ignore')
    blocks = re.split(r'\n\s*\n', txt)
    out=[]; last=''
    for b in blocks:
        lines=[l for l in b.strip().split('\n') if l.strip()]
        if not lines: continue
        m = re.match(r'(\d+):(\d+):(\d+)[\.,](\d+)\s+-->', lines[0]) or (len(lines)>1 and re.match(r'(\d+):(\d+):(\d+)[\.,](\d+)\s+-->', lines[1]))
        if not m: continue
        t = int(m.group(1))*3600+int(m.group(2))*60+int(m.group(3))
        payload = lines[1:] if '-->' in lines[0] else lines[2:]
        rows = [' '.join(clean(line).split()) for line in payload]
        rows = [row for row in rows if row]
        if not rows: continue
        # Remove only a repeated full line, preserving numbers like 10 and 100.
        fresh = rows[1:] if rows[0] == last else rows
        last = rows[-1]
        if fresh:
            out.append((t, ' '.join(fresh)))
    # merge into ~30s paragraphs
    paras=[]; cur=[]; t0=None
    for t,tx in out:
        if t0 is None: t0=t
        cur.append(tx)
        if t-t0>=30:
            paras.append(f"[{t0//60:02d}:{t0%60:02d}] "+' '.join(cur)); cur=[]; t0=None
    if cur: paras.append(f"[{(t0 or 0)//60:02d}:{(t0 or 0)%60:02d}] "+' '.join(cur))
    return '\n'.join(paras)
if __name__=='__main__':
    for p in sys.argv[1:]:
        print(parse(p))
