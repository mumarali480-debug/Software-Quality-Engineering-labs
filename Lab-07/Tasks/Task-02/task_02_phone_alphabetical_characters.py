"""Lab 07 - Task 02 (source Lab Task 20): Alphabetical phone input.

Source: SQE_Lab_07_Form_Validation_Hassan_Raza.pdf, page 2.
Instruction: Validate that the phone number field does not accept alphabetical
characters. Added implementation; the PDF supplies only this prompt.

This test distinguishes preventing letter entry from rejecting an invalid form.
It strictly asserts that the input retains no letters. If letters are retained
but submission is rejected, the report records both facts and the strict input
requirement FAILS. That outcome describes the website, not a missing solution.
The served DemoQA source inspected during preparation uses a text input with a
numeric pattern, so rejection at submission rather than entry is expected.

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


def phone_state(driver, element):
    return driver.execute_script("""
        const e = arguments[0];
        return {
            value: e.value, type: e.type, pattern: e.pattern,
            minlength: e.minLength, maxlength: e.maxLength,
            valid: e.validity.valid, value_missing: e.validity.valueMissing,
            pattern_mismatch: e.validity.patternMismatch,
            validation_message: e.validationMessage,
            border_color: getComputedStyle(e).borderColor
        };
    """, element)


def activate(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
        return "WebDriver click"
    except ElementClickInterceptedException:
        element.send_keys(Keys.ENTER)
        return "Enter key after an intercepted click"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Run without a Chrome window")
    args = parser.parse_args()
    screenshot_dir = LAB_DIR / "Output" / "screenshots"
    result_dir = LAB_DIR / "Output" / "results"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    result_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    report_path = result_dir / f"task_02_phone_validation_{stamp}.json"
    report = {
        "lab": 7, "task": 2, "source_task": 20, "target": URL,
        "status": "ERROR", "screenshots": [],
        "strict_requirement": "The phone input retains no alphabetical characters",
        "started_utc": datetime.now(timezone.utc).isoformat(),
    }
    options = webdriver.ChromeOptions()
    options.page_load_strategy = "eager"
    options.add_argument("--window-size=1365,1100")
    if args.headless:
        options.add_argument("--headless=new")
    driver = None

    def screenshot(label):
        path = screenshot_dir / f"task_02_{label}_{stamp}.png"
        if not driver.save_screenshot(str(path)):
            raise OSError(f"Could not save screenshot: {path}")
        report["screenshots"].append(str(path.relative_to(LAB_DIR)))

    try:
        driver = webdriver.Chrome(options=options)
        wait = WebDriverWait(driver, 20)
        driver.get(URL)
        wait.until(EC.visibility_of_element_located((By.ID, "firstName"))).send_keys("Lab")
        driver.find_element(By.ID, "lastName").send_keys("Student")
        # Fill the other required fields so they cannot cause a false rejection.
        gender_label = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-1']")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", gender_label)
        gender_label.click()
        assert driver.find_element(By.ID, "gender-radio-1").is_selected(), "Gender selection failed"
        form = driver.find_element(By.ID, "userForm")
        phone = driver.find_element(By.ID, "userNumber")
        phone.clear()
        typed_letters = "abcdefghij"  # Exactly 10 letters: length alone cannot explain rejection.
        phone.send_keys(typed_letters)
        report["typed_letters"] = typed_letters
        report["state_before_submit"] = phone_state(driver, phone)
        report["input_filtering_passed"] = not any(char.isalpha() for char in phone.get_property("value"))
        report["submit_method"] = activate(driver, wait.until(EC.element_to_be_clickable((By.ID, "submit"))))
        wait.until(lambda _: "was-validated" in (form.get_attribute("class") or ""))

        invalid = phone_state(driver, phone)
        report["state_after_submit"] = invalid
        report["other_invalid_required_fields"] = driver.execute_script("""
            return Array.from(arguments[0].querySelectorAll('[required]'))
                .filter(e => e.id !== 'userNumber' && !e.validity.valid)
                .map(e => e.id || e.name);
        """, form)
        report["success_modal_visible"] = any(
            element.is_displayed()
            for element in driver.find_elements(By.ID, "example-modal-sizes-title-lg")
        )
        report["submission_rejection_passed"] = (
            invalid["valid"] is False
            and bool(invalid["validation_message"].strip())
            and not report["success_modal_visible"]
            and not report["other_invalid_required_fields"]
        )
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", phone)
        screenshot("alphabetical_input")
        print(f"Typed letters: {typed_letters!r}; retained value: {invalid['value']!r}")
        print(f"Input filtering passed: {report['input_filtering_passed']}")
        print(f"Invalid submission rejected: {report['submission_rejection_passed']}")
        print(f"Actual validation message: {invalid['validation_message']}")
        assert not report["other_invalid_required_fields"], "Other empty fields would confound the phone test"
        assert report["submission_rejection_passed"], "Phone input was not rejected with validation feedback"

        # Positive control: prove that the field is usable for ten numeric digits.
        phone.clear()
        phone.send_keys("0300123456")
        numeric = phone_state(driver, phone)
        report["numeric_positive_control"] = numeric
        assert numeric["value"] == "0300123456", "The numeric control was not retained"
        assert numeric["valid"] is True, "A 10-digit numeric phone value was rejected"
        assert driver.execute_script("return arguments[0].checkValidity();", form), "Numeric control did not make the form valid"
        screenshot("numeric_control")

        assert report["input_filtering_passed"], (
            "The input retained alphabetical characters. Submission validation rejected them, "
            "but the task's strict requirement to prevent letter entry failed. See both observations in the report."
        )
        report["status"] = "PASS"
        print("PASS: letters were not retained, invalid submission was rejected, and numeric input is valid.")
    except AssertionError as exc:
        report.update(status="FAIL", error=str(exc))
        raise
    except Exception as exc:
        report.update(status="ERROR", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        if driver is not None:
            if not report["screenshots"]:
                try:
                    screenshot("failure")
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
