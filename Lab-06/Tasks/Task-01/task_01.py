"""Lab 06 - Task 1: Screenshots of three websites.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, page 3.
Prompt: Write a script that navigates to 3 different websites and saves a
screenshot for each.

Implementation added for this package. The PDF provides the task prompt only.
Screenshots are saved beneath Lab-06/Output/screenshots independently of the
terminal working directory. A JSON run report is saved in Output/results.
These are browser viewport screenshots, not scrolling full-page captures.
"""

import json
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


LAB_DIR = Path(__file__).resolve().parents[2]
SCREENSHOT_DIR = LAB_DIR / "Output" / "screenshots"
RESULTS_DIR = LAB_DIR / "Output" / "results"
WEBSITES = (
    ("wikipedia", "https://www.wikipedia.org/"),
    ("python", "https://www.python.org/"),
    ("selenium", "https://www.selenium.dev/"),
)


def main():
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    observations = []
    driver = webdriver.Chrome()
    try:
        driver.set_window_size(1440, 1000)
        driver.set_page_load_timeout(45)
        wait = WebDriverWait(driver, 20)
        for number, (name, url) in enumerate(WEBSITES, 1):
            observation = {"url": url, "status": "failed"}
            try:
                driver.get(url)
                wait.until(EC.visibility_of_element_located((By.TAG_NAME, "body")))
                screenshot = SCREENSHOT_DIR / f"task_01_{number:02d}_{name}_{run_id}.png"
                if not driver.save_screenshot(str(screenshot)):
                    raise OSError(f"Selenium could not save {screenshot}")
                observation.update(
                    status="saved", title=driver.title, screenshot=str(screenshot)
                )
                print(f"Saved {name}: {screenshot}")
            except (WebDriverException, OSError) as exc:
                observation["error"] = f"{type(exc).__name__}: {exc}"
                print(f"Could not capture {url}: {observation['error']}")
            observations.append(observation)
    finally:
        driver.quit()
        report_path = RESULTS_DIR / f"task_01_website_screenshots_{run_id}.json"
        report_path.write_text(json.dumps(observations, indent=2), encoding="utf-8")
        print(f"Results: {report_path}")

    return 0 if all(item["status"] == "saved" for item in observations) else 1


if __name__ == "__main__":
    raise SystemExit(main())
