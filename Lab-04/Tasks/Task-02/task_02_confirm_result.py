"""Lab-04 - Lab Task 2: Capture and Print the Confirm Result.

Source prompt: SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf, page 3.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
2. After dismissing a confirm dialog, capture and print the result text
shown on the page.

Run with Python normally (without -O, so assertions are enabled). A visible
Chrome browser opens. Actual results and a screenshot are saved in this
lab's Output folders, then the browser closes. Live-site locators may change.
"""

from datetime import datetime, timezone
import json
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

TASK_ID = "task_02"
URL = "https://demoqa.com/alerts"

def save_output(driver, report):
    """Save actual results and a screenshot from this run beside the lab."""
    output = Path(__file__).resolve().parents[2] / "Output"
    screenshots = output / "screenshots"
    results = output / "results"
    screenshots.mkdir(parents=True, exist_ok=True)
    results.mkdir(parents=True, exist_ok=True)
    filename = f"{TASK_ID}_{report['run_id']}"
    if driver is not None:
        screenshot = screenshots / f"{filename}.png"
        try:
            if driver.save_screenshot(str(screenshot)):
                report["screenshot"] = str(screenshot)
            else:
                report["screenshot_warning"] = "WebDriver did not save a screenshot."
        except WebDriverException as error:
            # An open dialog or a closed browser can prevent a screenshot.
            report["screenshot_warning"] = f"{type(error).__name__}: {error}"
    report["finished_at_utc"] = datetime.now(timezone.utc).isoformat()
    result_file = results / f"{filename}.json"
    result_file.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"Result file: {result_file}")

def main():
    driver = None
    now = datetime.now(timezone.utc)
    report = {
        "lab": "Lab-04",
        "task": TASK_ID,
        "status": "FAILED",
        "url": URL,
        "started_at_utc": now.isoformat(),
        "run_id": now.strftime("%Y%m%dT%H%M%S_%fZ"),
        "observations": {},
    }
    try:
        options = webdriver.ChromeOptions()
        options.page_load_strategy = "eager"
        driver = webdriver.Chrome(options=options)
        driver.set_window_size(1366, 900)
        driver.set_page_load_timeout(60)
        wait = WebDriverWait(driver, 20)
        driver.get(URL)

        button = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()
        confirm = wait.until(EC.alert_is_present())
        message = confirm.text
        assert message.strip(), "The confirm dialog should contain a message."
        print("Confirm text:", message)
        confirm.dismiss()  # Choose Cancel.

        expected = "You selected Cancel"
        wait.until(EC.text_to_be_present_in_element((By.ID, "confirmResult"), expected))
        response = driver.find_element(By.ID, "confirmResult").text.strip()
        assert response == expected, f"Expected {expected!r}, got {response!r}."
        print("Page result:", response)
        report["observations"] = {"confirm_text": message, "action": "dismissed", "page_result": response}

        report["status"] = "PASSED"
    except Exception as error:
        report["error"] = f"{type(error).__name__}: {error}"
        raise
    finally:
        try:
            save_output(driver, report)
        finally:
            if driver is not None:
                driver.quit()


if __name__ == "__main__":
    main()
