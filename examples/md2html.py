# ---------------------------------------------------------------
# Example from The Doll Files operation.
# Specified by the founder; written by a Grok Bot agent.
# Copied from the working file on Dec 5, 2026. Code below this
# header is unchanged except lines marked [REDACTED].
# ---------------------------------------------------------------
# Source: md2html.py. Turns a manuscript in plain Markdown into bare HTML (drops the H1).

#!/usr/bin/env python3
# usage: md2html.py in.md out.html  (drops the H1)
import re,html,sys
t=open(sys.argv[1]).read()
t=re.sub(r'^# .*\n','',t,count=1).strip()
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'(?<!\*)\*(?!\*)(.+?)\*',r'<em>\1</em>',s)
    return s
out=[]
for b in re.split(r'\n\s*\n',t):
    lines=b.strip().split('\n')
    if lines[0].startswith('## '): out.append('<h2>'+inl(lines[0][3:])+'</h2>'); lines=lines[1:]
    if not lines: continue
    if all(re.match(r'\d+\.\s',l) for l in lines):
        out.append('<ol>'+''.join('<li>'+inl(re.sub(r'^\d+\.\s','',l))+'</li>' for l in lines)+'</ol>')
    elif all(re.match(r'[-*]\s',l) for l in lines):
        out.append('<ul>'+''.join('<li>'+inl(l[2:])+'</li>' for l in lines)+'</ul>')
    else: out.append('<p>'+'<br>'.join(inl(l) for l in lines)+'</p>')
open(sys.argv[2],'w').write('<html><head><meta charset=utf-8></head><body>'+'\n'.join(out)+'</body></html>')
