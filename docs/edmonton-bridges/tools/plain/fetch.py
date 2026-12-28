import urllib.request,urllib.parse,json,time
B=__import__('json').load(open('batch.json'))
q='''[out:json][timeout:170];
way(%s)["highway"~"^(motorway|trunk)$"]["ref"~"%s"]->.h;
.h out tags geom;
way(around.h:700)["bridge"]["bridge"!="no"];
out tags geom;'''%(','.join(map(str,B['bbox'])),B['ref'])
for k in range(5):
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://overpass-api.de/api/interpreter',data=urllib.parse.urlencode({'data':q}).encode(),headers={'User-Agent':'scenery-research/1.0'}),timeout=180).read(); json.loads(r); open('../osm/'+B['raw'],'wb').write(r); break
    except Exception as e: print(e); time.sleep(8)
E=json.loads(r)['elements']; import collections,re
H=[e for e in E if re.search(B['ref'],e['tags'].get('ref','')) and e['tags'].get('highway') in('motorway','trunk')]; B_=[e for e in E if e['tags'].get('bridge')]
print(len(E),'highway ways',len(H),'bridge ways',len(B_)); print(collections.Counter(e['tags'].get('highway') or 'rail:'+str(e['tags'].get('railway')) for e in B_)); print(collections.Counter(e['tags'].get('name') for e in H).most_common(12))
la=[p['lat'] for e in H for p in e['geometry']];lo=[p['lon'] for e in H for p in e['geometry']]; print(min(la),max(la),min(lo),max(lo))
