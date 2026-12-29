# Korean local & e-commerce data for developers and AI agents

Examples for getting live data from **Naver Map, Kakao Map, Naver Shopping and Olive Young** through [Apify](https://apify.com) Actors. No Naver or Kakao login or API key is needed, only an Apify API token.

| Data | Actor | Input → Output |
|---|---|---|
| Naver Map places | [naver-place-search-scraper](https://apify.com/magenta_courser/naver-place-search-scraper) | Keyword → businesses with address, phone, coordinates, rating, review counts |
| Naver Map reviews | [naver-place-reviews-scraper](https://apify.com/magenta_courser/naver-place-reviews-scraper) | Place ID or URL → visitor reviews with rating, text, date, keywords, owner reply |
| Naver Blog, Cafe & News mentions | [naver-blog-cafe-search-scraper](https://apify.com/magenta_courser/naver-blog-cafe-search-scraper) | Keyword → titles, dates, source and original links |
| Kakao Map places | [kakaomap-place-search-scraper](https://apify.com/magenta_courser/kakaomap-place-search-scraper) | Keyword → businesses, same field names as the Naver Actor |
| Naver Shopping ranks | [naver-shopping-rank-tracker](https://apify.com/magenta_courser/naver-shopping-rank-tracker) | Keyword → ranked products with price, store, reviews |
| Olive Young best sellers | [oliveyoung-ranking-scraper](https://apify.com/magenta_courser/oliveyoung-ranking-scraper) | Market and category → Top 100 ranking with price and rank change |
| Olive Young Global Mall low-star reviews | [oliveyoung-reviews-scraper](https://apify.com/magenta_courser/oliveyoung-reviews-scraper) · [Try the 1–2-star example](https://apify.com/magenta_courser/oliveyoung-reviews-scraper/examples/find-1-2-star-olive-young-global-reviews) | One Global Mall product ID → up to 30 matching reviews from the past two weeks, in their original language |
| Daiso Korea best sellers | [daiso-ranking-scraper](https://apify.com/magenta_courser/daiso-ranking-scraper) | Category → ranked products with price |
| MCP server, local data | [korea-local-data-mcp](https://apify.com/magenta_courser/korea-local-data-mcp) | Naver Map and Kakao Map tools for Claude and other MCP clients |
| MCP server, commerce | [korea-commerce-mcp](https://apify.com/magenta_courser/korea-commerce-mcp) | Naver Shopping, Daiso, Olive Young and Ohouse tools |

## Olive Young Global: preview low-rating review fields

These two rows are fictional examples, not customer reviews or real product IDs. No account is needed to read this preview.

| Requested product | Reviewed item | Option | Rating |
| --- | --- | --- | --- |
| DEMO-BUNDLE | DEMO-BUNDLE | Bundle | 1/5 |
| DEMO-BUNDLE | DEMO-SINGLE | Single item | 2/5 |

[Open the runnable Apify example](https://apify.com/magenta_courser/oliveyoung-reviews-scraper/examples/find-1-2-star-olive-young-global-reviews) (Apify sign-in required to run). If you have a question about the output, [open a GitHub issue](https://github.com/experimory-crypto/naver-map-scraper-examples/issues) titled `Olive Young example: [question]` (GitHub sign-in required). Mention only the field you need, such as option, rating, or collection status. Please don't post account or order details or original review text.

## Quick start (curl)

One HTTP call runs an Actor and returns the results as JSON:

```bash
curl -X POST "https://api.apify.com/v2/acts/magenta_courser~naver-place-search-scraper/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["성수 카페"], "maxPlacesPerQuery": 20}'
```

`성수 카페` means "Seongsu cafes". Korean keywords that combine an area and a category work best.

## Examples

[한국어 실무 가이드와 엑셀 예제](https://experimory-crypto.github.io/naver-map-scraper-examples/) · Practical guides for Korean commerce and review workflows.

- [python/places_and_reviews.py](python/places_and_reviews.py) — search places, then fetch reviews of the top results
- [node/places-and-reviews.mjs](node/places-and-reviews.mjs) — the same flow in Node.js
- [claude/README.md](claude/README.md) — use the data from Claude through MCP
- [Claude + Apify MCP: 네이버 블로그·카페 브랜드 언급 표 만들기](blog/apify-mcp-01-naver-brand-monitor-ko.md) (한국어) · 공개된 예시 두 줄로 결과부터 확인. 읽는 데 Apify 계정은 필요 없고, 내 키워드로 수집할 때만 연결이 필요합니다.
- [Apify MCP + 엑셀: 네이버 쇼핑 순위 두 번 비교하기](blog/apify-mcp-02-naver-shopping-rank-ko.md) (한국어) · 로그인 없이 가상 결과로 이전 순위와 변동을 확인합니다. 내 검색어로 실행할 때만 Apify 계정이 필요합니다.
- [Apify MCP: 올리브영 글로벌 리뷰에서 본품과 세트 나누기](blog/apify-mcp-03-olive-young-global-reviews-ko.md) (한국어) · 로그인 없이 가상 리뷰 10행으로 집계에 넣을 3건을 골라봅니다.
- [Apify MCP: 오늘의집 가구 쿠폰 확정 전에 경쟁 상품 한 개 고르기](blog/apify-mcp-04-ohouse-furniture-coupon-ko.md) (한국어) · 가상 상위 20개 목록을 이틀 비교해 조건이 같은 상품을 고릅니다.
- [Apify MCP: 네이버 뉴스 CSV가 0건이면 확인할 열](blog/apify-mcp-05-naver-news-csv-filter-ko.md) (한국어) · 가상 CSV로 잘못된 필터와 수집 미확인을 구분합니다.
- [Apify MCP: 게시물 댓글 변화의 비교 기간 확인하기](blog/apify-mcp-06-naver-post-reaction-baseline-ko.md) (한국어) · 가상 기록으로 이틀 변화와 일간 변화, 미확인을 분리합니다.
- [chatgpt/README.md](chatgpt/README.md) — build a custom GPT with these Actors as actions
- [blog/how-to-get-naver-map-data.md](blog/how-to-get-naver-map-data.md) — why Naver Map, and a step-by-step walkthrough

## Why not Google Maps?

Google Maps has limited coverage in South Korea. People there use Naver Map and Kakao Map to find, rate and review businesses, so listings, ratings and reviews are far more complete on those two services.

## Notes

- The Actors read publicly visible data only and do not log in. Reviewer names and profiles are not collected.
- Korean listings and Korean-store reviews are in Korean. Olive Young Global Mall reviews retain the original language; this example does not cover Olive Young US or Sephora.
- You pay Apify per result; see each Actor's page for the current price.
