"""Lab-03 - Exercise 6: Dropdown Selection.

Source prompt: SQE_Lab_03_Interacting_with_Form_Elements.pdf, page 4.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
Locate a standard HTML select dropdown. Select options by visible text,
index, and value, and print the selected option after each action.
The option text and value must exist in the current dropdown HTML. Custom
dropdown widgets may require a different interaction method.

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
from selenium.webdriver.support.ui import Select

TASK_ID = "task_06"
URL = "https://demoqa.com/select-menu"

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

        select_element = wait.until(EC.element_to_be_clickable((By.ID, "oldSelectMenu")))
        assert select_element.tag_name.lower() == "select", "Select requires a standard HTML select element."
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_element)
        dropdown = Select(select_element)

        # Read real current option text/value/index rather than guessing their values.
        choices = [
            {"index": index, "text": option.text, "value": option.get_attribute("value")}
            for index, option in enumerate(dropdown.options)
            if option.is_enabled()
        ]
        assert len(choices) >= 3, "The exercise needs at least three enabled dropdown options."
        report["observations"]["available_options"] = choices
        report["observations"]["selections"] = []

        for method, target in [
            ("visible text", choices[1]),
            ("index", choices[2]),
            ("value", choices[0]),
        ]:
            if method == "visible text":
                dropdown.select_by_visible_text(target["text"])
            elif method == "index":
                dropdown.select_by_index(target["index"])
            else:
                dropdown.select_by_value(target["value"])
            selected = dropdown.first_selected_option
            actual = {
                "index": int(selected.get_property("index")),
                "text": selected.text,
                "value": selected.get_attribute("value"),
            }
            assert actual == target, f"Selection by {method} failed: expected {target}, got {actual}."
            assert len(dropdown.all_selected_options) == 1, "This dropdown should have exactly one selection."
            report["observations"]["selections"].append({"method": method, "selected": actual})
            print(f"Selected by {method}: {actual['text']} (value={actual['value']}, index={actual['index']})")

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
