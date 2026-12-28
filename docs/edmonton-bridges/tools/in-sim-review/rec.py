# rec.py CODE LOADS LINESUP NOBUMP SIDES "notes" ; o=ok b=BAD n=n/a ?=unclear ; saves the sheet when there is a problem; commits
import sys,re,subprocess,os
from PIL import Image
M='D:/Code/msfs-airports'; F='docs/edmonton-bridges/IN-SIM-REVIEW.md'; A=sys.argv[1:]; fs=[F]
t=open(f'{M}/{F}',encoding='utf8',newline='').read(); nl='\r\n' if '\r\n' in t else '\n'; t=t.replace('\r\n','\n'); done=[]
while A:
    c,m,note,*A=A; v=[{'o':'ok','b':'**BAD**','n':'n/a','?':'unclear'}[x] for x in m]; k=c.lower()
    if set(m)&set('b?'):
        p=f'docs/edmonton-bridges/in-sim/review/{c}.jpg'; os.makedirs(os.path.dirname(f'{M}/{p}'),exist_ok=True); i=Image.open(f'sheets/{k}.jpg'); i.resize((1536,640)).save(f'{M}/{p}',quality=68); fs.append(p); note+=f' [photos](in-sim/review/{c}.jpg)'
    t,n=re.subn(rf'^\| {c} \| ([^|]*) \| ([^|]*) \|.*$',lambda q:f'| {c} | {q[1]} | {q[2]} | '+' | '.join(v)+f' | 2026-12-28 | {note.strip()} |',t,flags=re.M); assert n==1,c; done.append(c)
tot=len(re.findall(r'^\| [A-Z]+\d+\w* \|',t,re.M)); left=t.count('| not checked |'); bad=len(re.findall(r'^\| [A-Z]+\d.*\*\*BAD\*\*',t,re.M))
t=re.sub(r'\*\*Progress:\*\*.*',f'**Progress:** {tot-left} of {tot} checked, {bad} with a problem.',t)
open(f'{M}/{F}','w',encoding='utf8',newline='').write(t.replace('\n',nl))
g=lambda *a:subprocess.run(['git','-C',M,*a],capture_output=True,text=True)
g('add',*fs); r=g('commit','-q','-m',f'🤖 [bridges] In-sim review: {", ".join(done)}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>','--',*fs); print(r.stderr[-300:] if r.returncode else 'committed',tot-left,'of',tot,'bad',bad)
