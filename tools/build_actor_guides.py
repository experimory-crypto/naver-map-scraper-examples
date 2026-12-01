"""Build the static data workflow guides: python3 tools/build_actor_guides.py."""
import csv
import json
import re
from collections import defaultdict
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs'
BASE = 'https://experimory-crypto.github.io/naver-map-scraper-examples/'
REPO = 'https://github.com/experimory-crypto/naver-map-scraper-examples'
ACTOR = 'https://apify.com/magenta_courser/'
GUIDES = json.loads((ROOT / 'tools/actor-guides.json').read_text())
NAME = '한국 데이터 실무 가이드'

def write(path, body):
    p = OUT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body, encoding='utf-8')

def frame(title, summary, path, body):
    dest = BASE + path
    return f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | {NAME}</title><meta name="description" content="{e(summary,quote=True)}"><link rel="canonical" href="{dest}">
<meta property="og:title" content="{e(title,quote=True)}"><meta property="og:description" content="{e(summary,quote=True)}"><meta property="og:url" content="{dest}">
<link rel="stylesheet" href="{BASE}style.css"></head><body>
<a class="skip" href="#main">본문으로 건너뛰기</a><header><nav aria-label="주 메뉴"><a class="brand" href="{BASE}">{NAME}</a><a href="{REPO}">GitHub 예제</a></nav></header>
<main id="main">{body}</main><footer><p>{NAME} · 실무 예제 및 공개 문서</p><p><a href="{REPO}/issues">예제 개선 제안</a> · <a href="{BASE}sitemap.xml">사이트맵</a></p></footer></body></html>
'''

def card(g):
    return f'<article class="card"><p class="tag">{e(g["topic"])}</p><h3><a href="{BASE}guides/{g["slug"]}/">{e(g["title"])}</a></h3><p>{e(g["summary"])}</p></article>'

slugs, titles, cases = set(), set(), set()
by_topic = defaultdict(list)
for g in GUIDES:
    slug = g['slug']
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug) and slug not in slugs, slug
    assert g['title'] not in titles and len(g['steps']) >= 3 and len(g['rows']) >= 2
    assert all(len(v) == len(g['headers']) for v in g['rows'])
    assert all(not str(v).lstrip().startswith(('=', '+', '-', '@', '\t', '\r')) for row in g['rows'] for v in row)
    assert g['caution'] and g['source'].startswith('https://') and re.fullmatch(r'[a-z0-9-]+', g['actor'])
    signature = (tuple(g['headers']), tuple(s[0] for s in g['steps']))
    assert signature not in cases, f'Duplicate workflow: {slug}'
    cases.add(signature); slugs.add(slug); titles.add(g['title']); by_topic[g['topic']].append(g)

for g in GUIDES:
    slug = g['slug']
    path = 'guides/' + slug + '/'
    actor = ACTOR + g['actor']
    headings = ''.join(f'<th scope="col">{e(x)}</th>' for x in g['headers'])
    empty = '<span aria-label="값 없음">·</span>'
    rows = ''.join('<tr>' + ''.join(f'<td>{e(x) if x else empty}</td>' for x in row) + '</tr>' for row in g['rows'])
    steps = ''.join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in g['steps'])
    body = f'''<article class="guide"><p class="tag">{e(g['topic'])}</p><h1>{e(g['title'])}</h1><p class="lede">{e(g['summary'])}</p>
<section><h2>결과부터 보기</h2><p>아래는 실제 수집 결과가 아닌 가상 예시입니다. 로그인 없이 표와 CSV를 볼 수 있습니다.</p><div class="scroll" role="region" aria-label="가상 결과 표" tabindex="0"><table><thead><tr>{headings}</tr></thead><tbody>{rows}</tbody></table></div><p><a href="sample.csv" download>엑셀용 예시 CSV 받기</a></p></section>
<section><h2>따라 하기</h2><ol>{steps}</ol></section>
<aside><h2>해석할 때 주의할 점</h2><p>{e(g['caution'])}</p></aside>
<section><h2>내 데이터로 해보기</h2><p><a href="{e(g['source'],quote=True)}">자세한 예제·입력 안내</a> · <a href="{actor}">관련 Apify Actor와 가격 확인</a></p><p class="small">Apify에서 직접 실행할 때는 계정이 필요하고 사용 요금이 적용될 수 있습니다.</p></section>
<p><a href="{BASE}">← 전체 가이드</a></p></article>'''
    write(path + 'index.html', frame(g['title'], g['summary'], path, body))
    with (OUT / path / 'sample.csv').open('w', encoding='utf-8-sig', newline='') as f:
        cw = csv.writer(f, lineterminator=chr(10)); cw.writerow(g['headers']); cw.writerows(g['rows'])

sections = ''.join(f'<section class="group"><h2>{e(topic)}</h2><div class="cards">{ "".join(card(g) for g in items) }</div></section>' for topic,items in by_topic.items())
summary = '네이버 쇼핑 순위, 브랜드 언급, 올리브영 글로벌 리뷰, 매장 리뷰를 실제 업무에 쓰는 방법과 엑셀 예제.'
home = f'<div class="hero"><p class="tag">조사 · 모니터링 · 보고서</p><h1>한국 데이터를<br>업무에 쓰는 법</h1><p class="lede">{summary}</p><p>로그인 없이 가상 결과를 보고, 엑셀 예제를 받아 시작하세요.</p></div>{sections}'
write('index.html', frame('쇼핑·리뷰·브랜드 모니터링', summary, '', home))
paths = [''] + [f'guides/{g["slug"]}/' for g in GUIDES]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{BASE + p}</loc></url>' for p in paths) + '</urlset>\n')
write('.nojekyll', '')

# Keep one command for existing editorial batches and all locale routes.
if (ROOT / 'tools' / 'guide-catalogs').is_dir():
    from build_multilingual_guides import main as multilingual
    multilingual()
