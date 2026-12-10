# Lab 05: Waiting Mechanisms (Basic)

Source: `SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf`.

## Completed tasks

The PDF lists these tasks on page 3 without solution code. Complete Python implementations have been added for this package, as requested. They are identified as added implementations in their module docstrings.

| Source task | Python file | Behavior |
| --- | --- | --- |
| 1: Explicit waits for each dynamically enabled button | [task_01.py](Tasks/Task-01/task_01.py) | Waits for and clicks `enableAfter`, `visibleAfter`, and `colorChange`; records observed button details. |
| 2: Time and compare implicit and explicit waits | [task_02.py](Tasks/Task-02/task_02.py) | Measures lookup of the same `visibleAfter` element in two separate Chrome sessions and saves the actual observations. |

From this `Lab-05` directory, after installing the project requirements:

```bash
python Tasks/Task-01/task_01.py
python Tasks/Task-02/task_02.py
```

Each task writes a timestamped JSON report in `Output/results/`, anchored to the lab folder regardless of the terminal's current working directory. Chrome is closed after use. The scripts need access to the DemoQA website.

### Understanding the wait comparison

Task 2 measures **DOM presence** in both trials. An implicit wait applies to element searches globally; the explicit wait targets a condition for one lookup. Both trials use a 15-second timeout and a fresh browser/page. `perf_counter()` measures only the lookup; Chrome startup, page navigation, reading the result, and cleanup are outside the timed section.

The observations are not a benchmark proving which strategy is faster. Navigation and network timing can mean the element is already present before timing begins. A small elapsed time is therefore a valid observation. DOM presence does not establish that the element is visible or clickable. Use the explicit clickability condition when a task requires interaction, as shown in Task 1. Implicit and explicit waits are not mixed in these implementations.

### Website assumptions

Task 1 checks the `text-danger` CSS class for DemoQA's changed-color button, then performs an ordinary WebDriver click. If DemoQA changes its IDs, CSS classes, or page behavior, the relevant constants/locators will need updating. A third-party overlay can also prevent a click; the script records the Selenium error instead of reporting an interaction that did not occur.

## Extracted Python examples

These separate files preserve the supplied examples from the **Lab Exercises** section. PDF indentation has been normalized; the example logic, selectors, URLs, and wait durations are preserved.

| Source exercise | Python file | Source pages |
| --- | --- | --- |
| 1: Implicit Wait | [exercise_01_implicit_wait.py](Exercises/Exercise-01/exercise_01_implicit_wait.py) | 2 |
| 2: Explicit Wait with Expected Conditions | [exercise_02_explicit_wait.py](Exercises/Exercise-02/exercise_02_explicit_wait.py) | 2-3 |

```bash
python Exercises/Exercise-01/exercise_01_implicit_wait.py
python Exercises/Exercise-02/exercise_02_explicit_wait.py
```

The first extracted example locates `enableAfter`. Locating it does not wait for clickability. The second explicitly waits for clickability and separately checks visibility of `colorChange`; that visibility check does not assert a color change. The original examples remain unchanged to distinguish extraction from the added task solutions.

## Outputs and validation

`Output/screenshots/` and `Output/results/` now contain actual browser captures, terminal logs, and JSON results from all four scripts. The scripts ran in headless Chrome against an unchanged downloaded DemoQA client-side source snapshot served locally. The execution harness recorded the original requested URL and the local executed URL. This verifies the observed local snapshot behavior; it is not live-site Selenium evidence.

All four scripts exited with code 0. The task comparing the same DOM-presence condition recorded **5.038068 seconds for the implicit lookup** and **5.142935 seconds for the explicit lookup**, using separate browser sessions. These values describe this local run only. Full original logs and execution metadata are beneath `Output/results/execution/`.

The source URLs in the scripts remain unchanged. Running these scripts normally still targets the original external website. No browser output or timing was fabricated.

## Implementation references

- [Selenium: Waiting Strategies](https://www.selenium.dev/documentation/webdriver/waits/)
- [Selenium: Expected Conditions](https://www.selenium.dev/documentation/webdriver/support_features/expected_conditions/)
- [Python: `time.perf_counter`](https://docs.python.org/3/library/time.html#time.perf_counter)
