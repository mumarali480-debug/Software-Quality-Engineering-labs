"""Lab-03 - Exercise 4: Checkbox State Verification.

Source prompt: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 4.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
Locate a checkbox and record its initial state with is_selected(). Click
it, verify the new state, click it again, and verify that it returns to its
original state. Do not assume its initial state.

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

TASK_ID = "task_04"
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

        checkbox_id = "hobbies-checkbox-1"
        locator = (By.ID, checkbox_id)
        checkbox = wait.until(EC.presence_of_element_located(locator))
        initial_state = checkbox.is_selected()
        states = [{"step": "initial", "selected": initial_state}]
        report["observations"]["checkbox_id"] = checkbox_id
        report["observations"]["states"] = states
        print("Initial checkbox state:", initial_state)

        for step, expected in [("first click", not initial_state), ("second click", initial_state)]:
            label = wait.until(EC.element_to_be_clickable((
                By.CSS_SELECTOR, f"label[for='{checkbox_id}']"
            )))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
            label.click()
            wait.until(EC.element_located_selection_state_to_be(locator, expected))
            actual = driver.find_element(*locator).is_selected()
            assert actual == expected, f"After {step}: expected {expected}, got {actual}."
            states.append({"step": step, "selected": actual})
            print(f"After {step}: {actual}")

        assert states[-1]["selected"] == initial_state, "The original checkbox state was not restored."
        print("Both transitions and restoration of the original state verified.")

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
