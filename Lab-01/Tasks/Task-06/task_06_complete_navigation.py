"""Lab 01 - Exercise 6: Complete Navigation Test.

Source: SQE_Lab_01.pdf, page 7.
Status: Python solution added for the PDF's exercise instructions.

Task:
Launch and maximize Chrome; open two websites and print their titles and
URLs; go Back, Forward, and Refresh, printing the title each time; quit.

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
    run_name = "task_06_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report = {"task": 6, "status": "running", "steps": []}
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    def record(action):
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        step = {"action": action, "title": driver.title, "url": driver.current_url}
        report["steps"].append(step)
        print(action + ":", step["title"], "|", step["url"])
        return step

    try:
        driver.maximize_window()
        driver.get("https://example.com")
        first = record("First website")
        driver.get("https://www.python.org")
        second = record("Second website")
        driver.back()
        wait.until(lambda d: d.current_url == first["url"])
        record("Back")
        assert driver.current_url == first["url"], "Back returned to the wrong page"
        driver.forward()
        wait.until(lambda d: d.current_url == second["url"])
        record("Forward")
        assert driver.current_url == second["url"], "Forward returned to the wrong page"
        driver.refresh()
        refreshed = record("Refresh")
        assert refreshed["url"] == second["url"], "Refresh unexpectedly changed the URL"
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
