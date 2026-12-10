"""Lab 07 - Task 03 (source Lab Task 21): Password confirmation.

Source: SQE_Lab_07_Form_Validation_Hassan_Raza.pdf, page 2.
Instruction: Enter mismatched passwords and verify the error.

Added implementation: the PDF contains no solution or suitable page for this
task. DemoQA's student form has no password-confirmation field. This solution
tests Resources/password_confirmation_form.html, a supplied LOCAL practice
form. It does not claim to test password confirmation on DemoQA.

Run normally to see Chrome, or add --headless. Genuine screenshots and a JSON
report are written to this lab's Output folders when the script runs.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


LAB_DIR = Path(__file__).resolve().parents[2]
FIXTURE = LAB_DIR / "Resources" / "password_confirmation_form.html"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--headless", action="store_true", help="Run without a Chrome window")
    args = parser.parse_args()

    screenshot_dir = LAB_DIR / "Output" / "screenshots"
    result_dir = LAB_DIR / "Output" / "results"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    result_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    report_path = result_dir / f"task_03_password_confirmation_{stamp}.json"
    report = {
        "lab": 7,
        "task": 3,
        "source_task": 21,
        "target": str(FIXTURE),
        "target_type": "local practice fixture, not DemoQA",
        "status": "ERROR",
        "screenshots": [],
        "started_utc": datetime.now(timezone.utc).isoformat(),
    }

    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    if args.headless:
        options.add_argument("--headless=new")
    driver = None

    def screenshot(label):
        path = screenshot_dir / f"task_03_{label}_{stamp}.png"
        if not driver.save_screenshot(str(path)):
            raise OSError(f"Could not save screenshot: {path}")
        report["screenshots"].append(str(path.relative_to(LAB_DIR)))

    try:
        if not FIXTURE.is_file():
            raise FileNotFoundError(f"Keep the supplied Resources folder beside Tasks: {FIXTURE}")
        driver = webdriver.Chrome(options=options)
        wait = WebDriverWait(driver, 15)
        driver.get(FIXTURE.as_uri())
        password = wait.until(EC.visibility_of_element_located((By.ID, "password")))
        confirmation = driver.find_element(By.ID, "confirm-password")
        submit = driver.find_element(By.ID, "submit")
        form = driver.find_element(By.ID, "password-form")
        error = driver.find_element(By.ID, "confirmation-error")
        status = driver.find_element(By.ID, "status")

        # Negative case: both entries meet the length rule but do not match.
        password.send_keys("PracticePass123!")
        confirmation.send_keys("DifferentPass456!")
        submit.click()
        wait.until(lambda _: error.is_displayed() and bool(error.text.strip()))
        mismatch = {
            "visible_error": error.text,
            "validation_message": confirmation.get_property("validationMessage"),
            "custom_error": driver.execute_script("return arguments[0].validity.customError", confirmation),
            "submitted": form.get_attribute("data-submitted"),
        }
        report["mismatch_case"] = mismatch
        assert mismatch["visible_error"] == "Passwords do not match.", mismatch
        assert mismatch["validation_message"] == "Passwords do not match.", mismatch
        assert mismatch["custom_error"] is True, mismatch
        assert mismatch["submitted"] == "false", "Mismatched passwords were accepted"
        assert status.get_attribute("data-state") == "error", "Expected a rejected local submission"
        screenshot("mismatch")

        # Positive control: correcting the confirmation must remove the error.
        confirmation.clear()
        confirmation.send_keys("PracticePass123!")
        wait.until(lambda _: not error.is_displayed())
        assert confirmation.get_property("validationMessage") == "", "Mismatch error did not clear"
        assert driver.execute_script("return arguments[0].validity.valid", confirmation), "Confirmation is still invalid"
        submit.click()
        wait.until(lambda _: form.get_attribute("data-submitted") == "true")
        assert status.get_attribute("data-state") == "success", "Matching values were not accepted"
        report["matching_case"] = {
            "visible_error": error.text,
            "validation_message": confirmation.get_property("validationMessage"),
            "submitted": form.get_attribute("data-submitted"),
            "status_text": status.text,
        }
        screenshot("matching")
        report["status"] = "PASS"
        print("PASS: the local form rejected mismatched passwords and accepted matching values.")
    except AssertionError as exc:
        report.update(status="FAIL", error=str(exc))
        raise
    except Exception as exc:
        report.update(status="ERROR", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        if driver is not None:
            if report["status"] != "PASS":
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
