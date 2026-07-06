import csv
import json
from pathlib import Path


CSV_PATH = Path("quotes.csv")
HTML_PATH = Path("quotes.html")
DATA_PATH = Path("quotes_data.js")


def load_quotes():
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def build_html(rows):
    total_count = len(rows)
    author_count = len({row["저자"] for row in rows})

    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>명언 모음</title>
  <link rel="stylesheet" href="quotes.css">
</head>
<body>
  <header>
    <div class="wrap">
      <div class="page-title">
        <div>
          <h1>명언 모음</h1>
          <p>quotes.toscrape.com 사이트를 크롤링해서 만든 명언 사이트입니다.</p>
        </div>
      </div>
      <section class="stats" aria-label="요약 정보">
        <div class="stat">
          <strong>{total_count}</strong>
          <span>명언 수</span>
        </div>
        <div class="stat">
          <strong>{author_count}</strong>
          <span>저자 수</span>
        </div>
      </section>
    </div>
  </header>

  <main class="wrap">
    <section class="toolbar" aria-label="표 도구">
      <input id="searchInput" class="search" type="search" placeholder="검색어를 입력하세요.">
    </section>

    <section class="table-shell">
      <div class="table-scroll">
        <table>
          <thead>
            <tr>
              <th><button type="button" data-key="명언">명언</button></th>
              <th><button type="button" data-key="저자">저자</button></th>
              <th><button type="button" data-key="생년월일">생년월일</button></th>
              <th><button type="button" data-key="출생지">출생지</button></th>
              <th><button type="button" data-key="태그">태그</button></th>
            </tr>
          </thead>
          <tbody id="quoteBody"></tbody>
        </table>
        <div id="emptyState" class="empty" hidden>검색 결과가 없습니다.</div>
      </div>
    </section>
  </main>

  <script src="quotes_data.js"></script>
  <script src="quotes.js"></script>
</body>
</html>
"""


def build_data_js(rows):
    rows_json = json.dumps(rows, ensure_ascii=False, indent=2)
    return f"window.QUOTES_DATA = {rows_json};\n"


def main():
    rows = load_quotes()
    HTML_PATH.write_text(build_html(rows), encoding="utf-8")
    DATA_PATH.write_text(build_data_js(rows), encoding="utf-8")
    print(f"Created {HTML_PATH} and {DATA_PATH} from {CSV_PATH} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
