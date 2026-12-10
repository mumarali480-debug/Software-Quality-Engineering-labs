"""Lab 05 - Task 2: Compare implicit and explicit waits.

Source: SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf, page 3.
Prompt: Compare the behavior of implicit wait vs explicit wait by timing how
long each takes to locate an element.

Implementation added for this package. The PDF provides the task prompt only.
Both trials locate the SAME visibleAfter element and test DOM presence on a
fresh page in an independent Chrome session. Only lookup time is measured;
browser startup, navigation, reading text, and cleanup are excluded.
These are two observations, not a statistically controlled speed benchmark.
"""

import json
from datetime import datetime
from pathlib import Path
from time import perf_counter

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


URL = "https://demoqa.com/dynamic-properties"
LOCATOR = (By.ID, "visibleAfter")
TIMEOUT = 15
LAB_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = LAB_DIR / "Output" / "results"


def measure_lookup(strategy):
    """Return one presence-lookup measurement using a fresh Chrome session."""
    options = webdriver.ChromeOptions()
    # Both trials use the same loading policy. Dynamic content may still follow.
    options.page_load_strategy = "eager"
    driver = None
    result = {"strategy": strategy, "status": "failed", "lookup_seconds": None}
    try:
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(45)
        if strategy == "implicit":
            driver.implicitly_wait(TIMEOUT)
        else:
            # A fresh driver defaults to zero; make the separation explicit.
            driver.implicitly_wait(0)

        driver.get(URL)
        started = perf_counter()
        try:
            if strategy == "implicit":
                element = driver.find_element(*LOCATOR)
            else:
                element = WebDriverWait(driver, TIMEOUT).until(
                    EC.presence_of_element_located(LOCATOR)
                )
        finally:
            result["lookup_seconds"] = round(perf_counter() - started, 6)

        result["element_id"] = element.get_attribute("id")
        result["text"] = element.text
        result["status"] = "located"
    except WebDriverException as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        if driver is not None:
            driver.quit()
    return result


def main():
    observations = [measure_lookup("implicit"), measure_lookup("explicit")]
    for observation in observations:
        seconds = observation["lookup_seconds"]
        timing = "lookup not reached" if seconds is None else f"{seconds:.6f} seconds"
        print(f"{observation['strategy']:8}: {observation['status']} ({timing})")
        if "error" in observation:
            print(observation["error"])

    explanation = (
        "Both trials wait for DOM presence of visibleAfter. An implicit wait applies "
        "to element searches globally; the explicit wait applies to this condition. "
        "Presence does not establish visibility or clickability. A short lookup can "
        "mean the element appeared before navigation returned. Page load timing, "
        "network variation, and polling affect the observations. Do not infer that "
        "one strategy is universally faster from these two readings."
    )
    print(explanation)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    report_path = RESULTS_DIR / f"task_02_wait_comparison_{run_id}.json"
    report = {
        "url": URL,
        "condition": "DOM presence",
        "element_id": LOCATOR[1],
        "timeout_seconds": TIMEOUT,
        "observations": observations,
        "interpretation": explanation,
    }
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Results: {report_path}")
    return 0 if all(item["status"] == "located" for item in observations) else 1


if __name__ == "__main__":
    raise SystemExit(main())
