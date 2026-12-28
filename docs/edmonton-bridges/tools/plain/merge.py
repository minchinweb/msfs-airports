import json,glob,math
R={}
for f in glob.glob('fit[0-9]*.json'): R.update({int(k):v for k,v in json.load(open(f)).items()})
S=json.load(open('sites.json'))
SKIP={**{i:'service road over a covered area, not a visible bridge' for i in(97,98,99)},**{i:'ramp of the West Edmonton Mall parkades' for i in(137,138,139)},
 **{i:'inside the CYXD airport area (NAIT)' for i in(111,112,113)},**{i:'indoor pedway between buildings' for i in(117,121,130,131,132,141,142,143)},
 **{i:'Mill Creek ravine set, not to grow (PRIORITY section 9)' for i in(146,147,148)},190:'Edmonton International Airport terminal roads and pedways (the airport\'s own scenery)'}
def _at(d,s,la0,lo0,kx):
    p=[((b-lo0)*kx,(a-la0)*111290.) for a,b in d['nodes']]; s+=d['a0']
    for a,b in zip(p,p[1:]):
        l=math.dist(a,b)
        if s<=l or b==p[-1]: return a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,(b[0]-a[0])/l,(b[1]-a[1])/l
        s-=l
DROPW={31089349:'no gap',426341718:'no gap',1277880472:'no gap',295764615:'no gap',608177949:'no gap',608177944:'no gap',31851990:'no gap',459934202:'no gap',1586158173:0,1586158166:0,1586158146:0,1332641732:1,1333477693:1,549265555:2,1210672166:3,302507796:4,118554456:'no gap'}
WHY={'no gap':'less than 1.7 m between deck and ground in the 2018 LiDAR (or built later): nothing to see',0:'built after the 2018 LiDAR over a lowered Yellowhead Trail; the trench is not in the terrain',1:'light rail built after the 2018 LiDAR, height unknown',2:'inside the CYXD airport area (NAIT)',4:'parkade ramp',3:'sidewalk of the West Edmonton Mall road bridge'}
for i in list(R):
    for d in R[i]:
        if d['way'] in DROPW: d['drop']=1
out=[];n=509;listing=[]
def skipway(d): return None
for i in range(len(S)):
    if i in SKIP: listing.append((i,SKIP[i])); continue
    for d in R[i]:
        if d.get('drop'): listing.append((i,WHY[DROPW[d['way']]]))
    D=[d for d in R[i] if not d.get('drop')]
    if not D: continue
    for d in D:
        if 'LiDAR shows no deck' in d['flags']:
            for e in D:
                if e is not d and e['lid'] and 'LiDAR shows no deck' not in e['flags']and d['kind']!='rail':
                    d['lev']=sorted(e['lev']) if d['lev'][0]<=d['lev'][2] else sorted(e['lev'])[::-1]; d['flags'].append('level from twin'); break
            else:
                hi=[x for x in d['x'] if x[2] in('road','rail')]
                if hi and d['kind']!='path' or hi and d['L']>40:
                    q=lambda s:min(d['prof'],key=lambda p:abs(p[0]-s))[2]
                    need=max(q(x[0])+(7.4 if x[2]=='rail' else 5.3) for x in hi)+(1.0 if d['kind']=='path' else 1.8)
                    m=max(need,d['lev'][1]); 
                    if m>d['lev'][1]+.5: d['lev']=[max(d['lev'][0],m-.3),m,max(d['lev'][2],m-.3)]; d['flags'].append('height assumed from clearance')
    # overlap between neighbouring decks
    for a in range(len(D)):
        for b in range(a+1,len(D)):
            A,B=D[a],D[b]; la0,lo0=S[i]['c']; kx=111320*math.cos(math.radians(la0))
            P=lambda d,s:_at(d,s,la0,lo0,kx)
            pa=P(A,A['L']/2); u=pa[2:]
            best=None
            for k in range(0,41):
                q=P(B,B['L']*k/40); dx,dy=q[0]-pa[0],q[1]-pa[1]; al=dx*u[0]+dy*u[1]
                if best is None or abs(al)<abs(best[0]): best=(al,-dx*u[1]+dy*u[0],q[2]*u[0]+q[3]*u[1])
            al,t,cs=best
            if abs(al)>15 or abs(cs)<.97 or abs((sum(A['lev'])-sum(B['lev']))/3)>3: continue
            sg=1 if t>0 else -1; ea=A['t'][1] if sg>0 else -A['t'][0]; bt=B['t'] if cs>0 else [-B['t'][1],-B['t'][0]]; eb=-bt[0] if sg>0 else bt[1]
            ov=ea+eb-abs(t)
            if ov>-.2:
                c=ov/2+.15; 
                if sg>0: A['t'][1]-=c
                else: A['t'][0]+=c
                k=(0 if cs>0 else 1) if sg>0 else (1 if cs>0 else 0)
                B['t'][k]+= c if k==0 else -c
                A['flags'].append('trim %.1f'%ov); A.setdefault('inner',[]).append(sg); B.setdefault('inner',[]).append(1 if k==1 else -1)
    for d in D:
        if d['kind']=='path' and d['t'][1]-d['t'][0]<2.2: d['t']=[-1.8,1.8]
        if d['t'][1]-d['t'][0]<3: d['flags'].append('NARROW %.1f'%(d['t'][1]-d['t'][0]))
    for d in D:
        if d['lid'] and 'LiDAR shows no deck' not in d['flags']:
            g=lambda s:min(d['prof'],key=lambda p:abs(p[0]-s))[2]
            d['noapp']=[s for s,v,q in((-1,d['lev'][0],-8),(1,d['lev'][2],d['L']+8)) if v-g(q)>6]
            if not d['noapp']: d.pop('noapp')
        if d['way']==490738239 and d['L']<70:
            k=19.; d['a0']-=k; d['L']=97.; d['spans']=[19.1,29.4,29.4,19.1]; d['lev']=[1094.5,1094.1,1093.3]
            d['prof']=[[p[0]+k,*p[1:]] for p in d['prof']]; d['x']=[[x[0]+k,*x[1:]] for x in d['x']]
        if d['way']==25420716: d['lev']=[679.5,679.9,679.4]
        if d['way']==61602971: d['spans']=[37.2,24.4,87.2,63.4,76.8,24.4]
        if d['way']==1239517681: d['spans']=[44.,53.,53.,53.,45.4]
    out.append((i,n,D)); n+=1

json.dump(dict(sites=[(i,n,D) for i,n,D in out],skip=listing),open('merged.json','w'))
print(len(out),'sites',sum(len(D) for _,_,D in out),'decks, codes',out[0][1],'to',out[-1][1])
for i,n,D in out:
    for d in D:
        f=[x for x in d['flags'] if x[:4] in('trim','NARR','heig','leve')]
        if f: print(i,n,d['way'],d['name'],d['t'],[round(v,1) for v in d['lev']],f)
