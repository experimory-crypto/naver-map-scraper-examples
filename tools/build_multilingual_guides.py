"""Render the guide catalog, localized alternate links, downloads, and sitemap."""
import csv
import json
import re
from collections import defaultdict
from hashlib import sha256
from html import escape as esc
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://experimory-crypto.github.io/naver-map-scraper-examples/'
REPO = 'https://github.com/experimory-crypto/naver-map-scraper-examples'
ACTOR = 'https://apify.com/magenta_courser/'
OUT = ROOT / 'docs'
SOURCES = ROOT / 'tools'
LANG = {
 'ko': dict(code='ko', label='한국어', site='한국 데이터 실무 가이드', home='한국 데이터를 업무에 쓰는 법', desc='쇼핑·리뷰·검색 데이터를 업무에 쓰는 방법과 직접 따라 할 수 있는 예제.', fictional='아래는 실제 수집 결과가 아닌 가상 예시입니다.', scenario='예시 결과', steps='따라 하기', caveat='해석할 때 주의할 점', sources='내 데이터로 해보기', doc='예제·입력 안내', actor='Apify 기능과 가격', run='Apify에서 직접 실행할 때는 계정이 필요하고 요금이 적용될 수 있습니다.', csv='예시 CSV 받기', all='전체 가이드', jump='주제 바로가기', skip='본문으로 건너뛰기', missing='값 없음'),
 'en': dict(code='en', label='English', site='Korean Data Field Guides', home='Put Korean data to work', desc='Practical workflows for Korean shopping, reviews, search and more, with examples you can follow.', fictional='This example is fictional; it is not a live collection result.', scenario='Example result', steps='How to do it', caveat='What not to infer', sources='Try it on your own data', doc='Example and input reference', actor='Apify features and pricing', run='Running on Apify requires an account and may incur usage charges.', csv='Download the sample CSV', all='All guides', jump='Browse by topic', skip='Skip to content', missing='Value missing'),
 'zh': dict(code='zh-Hans', label='简体中文', site='韩国数据实务指南', home='把韩国数据用到实际工作中', desc='购物、评论、搜索等场景的实务步骤与示例。', fictional='以下是虚构示例，不是实际采集结果。', scenario='示例结果', steps='操作步骤', caveat='解读注意事项', sources='用自己的数据试一试', doc='示例与输入说明', actor='Apify 功能与计费', run='在 Apify 运行需要账号，也可能产生费用。', csv='下载示例 CSV', all='全部指南', jump='按主题浏览', skip='跳至正文', missing='缺少数据'),
}

def e(x): return esc(str(x), quote=True)
def write(path, data):
    p = OUT/path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(data, encoding='utf-8')
def load(path): return json.loads(path.read_text(encoding='utf-8'))
def route(k, slug=''): return ((k+'/') if k != 'ko' else '') + (f'guides/{slug}/' if slug else '')
def nav(k, urls):
    return ' · '.join(f'<a href="{BASE}{path}" hreflang="{LANG[c]["code"]}" lang="{LANG[c]["code"]}"' + (' aria-current="page"' if c==k else '') + f'>{LANG[c]["label"]}</a>' for c,path in urls.items())
def frame(k,title,summary,alternates,body):
    l=LANG[k]; path=alternates[k]; url=BASE+path
    alts=''.join(f'<link rel="alternate" hreflang="{LANG[c]["code"]}" href="{BASE}{p}">' for c,p in alternates.items())
    alts+=f'<link rel="alternate" hreflang="x-default" href="{BASE}{alternates["ko"]}">' if len(alternates)>1 else ''
    return f'''<!doctype html>
<html lang="{l['code']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {l['site']}</title><meta name="description" content="{e(summary)}"><link rel="canonical" href="{url}">{alts}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(summary)}"><meta property="og:url" content="{url}">
<link rel="stylesheet" href="{BASE}style.css"></head><body>
<a class="skip" href="#main">{l['skip']}</a><header><nav><a class="brand" href="{BASE}{route(k)}">{l['site']}</a><span>{nav(k,alternates)}</span></nav></header>
<main id="main">{body}</main><footer><p><a href="{REPO}">GitHub</a> · <a href="{BASE}sitemap.xml">Sitemap</a></p></footer></body></html>\n'''

def main():
    translations_path=SOURCES/'guides-existing-translations.json'
    trans=load(translations_path) if translations_path.exists() else {}
    originals=load(SOURCES/'actor-guides.json')
    legacy=[{**{a:g[a] for a in ('slug','actor','source')},'ko':g,**trans.get(g['slug'],{})} for g in originals]
    groups=list(sorted((SOURCES/'guide-catalogs').glob('*.json')))
    guides=legacy+[g for p in groups for g in load(p)]
    assert len({g['slug'] for g in guides})==len(guides),'Duplicate slugs'
    assert set(trans)<= {g['slug'] for g in legacy}, 'Translation without guide'
    titles = defaultdict(set)
    topical=defaultdict(lambda: defaultdict(list))
    site_urls=[]
    batches = {
        '2026-12-03': {
            'members': [g for p in groups if p.name.startswith('2026-12-03-') for g in load(p)],
            'ko': ('지금 바로 써먹는 데이터 가이드 100편', '가격·리뷰·매장·검색·콘텐츠. 내 업무와 닮은 상황을 골라 예시부터 열어 보세요.'),
            'en': ('100 new field guides you can use today', 'From pricing and reviews to store research, search and content. Pick a decision you need to make and start with the sample.'),
            'zh': ('100 篇拿来就能用的数据实务指南', '价格、评论、门店、搜索、内容：选一个和工作有关的问题，从示例开始。'),
        },
    }
    batches = {edition: b for edition, b in batches.items() if b['members']}
    for g in guides:
        slug=g['slug']
        assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',slug),slug
        assert re.fullmatch(r'[a-z0-9-]+',g['actor']),slug
        parsed=urlparse(g['source']); assert parsed.scheme=='https' and parsed.netloc in ('apify.com','github.com'),slug
        alternates={k:route(k,slug) for k in LANG if k in g}; assert 'ko' in alternates
        if g not in legacy: assert len(alternates)==3,slug
        for k,path in alternates.items():
            v=g[k]; l=LANG[k]
            for field in ('topic','title','summary','caution'):
                assert isinstance(v[field],str) and v[field].strip(),(slug,k,field)
            assert v['title'] not in titles[k],(slug,k,'duplicate title')
            titles[k].add(v['title'])
            assert len(v['steps'])>=3,(slug,k)
            assert (k!='ko' or re.search('[가-힣]',v['title'])) and (k!='zh' or re.search('[一-龥]',v['title'])),(slug,k,'language')
            if 'rows' in v:
                cols=v['headers']; data=v['rows']; assert len(data)>=2
                assert all(len(row)==len(cols) for row in data)
                th=''.join(f'<th scope="col">{e(x)}</th>' for x in cols)
                empty=f'<span aria-label="{l["missing"]}">·</span>'
                rows=''.join('<tr>'+''.join(f'<td>{e(x) if x else empty}</td>' for x in row)+'</tr>' for row in data)
                sample=f'<div class="scroll" role="region" aria-label="{l["scenario"]}" tabindex="0"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'
            else:
                assert isinstance(v['example'],str) and len(v['example'])>=20,(slug,k,'sample')
                cols=[l['scenario']]; data=[[v['example']]]
                sample=f'<blockquote>{e(v["example"])}</blockquote>'
            assert not any(str(x).lstrip().startswith(('=', '+', '-', '@','\t','\r')) for row in [cols,*data] for x in row),(slug,k,'CSV formula')
            (OUT/path).mkdir(parents=True,exist_ok=True)
            download = ''
            if not v.get('example_only'):
                with (OUT/path/'sample.csv').open('w',encoding='utf-8-sig',newline='') as f:
                    cw=csv.writer(f,lineterminator=chr(10)); cw.writerow(cols); cw.writerows(data)
                download = f'<p><a href="sample.csv" download>{l["csv"]}</a></p>'
            else:
                (OUT/path/'sample.csv').unlink(missing_ok=True)
            lines=[]
            for i, s in enumerate(v['steps'], 1):
                link = v.get('step_links', {}).get(str(i))
                action = ''
                if link:
                    target, label = link
                    u = urlparse(target)
                    assert u.scheme == 'https' and u.netloc == 'apify.com', (slug, target)
                    action = f'<p><a href="{e(target)}">{e(label)}</a></p>'
                if isinstance(s,list):
                    lines.append(f'<li><h3>{e(s[0])}</h3><p>{e(s[1])}</p>{action}</li>')
                else: lines.append(f'<li><p>{e(s)}</p>{action}</li>')
            body=f'''<article class="guide"><p class="tag">{e(v['topic'])}</p><h1>{e(v['title'])}</h1><p class="lede">{e(v['summary'])}</p>
<section><h2>{l['scenario']}</h2><p>{l['fictional']}</p>{sample}{download}</section>
<section><h2>{l['steps']}</h2><ol>{''.join(lines)}</ol></section><aside><h2>{l['caveat']}</h2><p>{e(v['caution'])}</p></aside>
<section><h2>{l['sources']}</h2><p><a href="{e(g['source'])}">{l['doc']}</a> · <a href="{ACTOR}{g['actor']}">{l['actor']}</a></p><p class="small">{l['run']}</p></section>
<p><a href="{BASE}{route(k)}">← {l['all']}</a></p></article>'''
            write(path+'index.html',frame(k,v['title'],v['summary'],alternates,body));site_urls.append(path)
            topical[k][v['topic']].append((v,path))
    for k in LANG:
        l=LANG[k]; path=route(k); alternates={c:route(c) for c in LANG}; groups_html=[]; jumps=[]
        for topic,entries in topical[k].items():
            anchor='topic-'+sha256(topic.encode()).hexdigest()[:10]
            cards=''.join(f'<article class="card"><h3><a href="{BASE}{p}">{e(v["title"])}</a></h3><p>{e(v["summary"])}</p></article>' for v,p in entries)
            groups_html.append(f'<section class="group" id="{anchor}"><h2>{e(topic)}</h2><div class="cards">{cards}</div></section>')
            jumps.append(f'<li><a href="#{anchor}">{e(topic)}</a></li>')
        features = []
        for edition, batch in batches.items():
            title, desc = batch[k]
            paths = {c: route(c) + f'collections/{edition}/' for c in LANG}
            grouped = defaultdict(list)
            for g in batch['members']:
                grouped[g[k]['topic']].append(g)
            chunks = []
            for topic, entries in grouped.items():
                cards = ''.join(f'<article class="card"><h3><a href="{BASE}{route(k,g["slug"])}">{e(g[k]["title"])}</a></h3><p>{e(g[k]["summary"])}</p></article>' for g in entries)
                chunks.append(f'<section class="group"><h2>{e(topic)}</h2><div class="cards">{cards}</div></section>')
            collection_body = f'<div class="hero"><h1>{e(title)}</h1><p class="lede">{e(desc)}</p><p><a href="{BASE}{route(k)}">← {l["all"]}</a></p></div>{"".join(chunks)}'
            write(paths[k]+'index.html', frame(k,title,desc,paths,collection_body))
            site_urls.append(paths[k])
            features.append(f'<p><a href="{BASE}{paths[k]}">{e(title)}</a></p>')
        body=f'<div class="hero"><h1>{l["home"]}</h1><p class="lede">{l["desc"]}</p>{"".join(features)}</div><section><h2>{l["jump"]}</h2><ul class="topic-links">{"".join(jumps)}</ul></section>{"".join(groups_html)}'
        write(path+'index.html',frame(k,l['home'],l['desc'],alternates,body));site_urls.insert(0,path)
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE+p}</loc></url>' for p in site_urls) + '</urlset>\n')
    write('.nojekyll','')
    print(f'Cohorts {len(groups)}; unique guides {len(guides)}; KO {len(titles["ko"])}, EN {len(titles["en"])}, zh-Hans {len(titles["zh"])}; sitemap {len(site_urls)}.')

if __name__=='__main__': main()
