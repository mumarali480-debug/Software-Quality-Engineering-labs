"""Lab 05 - Task 1: Explicit waits for dynamic buttons.

Source: SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf, page 3.
Prompt: Navigate to demoqa.com/dynamic-properties and use explicit wait to
interact with each dynamically enabled button.

Implementation added for this package. The PDF provides the task prompt only.
Wait for enableAfter to become enabled and visibleAfter to become visible.
For colorChange, wait for DemoQA's changed-color CSS class before clicking.
No implicit wait is combined with the explicit waits.
"""

import json
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL = "https://demoqa.com/dynamic-properties"
LAB_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = LAB_DIR / "Output" / "results"


def main():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report = {"url": URL, "buttons": [], "status": "running"}
    driver = None
    try:
        driver = webdriver.Chrome()
        driver.set_window_size(1440, 1000)
        driver.set_page_load_timeout(45)
        driver.get(URL)
        wait = WebDriverWait(driver, 20)

        for button_id in ("enableAfter", "visibleAfter", "colorChange"):
            if button_id == "colorChange":
                # DemoQA adds text-danger after the delayed color change.
                # Waiting for the final state also works if it changed earlier.
                wait.until(
                    lambda browser: "text-danger" in (
                        browser.find_element(By.ID, button_id)
                        .get_attribute("class") or ""
                    ).split(),
                    message="The colorChange button did not reach its changed-color state.",
                )

            button = wait.until(EC.element_to_be_clickable((By.ID, button_id)))
            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", button
            )
            # Recheck after scrolling before performing the real WebDriver click.
            button = wait.until(EC.element_to_be_clickable((By.ID, button_id)))
            text = button.text
            color = button.value_of_css_property("color")
            button.click()
            report["buttons"].append(
                {"id": button_id, "text": text, "color": color, "clicked": True}
            )
            print(f"Clicked {button_id}: {text!r}; observed color: {color}")

        report["status"] = "passed"
    except WebDriverException as exc:
        report["status"] = "failed"
        report["error"] = f"{type(exc).__name__}: {exc}"
        print(report["error"])
    finally:
        if driver is not None:
            driver.quit()
        report_path = RESULTS_DIR / f"task_01_dynamic_buttons_{run_id}.json"
        report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"Results: {report_path}")

    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
