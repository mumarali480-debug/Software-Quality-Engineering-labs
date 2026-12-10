"""Lab 06 - Task 2: Screenshot only of a website header.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, page 3.
Prompt: Capture a screenshot only of the header section of any website.

Implementation added for this package. The PDF provides the task prompt only.
This example captures Python.org's semantic header element. The URL and CSS
selector are constants so they can be adjusted if the website markup changes.
Output paths are anchored to Lab-06 rather than the terminal working directory.
"""

import json
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL = "https://www.python.org/"
HEADER_SELECTOR = "header.main-header"
LAB_DIR = Path(__file__).resolve().parents[2]
SCREENSHOT_DIR = LAB_DIR / "Output" / "screenshots"
RESULTS_DIR = LAB_DIR / "Output" / "results"


def main():
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    screenshot = SCREENSHOT_DIR / f"task_02_python_header_{run_id}.png"
    report = {"url": URL, "selector": HEADER_SELECTOR, "status": "failed"}
    driver = None
    try:
        driver = webdriver.Chrome()
        driver.set_window_size(1440, 1000)
        driver.set_page_load_timeout(45)
        driver.get(URL)
        header = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, HEADER_SELECTOR))
        )
        # Element.screenshot captures the element, not the entire browser window.
        if not header.screenshot(str(screenshot)):
            raise OSError(f"Selenium could not save {screenshot}")
        report.update(status="saved", screenshot=str(screenshot), element_size=header.size)
        print(f"Header screenshot saved: {screenshot}")
    except (WebDriverException, OSError) as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
        print(report["error"])
    finally:
        if driver is not None:
            driver.quit()
        report_path = RESULTS_DIR / f"task_02_header_screenshot_{run_id}.json"
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Results: {report_path}")
    return 0 if report["status"] == "saved" else 1


if __name__ == "__main__":
    raise SystemExit(main())
