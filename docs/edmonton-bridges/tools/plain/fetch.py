import urllib.request,urllib.parse,json,time
q='''[out:json][timeout:90];
way(50.80,-114.40,51.25,-113.80)["highway"~"^(motorway|trunk)$"]["ref"~"(^|;) ?201"]->.h;
.h out tags geom;
way(around.h:700)["bridge"]["bridge"!="no"];
out tags geom;'''
for k in range(5):
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.de/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'scenery-research/1.0'}),timeout=100).read(); json.loads(r); open('../osm/ring.json','wb').write(r); break
    except Exception as e: print(e); time.sleep(8)
E=json.loads(r)['elements']; import collections
H=[e for e in E if '201' in e['tags'].get('ref','') and e['tags'].get('highway') in('motorway','trunk')]; B=[e for e in E if e['tags'].get('bridge')]
print(len(E),'ring ways',len(H),'bridge ways',len(B)); print(collections.Counter(e['tags'].get('highway') or 'rail:'+str(e['tags'].get('railway')) for e in B)); print(collections.Counter(e['tags'].get('name') for e in H).most_common(12))
la=[p['lat'] for e in H for p in e['geometry']];lo=[p['lon'] for e in H for p in e['geometry']]; print(min(la),max(la),min(lo),max(lo))
