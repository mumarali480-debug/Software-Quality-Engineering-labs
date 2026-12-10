"""Lab 07 - Task 01 (source Lab Task 19): Empty required fields.

Source: SQE_Lab_07_Form_Validation_Hassan_Raza.pdf, page 2.
Instruction: Test the registration form with required values empty and verify
validation feedback. Added implementation; the PDF supplies only this prompt.

The test checks actual validity states and native validationMessage properties,
records computed CSS colors, and confirms no success modal appears. DemoQA uses
novalidate with custom styling, so a native validationMessage can exist without
a visible browser bubble or inline error text. No localized message is assumed.

Run normally to see Chrome, or add --headless. Outputs are anchored to Lab-07.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


LAB_DIR = Path(__file__).resolve().parents[2]
URL = "https://demoqa.com/automation-practice-form"


def field_state(driver, element):
    """Read native state and computed styling without changing validation rules."""
    return driver.execute_script("""
        const e = arguments[0];
        return {
            id: e.id, name: e.name, type: e.type, value: e.value,
            required: e.required, checked: e.checked,
            valid: e.validity.valid, value_missing: e.validity.valueMissing,
            validation_message: e.validationMessage,
            css_invalid: e.matches(':invalid'),
            border_color: getComputedStyle(e).borderColor,
            class_name: e.className,
            labels: Array.from(e.labels || []).map(label => ({
                text: label.textContent.trim(), color: getComputedStyle(label).color
            }))
        };
    """, element)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Run without a Chrome window")
    args = parser.parse_args()
    screenshot_dir = LAB_DIR / "Output" / "screenshots"
    result_dir = LAB_DIR / "Output" / "results"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    result_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    screenshot_path = screenshot_dir / f"task_01_empty_required_{stamp}.png"
    report_path = result_dir / f"task_01_empty_required_{stamp}.json"
    report = {
        "lab": 7, "task": 1, "source_task": 19, "target": URL,
        "status": "ERROR", "started_utc": datetime.now(timezone.utc).isoformat(),
    }
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "eager"
    options.add_argument("--window-size=1365,1100")
    if args.headless:
        options.add_argument("--headless=new")
    driver = None
    try:
        driver = webdriver.Chrome(options=options)
        wait = WebDriverWait(driver, 20)
        driver.get(URL)
        wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        form = driver.find_element(By.ID, "userForm")
        required = form.find_elements(By.CSS_SELECTOR, "input[required], select[required], textarea[required]")
        assert required, "No required controls found; inspect whether the site has changed"
        before = [field_state(driver, element) for element in required]
        report["required_before_submit"] = before
        for state in before:
            empty = not state["checked"] if state["type"] in ("radio", "checkbox") else state["value"] == ""
            assert empty, f"Required field is not empty on this fresh form: {state['id']}"

        submit = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit)
        try:
            submit.click()
            report["submit_method"] = "WebDriver click"
        except ElementClickInterceptedException:
            # Keyboard activation still runs the form's normal submit handler.
            submit.send_keys(Keys.ENTER)
            report["submit_method"] = "Enter key after an intercepted click"
        wait.until(lambda _: "was-validated" in (form.get_attribute("class") or ""))

        after = [field_state(driver, element) for element in required]
        report["required_after_submit"] = after
        report["form_class_after_submit"] = form.get_attribute("class")
        report["native_popup_disabled_by_form"] = form.get_property("noValidate")
        report["visible_inline_errors"] = [
            element.text for element in form.find_elements(By.CSS_SELECTOR, ".invalid-feedback, [role='alert']")
            if element.is_displayed() and element.text.strip()
        ]
        report["success_modal_visible"] = any(
            element.is_displayed()
            for element in driver.find_elements(By.ID, "example-modal-sizes-title-lg")
        )
        for state in after:
            assert state["valid"] is False, f"Required field unexpectedly valid: {state}"
            assert state["value_missing"] is True, f"Expected missing-value error: {state}"
            assert state["css_invalid"] is True, f"Expected :invalid state: {state}"
            assert state["validation_message"].strip(), f"Expected native validation message: {state}"
            print(f"{state['id']}: {state['validation_message']} | border={state['border_color']}")
        assert not report["success_modal_visible"], "Empty required values were accepted"
        assert not driver.execute_script("return arguments[0].checkValidity();", form), "Empty form is valid"
        report["status"] = "PASS"
        print("PASS: empty required values are invalid and the success modal did not appear.")
        print("The report distinguishes native validation properties from visible inline text.")
    except AssertionError as exc:
        report.update(status="FAIL", error=str(exc))
        raise
    except Exception as exc:
        report.update(status="ERROR", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        if driver is not None:
            try:
                driver.execute_script("window.scrollTo(0, 0);")
                if driver.save_screenshot(str(screenshot_path)):
                    report["screenshot"] = str(screenshot_path.relative_to(LAB_DIR))
                else:
                    report["screenshot_error"] = "WebDriver returned False when saving screenshot"
            except Exception as exc:
                report["screenshot_error"] = str(exc)
            try:
                driver.quit()
            except Exception as exc:
                report["cleanup_error"] = str(exc)
        report["finished_utc"] = datetime.now(timezone.utc).isoformat()
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Result report: {report_path}")


if __name__ == "__main__":
    main()
