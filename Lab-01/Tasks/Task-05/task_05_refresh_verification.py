"""Lab 01 - Exercise 5: Refresh Verification.

Source: SQE_Lab_01.pdf, page 6.
Status: Python solution added for the PDF's exercise instructions.

Task:
Open a website; store its title before and after refresh; compare the
two titles and print whether they remained the same; close the browser.

Output: timestamped JSON and PNG in this lab's Output folders.
"""

import json
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


def main():
    lab_dir = Path(__file__).resolve().parents[2]
    results_dir = lab_dir / "Output" / "results"
    screenshots_dir = lab_dir / "Output" / "screenshots"
    results_dir.mkdir(parents=True, exist_ok=True)
    screenshots_dir.mkdir(parents=True, exist_ok=True)
    run_name = "task_05_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report = {"task": 5, "status": "running", "steps": []}
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    def record(action):
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        step = {"action": action, "title": driver.title, "url": driver.current_url}
        report["steps"].append(step)
        print(action + ":", step["title"], "|", step["url"])
        return step

    try:
        driver.get("https://example.com")
        before = record("Before refresh")
        driver.refresh()
        after = record("After refresh")
        report["title_unchanged"] = before["title"] == after["title"]
        print("Title remained the same:", report["title_unchanged"])
        assert report["title_unchanged"], "The page title changed after refresh"
        report["status"] = "passed"
    except Exception as exc:
        report["status"] = "failed"
        report["error"] = type(exc).__name__ + ": " + str(exc)
        raise
    finally:
        try:
            screenshot = screenshots_dir / (run_name + ".png")
            if driver.save_screenshot(str(screenshot)):
                report["screenshot"] = str(screenshot)
        except Exception as exc:
            report["screenshot_error"] = str(exc)
        try:
            result_file = results_dir / (run_name + ".json")
            result_file.write_text(json.dumps(report, indent=2), encoding="utf-8")
            print("Results:", result_file)
        finally:
            driver.quit()


if __name__ == "__main__":
    main()
