import json,re,unicodedata,math
from fitb import W,S
M=json.load(open('merged.json')); out=[]
smart=lambda t:' '.join(w if re.search(r'\d',w) or w in('CN','CP','CPKC','NW','SW') else w.capitalize() for w in t.split())
KN={9000000002:'Highway 627 over the mine haul road',1239517681:'Amisk Wâciw Âsokan (Beaver Hills Bridge)',61602971:'Yellowhead Highway over the Pembina River, Entwistle',26320521:'Highway 16A over the Pembina River, Entwistle'}
for i,n,D in M['sites']:
    d=D[0]; nm=next((x['name'] for x in D if x['name']),'') 
    if re.fullmatch(r'[\d;A]+',nm): nm='Highway '+nm.split(';')[0]
    hw=next((x['hw'] for x in D),'')
    if not nm: nm={'rail':'Railway bridge','path':'Footbridge'}.get(d['kind']) or ('Ramp' if 'link' in (d['hw'] or '') else 'Service road' if d['hw']=='service' else 'Local road')
    ov=''
    for kind in('rail','road','water','path'):
        for x in d['x']:
            if x[2]!=kind: continue
            t=W[x[4]]['tags']; a=t.get('name') or (t.get('ref') and 'Highway '+t['ref'].split(';')[0]) or ''
            if a and a!=nm: ov=a; break
        if ov: break
    if (not ov or ov.lower().endswith('trail')) and d['over']:
        a=re.sub(r'\(.*?\)','',d['over'].split(',')[0]).strip(' -')
        if a and not re.search('WATERCOURSE|UNKNOWN',a) and len(a)<34: ov=smart(a)
    m=re.match(r'(\d+[A-Z]?):\d+ ',ov)
    if m: ov='Highway '+m[1]
    if 'animal' in ov: ov='Anthony Henday Drive NW'
    if not ov: ov={'rail':'railway','road':'road','water':'creek'}.get((d['x'] or [[0,0,'']])[0][2],'')
    t=KN.get(d['way']) or nm+(' over '+ov if ov else '')
    slug=re.sub('[^a-z0-9]+','_',unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()).strip('_')[:44].strip('_')
    la,lo=S[i]['c']; 
    for x in D: x.pop('LO',0); x['type']=x['type'] or ''
    b=D[0]['nodes']; az=(math.degrees(math.atan2((b[-1][1]-b[0][1])*.6,b[-1][0]-b[0][0]))+50)%360
    out.append(dict(code='Z%d'%n,title=t.replace('&','and'),model='br_z%d_%s'%(n,slug),centre=[round(la,6),round(lo,6)],region='hwy2' if S[i]['R']>75 and i not in(298,299) else 'entwistle' if i in(298,299) else '75km',km=S[i]['R'],az=round(az),decks=D))
p='D:/Code/msfs-airports/scenery-edmonton-bridges/tools/plain_bridges.json'
open(p,'w',encoding='utf-8',newline='\n').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in out)+'\n]\n')
import os; print(len(out),os.path.getsize(p)); json.dump(M['skip'],open('skip.json','w'))
print('\n'.join(r['code']+' '+r['title'] for r in out))
