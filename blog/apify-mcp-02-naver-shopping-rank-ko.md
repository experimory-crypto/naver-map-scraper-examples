# 네이버 쇼핑 순위, 지난번보다 뭐가 바뀌었나? Apify MCP와 엑셀로 확인하기

‘선크림’ 검색에서 지난번 8위였던 상품이 이번에 5위라면, 두 번째 엑셀에서 이전 순위와 3계단 상승을 바로 확인할 수 있습니다. 같은 조건으로 끝까지 수집한 마지막 실행을 기준으로 비교합니다. 한쪽 수집이 중간에 끊겼다면, 목록에서 사라진 상품은 순위권 이탈로 표시하지 않습니다. Apify MCP로 실행 조건을 준비하고, 가상 결과를 살펴본 뒤, 엑셀에서 같은 상품을 비교하는 방법을 소개합니다.

대상은 [Naver Shopping Rank Tracker](https://apify.com/magenta_courser/naver-shopping-rank-tracker)입니다. 네이버 플러스스토어의 일반 상품 순위를 수집합니다. 네이버 통합검색에 보이는 상품·광고 순위와는 다른 표입니다.

## 1. Claude 또는 Codex에서 실행 전에 조건부터 확인하기

Apify MCP가 이미 연결돼 있다면 아래를 붙여넣으세요.

> Apify에서 `magenta_courser/naver-shopping-rank-tracker`의 현재 입력 형식과 요금을 찾아줘. 검색어 ‘선크림’, 네이버 기본 정렬, 상위 10개, 직전 결과 비교 켜기, 판매처·별점 통계·리뷰·Q&A 추가 수집 끄기로 입력 JSON을 만들어줘. **액터를 실행하거나 일정을 만들지 말고**, 확인한 출처와 입력값만 보여줘.

Codex용 Apify 플러그인은 공개 액터 검색과 상세 조회를 안내합니다. ChatGPT에서 커스텀 MCP를 쓰는 경우 Pro는 읽기·가져오기 권한으로 제한됩니다. 두 경우 모두 이번 단계의 목표는 실행이 아니라 설정 확인입니다.

공개 스키마를 기준으로 한 입력 예시입니다. 이 글의 MCP 프롬프트를 실제 Claude나 Codex에서 실행한 결과는 아닙니다.

```json
{
  "keywords": ["선크림"],
  "sorts": ["REL"],
  "maxRank": 10,
  "compareWithLastRun": true,
  "outputMode": "all",
  "historyStoreName": "mcp-demo-sunscreen-20261201-a",
  "includeSellerOffers": false,
  "includeReviewStats": false,
  "includeReviews": false,
  "includeQna": false
}
```

## 2. 로그인 없이 보는 가상 결과

두 번 모두 같은 검색어와 정렬로 상위 10위를 끝까지 읽었다고 가정했습니다. 아래는 직접 복사해 비교해볼 수 있는 **가상 데이터**입니다.

| 상품 | 이전 순위 | 현재 순위 | 어떻게 읽나 |
| --- | ---: | ---: | --- |
| 선크림 A | 8 | 5 | 3계단 상승 |
| 선크림 B | 4 | 4 | 변동 없음 |
| 선크림 C |  | 7 | 이번 상위 10위에 새로 진입. 신제품이라는 뜻은 아님 |
| 선크림 D | 9 |  | 이번 상위 10개에 없음. 단종이나 품절이라는 뜻은 아님 |

두 번째 엑셀에서 먼저 확인할 값은 A의 `rank=5`, `previousRank=8`, `rankChange=+3`입니다. D의 “없음”은 이 세 값으로 읽을 수 없습니다.

마지막 줄은 두 결과를 비교해 만든 표시입니다. 현재 결과 자체가 이탈한 상품의 빈 행을 내보낸다는 뜻이 아닙니다. 한쪽 수집이 끝나지 않았다면 이탈 판단을 보류하세요.

## 3. 실제 결과는 Apify 로그인 후 XLSX로 내보내기

1. [입력 예시를 먼저 읽고](https://apify.com/magenta_courser/naver-shopping-rank-tracker/examples/naver-shopping-rank-excel-two-runs-ko.md), 직접 실행할 때만 [Apify에서 예시 복사](https://console.apify.com/create-task-from-example/fSpwBaWd5S9HFstDb)를 누르세요. 로그인 후 복사한 태스크에서 아직 사용하지 않은 `historyStoreName`을 정합니다. 아래 두 실행에 이 이름을 그대로 쓰세요. 판매처·리뷰 통계·리뷰·Q&A 옵션이 모두 꺼져 있는지 확인하고, 실행 비용 한도를 검토한 뒤 **Start**를 누릅니다. 예시의 이력 이름을 이미 썼다면 다른 이름으로 바꿔 시작하세요.
2. 첫 실행이 요청한 범위까지 완료됐는지 확인하고 저장하세요. 다음번에도 **같은 계정·검색어·정렬·수집 범위·이력 저장소**로 실행합니다. 첫 실행에 이력이 없으면 이전 순위는 비어 있습니다. 중간에 실패하거나 비용 한도로 중단된 실행은 범위를 확인할 수 없습니다. `RUN_SUMMARY`에서 두 검색의 완료 여부와 실제 확인한 깊이를 보고, 둘 다 같은 조건으로 상위 10위까지 확인했고 필터 없이 전체 결과를 저장했을 때만 빠진 상품을 “이번 조회에서 상위 10위에 없음”이라고 표시하세요. 비교 기준은 달력상의 지난주가 아니라, 동일 조건의 마지막 완료 실행입니다.
3. 실행할 때마다 **Dataset → Export → XLSX**로 내려받고, 같은 실행의 **Storage → Key-value store**에서 `RUN_SUMMARY`도 함께 저장하세요. 다음 주에 다시 볼 예정이라면 바로 보관해 두세요. Apify의 [저장 기간](https://docs.apify.com/storage#data-retention)은 요금제와 저장소 설정에 따라 달라질 수 있습니다. 미리보기에 이전 순위 항목이 없으면 필드 선택에서 `type`, `keyword`, `sort`, `nvMid`, `name`, `rank`, `previousRank`, `rankChange`, `scrapedAt`, `previousScrapedAt`을 선택하고 미리보기를 확인하세요. [Apify 데이터셋 내보내기 안내](https://docs.apify.com/storage/dataset)
4. 두 표에 모두 있는 상품의 `nvMid`를 하나 골라, 두 번째 표의 `previousRank`가 첫 번째 표의 `rank`와 같은지 확인하세요. `previousScrapedAt`이 첫 번째 표의 `scrapedAt`과 같은 시각인지도 확인하면 엉뚱한 과거 실행과 비교하는 일을 피할 수 있습니다.

예를 들어 위 표의 ‘선크림 A’(가상 상품 ID `999000001`)가 12월 1일 14시(KST)에 8위, 12월 2일 14시에 5위라면, 두 번째 표의 `previousRank=8`, `rankChange=+3`이고 `previousScrapedAt`은 12월 1일의 수집 시각과 일치해야 합니다. 시각이 다르거나 같은 상품 행이 둘이면 이 두 표의 직접 비교로 표시하지 마세요.

MCP로 실행할 권한이 있는 경우에도 한 번만 시작하세요. 결과가 바로 없으면 같은 실행 ID로 상태를 확인한 뒤 그 실행의 데이터셋을 읽습니다. 기다리는 동안 새 실행을 시작할 필요는 없습니다. 호출의 비용 한도(`maxTotalChargeUsd`)와 액터가 읽을 순위 깊이(`maxRank`)는 다릅니다. 실행 권한이 없다면 이 단계는 Console에서 진행하세요.

기존 실행 결과를 XLSX로 내보내 `previousRank`, `previousScrapedAt`을 포함한 헤더 10개와 예시 2행을 확인했습니다. 실제 샘플 파일은 공개하지 않았고, 이번 글을 위해 새 실행을 시작하지 않았습니다.

[Apify Free 요금표](https://apify.com/magenta_courser/naver-shopping-rank-tracker/pricing)(11월 30일 확인) 기준으로 판매처·리뷰 통계·리뷰·Q&A를 끄고 상품 10개씩 두 번 받으면, 예상 액터 요금은 **$0.02010**입니다(상품 20행 × $0.001 + 실행 시작 2회 × $0.00005). 표에는 실행 중 플랫폼 사용료가 포함으로 표시됩니다. [실행이 끝난 뒤의 데이터셋 작업](https://docs.apify.com/actors/running/actors-in-store)에는 별도 플랫폼 요금이 적용될 수 있습니다. 로그인 없이 보는 가상 예시는 실행이 필요 없으며, 위 금액은 실제 청구액이 아닙니다.

순위가 바뀌었으면 먼저 가격과 배송 조건이 같이 바뀌었는지 보세요. 이 표만으로 할인 때문에 순위가 올랐다거나 매출이 늘었다고 결론 내리지는 않습니다.
