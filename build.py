"""Build the public catalog and the standalone reading copy."""
import base64,json,re
from pathlib import Path
root=Path(__file__).resolve().parent
site=root/'docs'
laws=json.loads((root/'catalog.json').read_text())
seen=set()
for b in laws:
    key=b['key']
    if not re.fullmatch(r'[0-9]{2,}-[A-Z0-9]+',key) or key in seen:
        raise ValueError(key)
    seen.add(key)
    md=(root/'ทบทวน'/(key+'.md')).read_text()
    b['rows']=[[n,t,1] for n,t in re.findall(r'^\| (\d[^|]*?) \| ([^|]+?) \|$',md,re.M)]
    b['quiz']=re.findall(r'^\*\*(.*?)\*\* *\n(.+)',md,re.M)
    b['url']='./pdf/'+key+'.pdf'
    pdf=site/b['url']
    if not b['rows'] or not b['quiz'] or not pdf.read_bytes().startswith(b'%PDF-'):
        raise ValueError(key)
    print(key,len(b['rows']),len(b['quiz']))
(site/'data').mkdir(exist_ok=True)
(site/'data/laws.json').write_text(json.dumps(laws,ensure_ascii=False,indent=2))
for b in laws:
    b['url']='data:application/pdf;base64,'+base64.b64encode((site/b['url']).read_bytes()).decode()
html=(site/'index.html').read_text()
(root/'Offline.html').write_text(html.replace('const seed=[]','const seed='+json.dumps(laws).replace('<',r'\u003c')))
