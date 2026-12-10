# Lab 06: Taking Screenshots

Source: `SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf`.

## Completed tasks

The PDF lists these tasks on page 3 without solution code. Complete Python implementations have been added for this package, as requested. Their docstrings identify them as added implementations.

| Source task | Python file | Behavior |
| --- | --- | --- |
| 1: Save screenshots of three websites | [task_01.py](Tasks/Task-01/task_01.py) | Visits Wikipedia, Python.org, and Selenium; captures a timestamped viewport screenshot for each and saves a JSON report. |
| 2: Capture only a website header | [task_02.py](Tasks/Task-02/task_02.py) | Captures Python.org's `header.main-header` element and saves a JSON report. |
| 3: Save a timestamped screenshot on every test failure | [task_03.py](Tasks/Task-03/task_03.py) | Uses a custom unittest result to capture assertion failures, unexpected errors, and failed subtests while the browser is still open. |

From this `Lab-06` directory, after installing the project requirements:

```bash
python Tasks/Task-01/task_01.py
python Tasks/Task-02/task_02.py
python Tasks/Task-03/task_03.py
```

The task solutions save images in `Output/screenshots/` and reports in `Output/results/`. Paths are anchored to the lab directory, so these files go to the same place even when a script is launched from a different working directory. Screenshot filenames include timestamps with microseconds. Task 1 and Task 2 require access to the named websites; website HTML changes may require updating their locators. The browser screenshot task captures the current viewport rather than stitching a full scrolling page.

### Task 3 intentionally demonstrates failure

The default suite contains **one passing test, one deliberate assertion failure, and one deliberate unexpected error**. A nonzero exit code and a `FAILED` unittest summary are expected. These deliberate outcomes exercise both screenshot callbacks; they are not a claim that the demonstration passed.

With Chrome working, the two deliberate unsuccessful tests each save an image before browser cleanup. The suite also saves its real terminal transcript and a JSON summary. It loads a small local page through a `data:` URL, so the demonstration does not depend on the availability or title of an external site.

To run only the passing test:

```bash
python Tasks/Task-03/task_03.py --pass-only
```

A passing run normally creates no failure screenshots. To adapt this pattern to your own tests, keep the custom `ScreenshotResult`, make the WebDriver available as `self.driver`, and register browser cleanup through `self.addCleanup(self.driver.quit)` immediately after creating it. The result callbacks run while the browser is available. A screenshot cannot be captured if Chrome never starts or the browser session has already become unusable; the JSON report records that evidence as unavailable without replacing the original test failure.

## Extracted Python examples

These files preserve the supplied examples from the **Lab Exercises** section. PDF indentation has been normalized; code behavior, URLs, selectors, and screenshot filenames are preserved.

| Source exercise | Python file | Source pages |
| --- | --- | --- |
| 1: Browser Screenshot | [exercise_01_browser_screenshot.py](Exercises/Exercise-01/exercise_01_browser_screenshot.py) | 2 |
| 2: Element Screenshot | [exercise_02_element_screenshot.py](Exercises/Exercise-02/exercise_02_element_screenshot.py) | 2-3 |
| 3: Screenshot on Test Failure | [exercise_03_screenshot_on_failure.py](Exercises/Exercise-03/exercise_03_screenshot_on_failure.py) | 3 |

### Running the original examples

The extracted examples retain the source's relative screenshot filenames. Run them from `Output/screenshots` so their images land in the requested folder. Starting in the `Lab-06` directory:

```bash
cd Output/screenshots
python ../../Exercises/Exercise-01/exercise_01_browser_screenshot.py
python ../../Exercises/Exercise-02/exercise_02_element_screenshot.py
python ../../Exercises/Exercise-03/exercise_03_screenshot_on_failure.py
```

These commands also work with forward slashes in Windows PowerShell. The extracted examples do not use Pillow.

| Extracted example | Original filename | Condition |
| --- | --- | --- |
| Browser screenshot | `wikipedia_screenshot.png` | Screenshot succeeds |
| Element screenshot | `google_logo.png` | The original logo locator matches and screenshot succeeds |
| Assertion failure | `failure_screenshot.png` | The title assertion fails |

The extracted failure example does not deliberately fail, add a timestamp, or capture every kind of test error. The completed Task 3 implements the broader requested behavior separately. The original `By.ID, "hplogo"` locator in Exercise 2 is retained; as the manual notes, Google's markup can change and this locator may need updating.

## Outputs and validation

`Output/screenshots/` and `Output/results/` now contain actual browser captures, terminal logs, and JSON results from all six scripts. The native Task 3 data-page demonstration ran without URL substitution. For the other five scripts, the execution harness mapped external URLs to clearly labeled, generated local HTML pages because the preparation environment could not run those remote targets directly. Requested and executed URLs are recorded in each execution JSON.

Exercises 1 and 2 and Tasks 1 and 2 exited with code 0 on these local targets. Exercise 3 exited with code 1 because its unchanged assertion requires `Google` in the title, whereas the executed local page was titled `Lab Practice - Search`; it saved its actual failure screenshot. This is a local-target title mismatch, not evidence of a live Google failure.

Task 3's actual result was one passing test, one intentional assertion failure, and one intentional unexpected error. Its expected exit code was 1, and both timestamped evidence images were saved before browser cleanup. Full terminal logs and execution metadata are beneath `Output/results/execution/`.

Screenshot filenames inherited from the source examples, such as `wikipedia_screenshot.png` and `google_logo.png`, have been preserved. Their included images visibly show local demonstration content: the Home practice page and the LOCAL DEMO mark, respectively. The task screenshots similarly show the labeled local practice pages and header, rather than live external websites. The source scripts still contain their original URLs for normal use. No screenshot or terminal output was fabricated.

## Implementation references

- [Selenium: Working with windows and screenshots](https://www.selenium.dev/documentation/webdriver/interactions/windows/)
- [Selenium Python: WebElement screenshot API](https://www.selenium.dev/selenium/docs/api/py/selenium_webdriver_remote/selenium.webdriver.remote.webelement.html)
- [Python: unittest result callbacks and cleanup](https://docs.python.org/3/library/unittest.html)
