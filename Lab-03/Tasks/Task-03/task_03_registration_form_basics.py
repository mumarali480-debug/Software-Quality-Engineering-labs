"""Lab-03 - Exercise 3: Registration Form Basics.

Source prompt: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 4.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
Open the DemoQA practice form. Fill first name, last name, and email using
suitable locators. Select a gender option and enter a mobile number. Verify
the entered values before closing the browser.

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

TASK_ID = "task_03"
URL = "https://demoqa.com/automation-practice-form"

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
        "lab": "Lab-03",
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

        # Replace these demonstration values with your own test data if desired.
        expected_values = {
            "firstName": "Sample",
            "lastName": "Student",
            "userEmail": "sample.student@example.com",
            "userNumber": "0123456789",  # DemoQA expects 10 digits.
        }
        for element_id, value in expected_values.items():
            field = wait.until(EC.element_to_be_clickable((By.ID, element_id)))
            field.clear()
            field.send_keys(value)

        radio_id = "gender-radio-1"
        label = wait.until(EC.element_to_be_clickable((
            By.CSS_SELECTOR, f"label[for='{radio_id}']"
        )))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
        label.click()
        wait.until(EC.element_located_selection_state_to_be((By.ID, radio_id), True))

        actual_values = {}
        for element_id, expected in expected_values.items():
            actual = driver.find_element(By.ID, element_id).get_property("value")
            assert actual == expected, f"{element_id}: expected {expected!r}, got {actual!r}."
            actual_values[element_id] = actual
        assert driver.find_element(By.ID, radio_id).is_selected(), "The selected gender was not retained."
        report["observations"]["verified_fields"] = actual_values
        report["observations"]["selected_gender_id"] = radio_id
        print("First name, last name, email, mobile number, and gender verified.")
        # This exercise asks to verify entered values; submitting the form is not required.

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
