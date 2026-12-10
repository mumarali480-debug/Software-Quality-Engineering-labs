"""Lab-03 - Exercise 5: Radio Button Selection.

Source prompt: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 4.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
Locate the available gender radio options. Select one option, verify its
selected state where possible, then select another option and observe
that only one option in the same group remains selected.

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

TASK_ID = "task_05"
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

        wait.until(EC.presence_of_all_elements_located((By.NAME, "gender")))
        radios = driver.find_elements(By.CSS_SELECTOR, "input[type='radio'][name='gender']")
        available_ids = [radio.get_attribute("id") for radio in radios if radio.is_enabled()]
        assert len(available_ids) >= 2, "The exercise needs at least two enabled gender radio options."
        report["observations"]["available_radio_ids"] = available_ids
        report["observations"]["selections"] = []

        for target_id in available_ids[:2]:
            label = wait.until(EC.element_to_be_clickable((
                By.CSS_SELECTOR, f"label[for='{target_id}']"
            )))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
            label.click()
            wait.until(EC.element_located_selection_state_to_be((By.ID, target_id), True))
            states = {
                radio.get_attribute("id"): radio.is_selected()
                for radio in driver.find_elements(By.CSS_SELECTOR, "input[type='radio'][name='gender']")
            }
            assert states[target_id], f"Radio option {target_id} should be selected."
            assert sum(states.values()) == 1, f"Expected exactly one selected radio option; got {states}."
            report["observations"]["selections"].append({"chosen_id": target_id, "group_states": states})
            print("Radio group state:", states)

        assert not driver.find_element(By.ID, available_ids[0]).is_selected(), (
            "Selecting the second option should deselect the first option."
        )
        print("Selecting a new radio option deselects the previous option: verified.")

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
