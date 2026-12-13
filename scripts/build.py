"""Build the two offline editions with Python 3.9+."""
from pathlib import Path
import json,html,sys
R=Path(__file__).resolve().parents[1]
D=R/'docs'
def read(path):return json.loads((R/path).read_text('utf8'))
def out(path,data):
    if '--check' in sys.argv:
        assert path.read_text('utf8')==data,path
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(data,encoding='utf8')
def esc(s):return html.escape(str(s))
def link(path,text,cl='',attrs=''):
    return f'<a class="{cl}" href="{esc(path)}" {attrs}>{text}</a>'
def ext(path,name):return link(path,esc(name)+' ↗','external','target="_blank" rel="noopener noreferrer"')
def fold(id,title,body):return f'<details id="{id}"><summary>{title}</summary><div class="body">{body}</div></details>'
lessons=read('content/lessons.json')
plan=read('curriculum/original-blueprint.json')
plan['seasons']=read('curriculum/seasons.json')
units={u['id']:u for t in plan['tracks'] for u in t['units']}
tracks={t['id']:t['title'] for t in plan['tracks']}
order=sum((s['order'] for s in plan['seasons']),[])
evidence=read('radar/sources.json')
back=read('radar/background.json')
en_tracks=dict(zip(tracks,'AI products|Data and statistics|Machine learning and recommendations|Neural networks|Language models|Images, speech and video|Retrieval and fact-checking|Agents and automation|Robots and reinforcement learning|Evaluation and impact|Computing and cost|Industry and work'.split('|')))
seasons_en=['AI at work and at home','What AI learns from','How AI makes decisions','Putting the pieces together','Choosing and running AI systems','Making sense of AI news']
focus_en=['Start at the shop counter. Follow a book from a recommendation to a warehouse and a reader.','Follow a message, photo or receipt into a model. See how changing the input changes the answer.','Trace a calculation and a decision. Locate the step that changed a prediction, a search result or a delivery.']
focus_en.extend(['Plan a book club from staff schedules and posters to reservations, returns and costs.','A second store opens. Decide what to automate, who has access and how to switch suppliers.','Check model launches, robot demos, rankings and financial reports against the questions they can answer.'])
def x(z,e):return z if lang=='zh' else e
def dest(id,locale=None):
    lc=locale or lang
    return prefix+((lc+'/'+id+'.html') if id else ('index.html' if lc=='zh' else 'en/index.html'))
def number(id):return f'{order.index(id)+1:02d}'
def title(id):return esc(lessons[id][lang]['title'])
def season(n):return x('第'+str(n)+'期','Season '+str(n))
def unitlink(id):return link(dest(id),'<span>'+number(id)+'</span> '+title(id),'smallink')
def frame(id,main):
    other=x('en','zh')
    t=title(id)+' · ' if id else ''
    start=dest(None)
    head=link(start,'<b>AI</b> '+brand,'brand')+'<nav>'+link(start+'#collection',x('全部课程','Lessons'))+link(start+'#topics',x('按主题','Topics'))+link(dest(id,other),x('English','中文'),'lang','id="switch" hreflang="'+other+'"')+'</nav>'
    footer=x('本版更新于 2026 年 12 月 13 日。资料各自的核对日期见出处。书店人物、对话和算例均为虚构。主图由 GPT 生成，课程由 AI 辅助编写，尚未经过独立专家审阅或读者试读。','Updated December 13, 2026. See individual sources for review dates. The bookshop, its characters and worked examples are fictional. AI-assisted writing and GPT illustrations. No independent expert or reader review yet.')
    return f"""<!DOCTYPE html><html lang="{x('zh-CN','en')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}{brand}</title><link rel="stylesheet" href="{prefix}assets/style.css"><script src="{prefix}assets/reader.js" defer></script></head><body id="top" data-id="{id or ''}"><header><div class="wrap">{head}</div></header><main class="wrap">{main}</main><footer class="wrap"><strong>{brand}　·　01–06</strong><p>{footer}</p>{link(start+'#about',x('资料与版本说明','About this edition'))}　{link('#top',x('回到顶部 ↑','Top ↑'))}</footer></body></html>"""
interactive=['J1','K2','D2','L1','J2','I2','K3','L3','K4','L4','C5','L5']
def card(id):
    l=lessons[id][lang]
    extra=esc(' '.join((id,number(id),tracks[id[0]],en_tracks[id[0]],lessons[id]['zh']['title'],lessons[id]['en']['title'],l['question'],l['explain'],l['example'],l['work'],l['industry'],' '.join(evidence[k][lang]['name'] for k in lessons[id]['refs'] if k.isdigit()))))
    badge=''
    if id in interactive:
        badge='　<span class="badge">'+x('可互动','Interactive')+'</span>'
        extra+=' 互动演示 interactive'
    bg=f'<img loading="lazy" width="320" height="480" src="{prefix}thumbs/{lang}/{id}.jpg" alt="">'
    return link(dest(id),f'<div class="mini">{bg}</div><div class="cardbody"><small>{number(id)}　/　{id}{badge}</small><h3>{title(id)}</h3><p>{esc(l["question"])}</p></div>','card',f'data-find="{extra}"')
def index():
    hero=x('从一家书店<br>看懂 AI 怎样工作','Discover AI in a neighborhood bookshop')
    h=f"""<div class="hero"><div><small>{x("图解课程","Illustrated course")}　/　01 — 06</small><h1>{hero}</h1><p>{x("书店今晚几点关门，AI 为什么答错了？给店员配个助手，一年能省多少钱？从买书、办读书会到开分店，跟着一家书店看懂 AI。","Which book should I buy? When does the store close? Did my reservation go through? Follow readers, staff and a warehouse cart through 72 illustrated lessons.")}</p>
    <div class="buttons">{link(dest("A0"),x('从第 1 课开始　→','Start at lesson 1　→'),'primary')}{link(dest("G0"),x('先看书店几点关门','Try the closing-time story'),'outline')}{link('#s4',x('接着读第四期 →','Continue at season 4 →'),'outline')}</div></div>
    <a class="heroPic" href="{dest('G0')}" aria-label="{title('G0')}"><img src="{prefix}posters/{lang}/G0.png" alt=""></a></div>"""
    h+='<div class="lead" id="collection"><h2>'+x('六期 · 72 课','72 lessons in six seasons')+'</h2><div class="tools" hidden><input type="search" aria-label="'+x('搜索课程','Search lessons')+'" placeholder="'+x('搜索课名、场景或编号','Search a topic, example or ID')+'" id="q"><button id="clear">'+x('清空','Clear')+'</button></div></div>'
    h+='<div class="quick" hidden><button id="showdemos" type="button" aria-pressed="false">'+x('只看 12 个互动演示','Show 12 interactive examples')+'</button><span>'+x('也能搜行业案例，试试“机器人”“千问”或“退货”。','Try a term like robot, checkout or shipping.')+'</span></div>'
    h+='<div class="seasons">'+''.join(link('#s'+str(i),season(i)+'　'+x(plan['seasons'][i-1]['name'],seasons_en[i-1])) for i in range(1,7))+'</div><div id="results" role="status"></div>'
    for i,s in enumerate(plan['seasons']):
        h+=f'<section class="season" id="s{i+1}"><small>{season(i+1)}　/　{12*i+1:02d}–{12*i+12}</small><h2>{x(s["name"],seasons_en[i])}</h2><p>{x(s["focus"],focus_en[i])}</p><div class="cards">'+''.join(card(id) for id in s['order'])+'</div></section>'
    h+='<section id="topics"><h2>'+x('按主题读完六课','Six lessons per topic')+'</h2><p>'+x('每个主题从日常问题讲起，最后看实际工作和行业证据。','Start with an everyday observation, meet the key concepts, then follow the mechanism through to business decisions.')+'</p>'
    for k in tracks:
        h+='<div class="path"><b>'+x(tracks[k],en_tracks[k])+'</b>'+''.join(unitlink(k+str(i)) for i in range(6))+'</div>'
    h+='</section><section id="about"><h2>'+x('资料与版本说明','About this edition')+'</h2><p>'+x('建议先看图，再展开例子和原理。无需登录或做题。每课附有出处，日期指资料发表或更新的时间。六期共 72 课。书店算例与企业披露分别标明。','Read the poster first, then open the worked example and explanation. No account or assignments. Dates refer to publications or updates. All six seasons are included.')+'</p>'
    h+=fold('how',x('参考课程与编排','Courses that informed the curriculum'),'<p>'+x('高校课程用于检查知识覆盖和顺序，书店讲解和构图独立设计。','These syllabi informed topic coverage and prerequisites. The bookshop stories and illustrations were developed separately.')+'</p>'+'<br>'.join(ext(r['url'],x(r['course'],s)) for r,s in zip(plan['university_references'],['Stanford CS221','Stanford CS336','MIT 6.036','MIT 6.S191','Princeton COS 324','Carnegie Mellon 17-445'])))
    h+=fold('updates',x('产业资料与复核日','Industry sources and review dates'),''.join(f'<p>{r["source_date"]}　{ext(r["url"],r[lang]["name"])}<br>{esc(r[lang]["body"])}<br><small data-due="{r["review_due"]}">{x("已核对","Checked")} {r["checked"]}　·　{x("计划复核","Review due")} {r["review_due"]}</small></p>' for r in evidence.values() if r['units']))
    return frame(None,h+'</section>')
def lesson(id):
    l=lessons[id][lang]
    u=units[id]
    image=prefix+f'posters/{lang}/{id}.png'
    alt=esc(' '.join(l['captions']+[l['takeaway']]))
    previous=order[order.index(id)-1] if id!=order[0] else None
    successive=order[order.index(id)+1] if id!=order[-1] else None
    fig=link(image,f'<img class="poster" alt="{alt}" width="1024" height="1536" src="{image}">','image','id="image"')
    fig+='<div class="figTools">'+link(image,x('放大主图 ↗','Enlarge ↗'),'outline','id="expand"')+link(image,x('下载原图 ↓','Download ↓'),'outline',f'download="{id}-{lang}.png"')+'</div>'
    fig+=f'<dialog id="zoom"><button id="close">{x("关闭","Close")} ×</button><img alt="{alt}"></dialog>'
    intro=link(dest(None)+'#s'+str(u['season']),season(u['season']),'return')+f'　/　{number(id)}　·　{id}　/　'+x(tracks[id[0]],en_tracks[id[0]])
    body='<div class="page"><div class="heading"><small>'+intro+'</small><h1>'+title(id)+'</h1><h2>'+esc(l['question'])+'</h2></div><figure>'+fig+'</figure><div class="story">'
    body+='<p class="takeaway">'+esc(l['takeaway'])+'</p>'
    if id=='E2' and lang=='zh': body+='<p>还不能。模型会汇总多处信息，只看一个位置的权重，无法确定它怎样理解这个代词。</p>'
    body+=fold('mechanism',x('原理与完整例子','How it works'),'<p>'+esc(l['explain'])+'</p><p class="example">'+esc(l['example'])+'</p><p>'+esc(l['limit'])+'</p>')
    if id in interactive:
        body+='<div id="demo" hidden></div>'
    note='';refs=''
    for r in lessons[id]['refs']:
        if r.isdigit():
            e=evidence[r];a=e[lang]
            note+=f'<div class="note"><small>{e["source_date"]}　·　{ext(e["url"],a["name"])}</small><p>{esc(a["body"])}</p><small data-due="{e["review_due"]}">{x("已核对","Checked")} {e["checked"]}　·　{x("计划复核","Review due")} {e["review_due"]}</small></div>'
        else:refs+='<p>'+ext(back[r]['url'],back[r]['name'])+'<br><small>'+x('已核对 ','Checked ')+back[r]['checked']+'</small></p>'
    body+=f'<p class="job">{esc(l["work"])}</p>'
    body+=fold('evidence',x('行业实例 · ','In practice · ')+esc(l['industry']),note+refs+'<p class="dim">'+x('图中的书店场景是教学示例，不能据此推断某家公司的内部实现。','The shop is an illustration, not a reconstruction of any firm’s internal system.')+'</p>')
    body+=fold('text',x('主图文字版','Poster in words'),'<ol>'+''.join('<li>'+esc(c)+'</li>' for c in l['captions']+[l['takeaway']])+'</ol>')
    if u['prerequisites']:body+='<div class="morelinks"><b>'+x('相关基础','Before this lesson')+'</b>'+''.join(unitlink(i) for i in u['prerequisites'])+'</div>'
    body+='<div class="morelinks"><b>'+x('同主题延伸','More on this topic')+'</b>'+''.join(unitlink(id[0]+str(i)) for i in range(6) if str(i)!=id[1] and id[0]+str(i) not in u['prerequisites'])+'</div></div></div>'
    body+='<div class="pn">'+link(dest(previous),'← '+(x('上一课','Previous')+' · '+title(previous) if previous else x('回到目录','Contents')))+link(dest(successive),(x('下一课','Next')+' · '+title(successive) if successive else x('回到目录','Contents'))+' →')+'</div>'
    return frame(id,body)
for lang in ('zh','en'):
    brand=x('图解 AI 世界','AI, Explained Visually')
    prefix=x('','../')
    out(D/x('index.html','en/index.html'),index())
    prefix='../'
    for id in order:out(D/lang/(id+'.html'),lesson(id))
print('Verified' if '--check' in sys.argv else 'Built','2 indexes and 144 lesson pages')

