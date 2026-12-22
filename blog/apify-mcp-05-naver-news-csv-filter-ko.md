# Apify MCP: 네이버 뉴스 CSV가 0건이면, 다시 돌리기 전에 이 열부터 확인하세요

같은 CSV에서 뉴스가 0건으로도, 2건으로도 보일 수 있습니다. [네이버 블로그·카페·뉴스 Actor 문서](https://apify.com/magenta_courser/naver-blog-cafe-search-scraper)의 뉴스 예시에서 `source`는 플랫폼인 `naver`, `type`은 글의 종류인 `news`입니다. 뉴스만 보려면 `source`가 아니라 `type`을 거릅니다.

## 가상 CSV · 실제 실행 결과가 아닙니다

```csv
source,type,keyword,id,url
naver,blog,DEMO-A,blog:demo-01,https://example.com/blog/01
naver,news,DEMO-A,news:demo-01,https://example.com/news/01
naver,news,DEMO-A,news:demo-02,https://example.com/news/02
```

- `source=news`로 고르면 **0행**입니다. 잘못된 열을 걸렀기 때문입니다.
- `type=news`이고 `keyword=DEMO-A`인 행을 고르면 **2행**입니다. 이 파일에 저장된 행 수이지, 웹 전체 기사 수가 아닙니다.

## 다시 실행하기 전에 같은 Dataset 확인하기

1. CSV에 `type`이나 `keyword` 열이 없다면, 이 파일만으론 뉴스 건수를 **확인할 수 없습니다**.
2. 원본에 접근할 수 있다면 [Apify Dataset 내보내기 안내](https://docs.apify.com/storage/dataset)에 따라 같은 Dataset에서 **Export → CSV → Select fields**로 `type`, `keyword`, `id`, `url`을 고릅니다. **Omit fields**에 해당 열이 없는지 확인하고 **Preview**에서 헤더를 확인합니다. 원본에도 열이 없으면 0건으로 기록하지 않습니다.
3. 수집 완료 여부가 필요하면 같은 실행·키워드·기간의 `RUN_SUMMARY`에서 `source=news`인 요약의 `status`, `stopReason`, `returnedCount`를 함께 확인합니다. CSV 행의 `source=naver`와는 다른 기록입니다. 요약이 없거나 다른 실행·키워드의 것이면 저장된 2행은 그대로지만 수집 완료는 미확인입니다. 일치하는 요약이 부분 수집을 나타내면 보고의 전체 건수는 비워 둡니다.

## MCP가 연결된 채팅에서도, 파일만 읽으라고 요청하기

> 첨부한 CSV만 읽어줘. 새 검색, MCP 도구 호출, Actor 실행은 하지 마. `type`이나 `keyword` 열이 없으면 ‘이 파일로는 미확인’으로 표시해. 둘 다 있으면 `type=news`이고 `keyword=DEMO-A`인 저장 행만 세고, `id` 열이 있을 때만 해당 ID를 보여줘. 웹 전체 기사 수나 수집 완료 여부는 추정하지 마.

예시는 로그인 없이 볼 수 있으며 Actor 실행이 필요 없습니다. 실제 Dataset을 다시 내보내려면 해당 Dataset에 접근할 권한이 필요합니다. 새 실행은 별개이며 요금이 적용될 수 있습니다.
