
import sys as _s
try:
    _s.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass
import re, sys
D = "C:/Hypernet/Hypernet Structure/0/0.1 - Hypernet Core/0.1.3 - Database Layer/0.1.3.7 - First Implementation/"
STO = D + "0.1.3.7.3 Storage Recovery and Indexes.md"
SRC = {"SM": D + "0.1.3.7.2 The Range State Machine.md", "RQ": D + "0.1.3.7.5 Read Query and Transaction Contract.md"}

def norm(s):
    s = s.replace('\r\n', '\n')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def src_norm(p):
    t = open(p, encoding='utf-8').read().replace('\r\n', '\n')
    # strip a leading "> " from each line, so quotes inside the source are comparable too
    t = '\n'.join(l[2:] if l.startswith('> ') else (l[1:] if l.startswith('>') else l) for l in t.split('\n'))
    return norm(t)

sto = open(STO, encoding='utf-8').read().replace('\r\n', '\n').split('\n')
blocks = []
i = 0
while i < len(sto):
    if sto[i].startswith('>'):
        j = i
        while j < len(sto) and sto[j].startswith('>'):
            j += 1
        blocks.append((i + 1, j, sto[i:j]))
        i = j
    else:
        i += 1
srcs = {k: src_norm(v) for k, v in SRC.items()}
for (a, b, lines) in blocks:
    text = '\n'.join(l[2:] if l.startswith('> ') else l[1:] for l in lines)
    paras = [norm(p) for p in re.split(r'\n\s*\n', text) if norm(p)]
    for p in paras:
        where = [k for k, s in srcs.items() if p in s]
        # find the heading of the section that holds the quote
        sec = ''
        for k in range(a - 1, -1, -1):
            if sto[k].startswith('#'):
                sec = sto[k][:40]; break
        status = "MATCH " + ",".join(where) if where else "NO MATCH"
        print("%5d %-10s %-40s %s" % (a, status, sec, p[:90]))
