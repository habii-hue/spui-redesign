import urllib.request, urllib.parse, json, concurrent.futures, re, subprocess
from html.parser import HTMLParser
from pathlib import Path

BASE='https://spuiloilo.edu.ph/'
OUT=Path(__file__).parent
class Page(HTMLParser):
 def __init__(self):
  super().__init__(); self.links=[]; self.images=[]; self.text=[]; self.skip=0
 def handle_starttag(self,t,a):
  d=dict(a)
  if t in ('script','style'): self.skip+=1
  if t=='a' and d.get('href'): self.links.append(d['href'])
  if t=='img': self.images.append(d)
 def handle_endtag(self,t):
  if t in ('script','style'): self.skip=max(0,self.skip-1)
 def handle_data(self,d):
  if not self.skip and d.strip(): self.text.append(d.strip())
def get(url):
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  raw=subprocess.check_output(['curl.exe','-sSL','--fail','--max-time','30',url]).decode('utf-8','replace'); p=Page(); p.feed(raw)
  return {'url':url,'text':'\n'.join(p.text),'images':p.images,'links':p.links}
 except Exception as e: return {'url':url,'error':str(e)}
home=get(BASE)
urls=list(dict.fromkeys(urllib.parse.urljoin(BASE,u) for u in home['links'] if ('page_id=' in u or '?p=' in u) and 'spuiloilo.edu.ph' in urllib.parse.urljoin(BASE,u)))
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: pages=[home]+list(pool.map(get,urls))
(OUT/'site-audit.json').write_text(json.dumps(pages,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pages_reviewed':len(pages),'errors':[p['url'] for p in pages if 'error'in p]},ensure_ascii=True))

