# Planalto HTML -> linhas de texto vigente (tira trechos tachados: <strike>, <s>, <del>, line-through).
import re
from html.parser import HTMLParser
BLOCK = {'p','div','br','tr','li','h1','h2','h3','h4','h5','h6','table','blockquote','center'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.out=[]; s.buf=''; s.strike=0; s.stack=[]; s.skip=0
    def flush(s):
        t = re.sub(r'\s+', ' ', s.buf).strip()
        if t: s.out.append(t)
        s.buf=''
    def handle_starttag(s, tag, a):
        a = dict(a); st = (a.get('style') or '').lower().replace(' ', '')
        if tag in ('script','style','head'): s.skip += 1
        strike = tag in ('strike','s','del') or 'line-through' in st
        if tag not in ('br','img','meta','link','hr','input'):
            s.stack.append((tag, strike))
            if strike: s.strike += 1
        if tag in BLOCK: s.flush()
    def handle_endtag(s, tag):
        if tag in ('script','style','head'): s.skip = max(0, s.skip-1)
        for i in range(len(s.stack)-1, -1, -1):
            if s.stack[i][0] == tag:
                for t, k in s.stack[i:]:
                    if k: s.strike -= 1
                del s.stack[i:]; break
        if tag in BLOCK: s.flush()
    def handle_data(s, d):
        if s.strike or s.skip: return
        s.buf += d

def html_to_lines(raw):
    m = re.search(rb'charset=["\']?([\w-]+)', raw[:3000])
    enc = m.group(1).decode() if m else 'windows-1252'
    try: html = raw.decode(enc)
    except Exception: html = raw.decode('windows-1252', 'replace')
    p = P(); p.feed(html); p.flush()
    return [l for l in p.out if l != 'Texto compilado']
