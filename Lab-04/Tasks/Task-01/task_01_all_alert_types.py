"""Lab-04 - Lab Task 1: Handle All Three Alert Types.

Source prompt: SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf, page 3.
Implementation added for this package; this solution is not printed in the PDF.

Original instructions:
1. Visit demoqa.com/alerts and handle all three alert types: simple alert,
confirm, and prompt.

Run with Python normally (without -O, so assertions are enabled). A visible
Chrome browser opens. Actual results and a screenshot are saved in this
lab's Output folders, then the browser closes. Live-site locators may change.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

TASK_ID = "task_01"
URL = "https://demoqa.com/alerts"

def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", default="Student Name", help="Your name for the prompt dialog")
    args = parser.parse_args()
    if not args.name.strip():
        parser.error("--name must contain a non-empty name")
    args.name = args.name.strip()
    return args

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
    args = parse_args()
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

        # 1. Simple alert: read and accept.
        button = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()
        alert = wait.until(EC.alert_is_present())
        simple_text = alert.text
        assert simple_text.strip(), "The simple alert should contain a message."
        print("Simple alert:", simple_text)
        alert.accept()
        wait.until_not(EC.alert_is_present())
        report["observations"]["simple_alert"] = {"text": simple_text, "action": "accepted"}

        # 2. Confirm dialog: demonstrate both OK and Cancel and verify page results.
        report["observations"]["confirm_dialogs"] = []
        for action, expected in [("accept", "You selected Ok"), ("dismiss", "You selected Cancel")]:
            button = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
            button.click()
            confirm = wait.until(EC.alert_is_present())
            message = confirm.text
            assert message.strip(), "The confirm dialog should contain a message."
            if action == "accept":
                confirm.accept()
            else:
                confirm.dismiss()
            wait.until(EC.text_to_be_present_in_element((By.ID, "confirmResult"), expected))
            response = driver.find_element(By.ID, "confirmResult").text.strip()
            assert response == expected, f"Unexpected confirm response: {response!r}."
            report["observations"]["confirm_dialogs"].append({
                "text": message, "action": action, "response": response
            })
            print(f"Confirm ({action}): {message} -> {response}")

        # 3. Prompt dialog: enter your name and verify the exact page response.
        button = wait.until(EC.element_to_be_clickable((By.ID, "promtButton")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        button.click()
        prompt = wait.until(EC.alert_is_present())
        prompt_message = prompt.text
        assert prompt_message.strip(), "The prompt dialog should contain a message."
        prompt.send_keys(args.name)
        prompt.accept()
        expected = f"You entered {args.name}"
        wait.until(EC.text_to_be_present_in_element((By.ID, "promptResult"), expected))
        response = driver.find_element(By.ID, "promptResult").text.strip()
        assert response == expected, f"The prompt response should contain the entered name: {response!r}."
        report["observations"]["prompt_dialog"] = {
            "text": prompt_message, "entered_name": args.name, "response": response
        }
        print("Prompt:", prompt_message, "->", response)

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
