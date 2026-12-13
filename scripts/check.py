"""Run with Python 3.9 or later from any directory. No network access."""
import hashlib, json, re, subprocess, sys
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
if not __debug__:
    raise SystemExit('Please run without -O to enable verification.')
def load(name):
    return json.loads((ROOT/name).read_text(encoding='utf8'))
def run(name,*args):
    subprocess.run([sys.executable,str(ROOT/name),*args],check=True)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

run('scripts/build.py','--check')
run('examples/worked_examples.py')
lessons=load('content/lessons.json')
industry=load('radar/sources.json')
background=load('radar/background.json')
plan=load('curriculum/original-blueprint.json')
states=load('curriculum/status.json')
seasons=load('curriculum/seasons.json')
order=[i for s in seasons for i in s['order']]
assert len(order)==72 and len(set(order))==72 and set(order)==set(lessons)
assert [s['order'] for s in seasons]==[s['order'] for s in plan['seasons']]
assert len(states)==72 and {k for k,v in states.items() if v['status']=='published'}==set(order)
units={u['id']:u for t in plan['tracks'] for u in t['units']}
assert set(units)==set(states)
for i,l in lessons.items():
    assert i==l['id'] and l['zh']['title']==states[i]['title']
    assert units[i]['prerequisites']==states[i]['prerequisites']
    assert all(p in order[:order.index(i)] for p in units[i]['prerequisites']),i
    assert set(l['refs']) <= set(industry)|set(background) and set(l['refs']) & set(industry),i
    for lang in ('en','zh'):
        for name in ['title','question','captions','takeaway','explain','example','limit','work','industry']:
            assert l[lang][name],(i,lang,name)
for k,s in industry.items():
    assert set(s['units'])=={i for i,l in lessons.items() if k in l['refs']},k
    assert s['units'] and s['source_date'] and s['zh']['body'] and s['en']['body']
    assert date.fromisoformat(s['review_due'])>date.fromisoformat(s['checked'])
for s in list(industry.values())+list(background.values()):
    assert urlsplit(s['url']).netloc,s['url']
    date.fromisoformat(s['checked'])
print('Verified lesson order, prerequisites and references',len(industry),len(background))

expected={(i,lc) for i in order for lc in ['zh','en']}
manifest=load('visual-assets/manifest.json')
assert len(manifest)==len(expected) and {(f['id'],f['language']) for f in manifest}==expected
assert len(set(f['sha256'] for f in manifest))==len(expected)
for f in manifest:
    i,lc=f['id'],f['language']
    png,prompt=ROOT/f['file'],ROOT/f['prompt']
    assert png==DOCS/'posters'/lc/(i+'.png') and prompt==ROOT/'visual-assets/prompts'/f'{i}-{lc}.txt'
    assert png.stat().st_size==f['bytes'] and digest(png)==f['sha256'],png
    assert prompt.stat().st_size and digest(prompt)==f['prompt_sha256'],prompt
    with png.open('rb') as im: hdr=im.read(24)
    assert hdr[:8]==bytes.fromhex('89504e470d0a1a0a')
    assert (int.from_bytes(hdr[16:20],'big'),int.from_bytes(hdr[20:24],'big'))==(f['width'],f['height'])==(1024,1536)
    thumb=DOCS/'thumbs'/lc/(i+'.jpg')
    assert thumb.read_bytes()[:2]==bytes.fromhex('ffd8')
print('Verified 144 unique original images, 144 prompts and thumbnail files')

class Page(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.feed(path.read_text(encoding='utf8'))
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag=='img': assert 'alt' in a
        for k in ('href','src'):
            if k in a:self.links.append(a[k])

pages={p:Page(p) for p in DOCS.rglob('*.html')}
assert set(pages)=={DOCS/'index.html',DOCS/'en/index.html'}|{DOCS/lc/(i+'.html') for i,lc in expected}
def verify(path,url):
    u=urlsplit(url)
    if u.scheme in ('https','http'):
        assert u.netloc
        return
    assert not u.scheme and not u.netloc,(path,url)
    dest=(path.parent/unquote(u.path)).resolve() if u.path else path
    assert ROOT in dest.parents and dest.exists(),(path,url)
    if dest in pages and u.fragment:
        assert unquote(u.fragment) in pages[dest].ids,(path,url)
for path,page in pages.items():
    for url in page.links:verify(path,url)
    if path.stem in lessons:
        assert {'image','text','evidence','mechanism','switch'}<=page.ids
        assert ('demo' in page.ids)==(path.stem in {'J1','L1','D2','J2','I2','K2','K3','L3','K4','L4','C5','L5'})
        for ref in lessons[path.stem]['refs']:
            assert (industry.get(ref) or background[ref])['url'] in page.links
for md in ROOT.rglob('*.md'):
    if {'node_modules','work','.git'} & set(md.parts):continue
    for url in re.findall(r'\]\(([^)\s]+)\)',md.read_text(encoding='utf8')):verify(md,url)
print('Verified 146 HTML files, local destinations, fragments and lesson citations.')
print('All offline checks passed. External sites were not fetched.')
