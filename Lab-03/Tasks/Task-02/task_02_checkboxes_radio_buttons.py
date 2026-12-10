"""Lab-03 - Example 2: Checkboxes and Radio Buttons.

Source prompt: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 3.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
Locate a checkbox by ID and a radio option by its label. Check the checkbox
state before clicking, then verify its state after the action.
If a direct click is intercepted because the input is visually hidden, its
associated label may be clickable. Confirm the resulting state with
is_selected().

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

        # DemoQA hides the input controls visually; click their associated labels.
        checkbox_id = "hobbies-checkbox-1"
        checkbox = wait.until(EC.presence_of_element_located((By.ID, checkbox_id)))
        initial_state = checkbox.is_selected()
        if not initial_state:
            label = wait.until(EC.element_to_be_clickable((
                By.CSS_SELECTOR, f"label[for='{checkbox_id}']"
            )))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
            label.click()
        wait.until(EC.element_located_selection_state_to_be((By.ID, checkbox_id), True))
        assert checkbox.is_selected(), "The Sports checkbox should be selected."
        report["observations"]["checkbox"] = {
            "id": checkbox_id,
            "initially_selected": initial_state,
            "selected_after_action": checkbox.is_selected(),
        }

        radio_label = wait.until(EC.element_to_be_clickable((
            By.CSS_SELECTOR, "label[for='gender-radio-1']"
        )))
        radio_id = radio_label.get_attribute("for")
        radio = driver.find_element(By.ID, radio_id)
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", radio_label)
        radio_label.click()
        wait.until(EC.element_located_selection_state_to_be((By.ID, radio_id), True))
        assert radio.is_selected(), "The radio option associated with the label should be selected."
        selected = [item.get_attribute("id") for item in driver.find_elements(By.NAME, "gender")
                    if item.is_selected()]
        assert selected == [radio_id], f"Expected only {radio_id} selected; got {selected}."
        report["observations"]["radio"] = {"selected_id": radio_id, "selected_group_members": selected}
        print("Checkbox and radio selection verified.")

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
