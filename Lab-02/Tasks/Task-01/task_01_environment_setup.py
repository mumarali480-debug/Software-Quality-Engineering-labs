"""Lab 02 - Task 1: Environment & Bug-Hunting Setup.

Source: STQA_Lab_Manual_02.pdf, page 6.
Python support added for a manual task; the PDF contains no Python code.

Log in to SauceDemo as problem_user, confirm Products, create the lab work
folder, and capture actual browser evidence. Inspect the image issue yourself;
the screenshot is evidence of the current page, not an automatic defect verdict.
"""

import argparse
import json
import platform
import re
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--roll-number", default="YourRollNumber",
                        help="Label for LAB02_<roll number>; replace the default before submission")
    args = parser.parse_args()
    roll = re.sub(r"[^A-Za-z0-9_-]", "_", args.roll_number)
    lab = Path(__file__).resolve().parents[2]
    screenshots = lab / "Output" / "screenshots"
    results = lab / "Output" / "results" / ("LAB02_" + roll)
    screenshots.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    driver = webdriver.Chrome()
    report = {"account": "problem_user", "roll_number": args.roll_number,
              "recorded_at": datetime.now().astimezone().isoformat()}
    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com/")
        wait = WebDriverWait(driver, 30)
        wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("problem_user")
        driver.find_element(By.CSS_SELECTOR, '[data-test="password"]').send_keys("secret_sauce")
        driver.find_element(By.CSS_SELECTOR, '[data-test="login-button"]').click()
        wait.until(EC.url_contains("inventory.html"))
        title = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "title")))
        assert title.text == "Products", "The Products heading was not displayed"
        # Wait for the visible inventory images to finish loading before capture.
        wait.until(lambda d: d.execute_script(
            "return [...document.querySelectorAll('.inventory_item img')].length > 0 && "
            "[...document.querySelectorAll('.inventory_item img')].every(i => i.complete)"
        ))
        screenshot = screenshots / ("task_01_products_" + stamp + ".png")
        if not driver.save_screenshot(str(screenshot)):
            raise RuntimeError("Chrome did not save the screenshot")
        report.update(status="products_page_loaded", url=driver.current_url,
                      title=driver.title, screenshot=str(screenshot),
                      operating_system=platform.platform(),
                      browser_version=driver.capabilities.get("browserVersion"),
                      image_issue="Inspect the screenshot; no defect verdict was invented.")
        print("Products page loaded. Screenshot:", screenshot)
        print("Work folder:", results)
        print("Compare each product name with its displayed image.")
    except Exception as exc:
        report.update(status="failed", error=type(exc).__name__ + ": " + str(exc))
        raise
    finally:
        try:
            (results / ("task_01_environment_" + stamp + ".json")).write_text(
                json.dumps(report, indent=2), encoding="utf-8")
        finally:
            driver.quit()


if __name__ == "__main__":
    main()
