"""Lab 01 - Exercise 4: Browser History.

Source: SQE_Lab_01.pdf, page 6.
Status: Python solution added for the PDF's exercise instructions.

Task:
Launch Chrome; open three pages in sequence; go back twice and print the
current title; go forward once and print the title; close the browser.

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
    run_name = "task_04_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report = {"task": 4, "status": "running", "steps": []}
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 20)

    def record(action):
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        step = {"action": action, "title": driver.title, "url": driver.current_url}
        report["steps"].append(step)
        print(action + ":", step["title"], "|", step["url"])
        return step

    try:
        websites = ["https://example.com", "https://www.python.org", "https://www.selenium.dev"]
        visited = []
        for url in websites:
            driver.get(url)
            visited.append(record("Open " + url))
        driver.back()
        wait.until(lambda d: d.current_url == visited[1]["url"])
        driver.back()
        wait.until(lambda d: d.current_url == visited[0]["url"])
        after_back = record("Title after two Back operations")
        assert after_back["url"] == visited[0]["url"], "Unexpected history destination"
        driver.forward()
        wait.until(lambda d: d.current_url == visited[1]["url"])
        after_forward = record("Title after Forward")
        assert after_forward["url"] == visited[1]["url"], "Unexpected forward destination"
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
