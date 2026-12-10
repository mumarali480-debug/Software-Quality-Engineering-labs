"""Lab 06 - Task 3: Timestamped screenshots on test failure.

Source: SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf, page 3.
Prompt: Create a test that automatically saves a timestamped screenshot on
every test failure.

Implementation added for this package. The PDF provides the task prompt only.
A custom unittest result captures assertion failures AND unexpected errors
while the browser is still open. Subtest failures are supported as well.
Browser cleanup is registered using addCleanup, after result callbacks run.

The default demonstration intentionally has one passing test, one assertion
failure, and one unexpected error. A nonzero exit code is therefore expected.
Use --pass-only to run only the passing demonstration. A tiny local data page
makes the screenshot demonstration independent of an external website.
"""

import argparse
import io
import json
import re
import unittest
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

from selenium import webdriver


LAB_DIR = Path(__file__).resolve().parents[2]
SCREENSHOT_DIR = LAB_DIR / "Output" / "screenshots"
RESULTS_DIR = LAB_DIR / "Output" / "results"
DEMO_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Screenshot Demo</title>
<style>body {font: 22px sans-serif; margin: 70px; color: #17324d;}
section {border: 2px solid #26778b; padding: 28px; max-width: 850px;}</style>
</head><body><section><h1>Lab 06: Screenshot evidence</h1>
<p>This page is loaded locally for a controlled Selenium demonstration.</p>
<p>The suite intentionally includes a failed assertion and an unexpected error.
Their screenshots should be captured before Chrome closes.</p>
</section></body></html>"""


class ScreenshotResult(unittest.TextTestResult):
    """Attach screenshot evidence without replacing the original test failure."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.screenshot_evidence = []

    def capture_evidence(self, test, event, label=None):
        test_id = label or test.id()
        record = {"test": test_id, "event": event, "status": "unavailable"}
        driver = getattr(test, "driver", None)
        if driver is None:
            record["reason"] = "No browser was created; a screenshot is unavailable."
        else:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            safe_id = re.sub(r"[^A-Za-z0-9_.-]+", "_", test_id)[-100:]
            path = SCREENSHOT_DIR / f"task_03_{safe_id}_{event}_{timestamp}.png"
            try:
                SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
                if not driver.save_screenshot(str(path)):
                    raise OSError("WebDriver reported that the screenshot was not saved.")
                record.update(status="saved", screenshot=str(path))
                self.stream.writeln(f"\nScreenshot: {path}")
            except Exception as exc:
                # Evidence failure must not hide the assertion/error being reported.
                record["reason"] = f"{type(exc).__name__}: {exc}"
                self.stream.writeln(f"\nScreenshot unavailable: {record['reason']}")
        self.screenshot_evidence.append(record)

    def addFailure(self, test, err):
        self.capture_evidence(test, "failure")
        super().addFailure(test, err)

    def addError(self, test, err):
        self.capture_evidence(test, "error")
        super().addError(test, err)

    def addSubTest(self, test, subtest, err):
        if err is not None:
            event = "subtest_failure" if issubclass(err[0], test.failureException) else "subtest_error"
            self.capture_evidence(test, event, label=subtest.id())
        super().addSubTest(test, subtest, err)


class ScreenshotDemo(unittest.TestCase):
    def setUp(self):
        self.driver = None
        self.driver = webdriver.Chrome()
        # Registered immediately: even a later setUp error will close this browser.
        # unittest reports failures/errors before executing registered cleanups.
        self.addCleanup(self.driver.quit)
        self.driver.set_window_size(1440, 900)
        self.driver.set_page_load_timeout(30)
        self.driver.get("data:text/html;charset=utf-8," + quote(DEMO_HTML))

    def test_01_correct_title(self):
        self.assertEqual(self.driver.title, "Screenshot Demo")

    def test_02_intentional_failure(self):
        self.assertEqual(
            self.driver.title,
            "Intentionally incorrect expected title",
            "Deliberate assertion failure to demonstrate screenshot capture.",
        )

    def test_03_intentional_error(self):
        raise RuntimeError("Deliberate unexpected error to demonstrate addError capture.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pass-only", action="store_true", help="Run only the passing demonstration test."
    )
    args = parser.parse_args()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    run_id = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    if args.pass_only:
        suite = unittest.TestSuite([ScreenshotDemo("test_01_correct_title")])
    else:
        print("Demonstration: one assertion failure and one error are intentional.")
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(ScreenshotDemo)

    log = io.StringIO()
    result = unittest.TextTestRunner(
        stream=log, verbosity=2, resultclass=ScreenshotResult
    ).run(suite)
    transcript = log.getvalue()
    print(transcript, end="")
    log_path = RESULTS_DIR / f"task_03_test_run_{run_id}.txt"
    log_path.write_text(transcript, encoding="utf-8")
    summary = {
        "mode": "pass-only" if args.pass_only else "intentional-failure-and-error-demo",
        "tests_run": result.testsRun,
        "successful": result.wasSuccessful(),
        "failures": [test.id() for test, _ in result.failures],
        "errors": [test.id() for test, _ in result.errors],
        "screenshots": result.screenshot_evidence,
    }
    summary_path = RESULTS_DIR / f"task_03_test_run_{run_id}.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Test output: {log_path}")
    print(f"Results: {summary_path}")
    if not args.pass_only:
        print("A nonzero exit code is expected for this intentional failure demonstration.")
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
