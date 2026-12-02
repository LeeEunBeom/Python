import csv
import re
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://wise.com/gb/currency-converter/usd-to-krw-rate/history"
OUTPUT_CSV = Path("usd_krw_rates.csv")
ALERT_LOG = Path("rate_alerts.log")

# 목표 환율 기준 (원하는 값으로 수정해서 테스트해 보세요)
TARGET_HIGH = 1350.0  # 이 값 이상이면 상한 도달 알림
TARGET_LOW = 1330.0   # 이 값 이하면 하한 도달 알림


def crawl_exchange_rates(url: str) -> list[list[str]]:
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 15)
    collected_rows = []
    crawled_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        driver.get(url)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        # 0) 현재 환율 ("1 USD = ... KRW") 추출
        body_text = driver.find_element(By.TAG_NAME, "body").text
        rate_match = re.search(
            r"1\s*USD\s*=\s*[\d,.]+\s*KRW", body_text, flags=re.IGNORECASE
        )
        if rate_match:
            current_rate = " ".join(rate_match.group(0).split())
            collected_rows.append([crawled_at, "current_rate", current_rate])
        else:
            for line in body_text.splitlines():
                clean = " ".join(line.split())
                if "1 USD" in clean and "KRW" in clean and len(clean) < 80:
                    collected_rows.append([crawled_at, "current_rate", clean])
                    break

        # 1) HTML <table> 행/열 추출
        tables = driver.find_elements(By.TAG_NAME, "table")
        for t_idx, table in enumerate(tables, start=1):
            trs = table.find_elements(By.TAG_NAME, "tr")
            for tr in trs:
                cells = [
                    c.text.strip()
                    for c in tr.find_elements(By.CSS_SELECTOR, "th, td")
                    if c.text.strip()
                ]
                if cells:
                    collected_rows.append(
                        [crawled_at, f"table_{t_idx}", " | ".join(cells)]
                    )

        return collected_rows
    finally:
        driver.quit()


def parse_current_rate(rows: list[list[str]]) -> float | None:
    """수집된 행 중 current_rate 문자열에서 환율 숫자(float)를 추출합니다."""
    for _, category, content in rows:
        if category == "current_rate":
            # 예: "1 USD = 1,328 KRW" -> "=" 뒤의 숫자 추출
            match = re.search(r"=\s*([\d,]+(?:\.\d+)?)", content)
            if match:
                return float(match.group(1).replace(",", ""))
    return None


def check_rate_alert(
    rate: float | None,
    high: float,
    low: float,
    log_path: Path,
) -> None:
    """목표 환율(상한/하한) 도달 여부를 검사하고 콘솔과 로그 파일에 남깁니다."""
    if rate is None:
        print("[알림 확인 불가] 현재 환율 숫자를 파싱하지 못했습니다.")
        return

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    messages = []

    if rate >= high:
        messages.append(
            f"[{now_str}] [상한 도달] 현재 USD/KRW 환율 {rate:,.2f}원이 목표 상한({high:,.2f}원) 이상입니다."
        )
    if rate <= low:
        messages.append(
            f"[{now_str}] [하한 도달] 현재 USD/KRW 환율 {rate:,.2f}원이 목표 하한({low:,.2f}원) 이하입니다."
        )

    if messages:
        with log_path.open("a", encoding="utf-8") as f:
            for msg in messages:
                print(msg)
                f.write(msg + "\n")
        print(f"알림 로그 저장 완료: {log_path.resolve()}")
    else:
        print(
            f"[정상 범위] 현재 환율 {rate:,.2f}원 (알림 기준: {low:,.2f}원 ~ {high:,.2f}원)"
        )


def save_rates_csv(rows: list[list[str]], path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["조회시각", "구분", "내용"])
        writer.writerows(rows)


if __name__ == "__main__":
    data = crawl_exchange_rates(URL)
    print(f"수집된 항목 수: {len(data)}")
    for row in data:
        print(row)

    if data:
        save_rates_csv(data, OUTPUT_CSV)
        print(f"CSV 저장 완료: {OUTPUT_CSV.resolve()}")

        current_val = parse_current_rate(data)
        check_rate_alert(current_val, TARGET_HIGH, TARGET_LOW, ALERT_LOG)
    else:
        print("추출된 데이터가 없습니다.")