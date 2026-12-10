# Lab 04 - Handling Alerts and Pop-ups

Source: `SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf` (3 pages).
The source has two separately numbered series: three supplied **Lab
Exercises**, followed by three **Lab Tasks**. Both are preserved. Complete
solutions were added for the final tasks at your request; the supplied
exercise examples remain available separately.

## Final lab tasks and added solutions

| Folder | Lab task from page 3 | Implemented verification |
| --- | --- | --- |
| `Tasks/Task-01` | Handle simple, confirm, and prompt alerts | Read and accept the simple alert; verify both OK and Cancel confirm results; enter and verify a prompt name |
| `Tasks/Task-02` | Dismiss a confirm dialog; capture and print the page result | Assert the response is `You selected Cancel`, then print and save it |
| `Tasks/Task-03` | Enter your name in a prompt and verify the response | Assert the full response matches the entered name, then print and save it |

Each task file includes the original task prompt, source page, and the
statement that its implementation was added for this package. All three
tasks are complete standalone programs.

## Supplied exercise code

| Folder | Source exercise | Page(s) | Extraction notes |
| --- | --- | --- | --- |
| `Exercises/Exercise-01` | Simple Alert (accept / dismiss) | 2 | Complete code extracted; indentation normalized to the rendered page |
| `Exercises/Exercise-02` | Confirm Dialog | 2-3 | Added missing `webdriver`/`By` imports, browser creation, and cleanup around the supplied snippet |
| `Exercises/Exercise-03` | Prompt Dialog | 3 | Added missing imports, browser creation, and cleanup around the supplied snippet |

The original Exercise 3 retains the sample name `Hassan Raza` from the
manual. It prints the prompt response for visual verification and contains
no automated assertion. The supplied example interaction logic is
unchanged. All additions needed to make snippets standalone are identified
in their module docstrings and comments.

## Running a task

Install the root project's requirements and Google Chrome as described in
the root README. From this lab directory, run:

```bash
python Tasks/Task-01/task_01_all_alert_types.py --name "Your Name"
python Tasks/Task-02/task_02_confirm_result.py
python Tasks/Task-03/task_03_prompt_name_verification.py --name "Your Name"
```

Replace `Your Name` with your name. Tasks 1 and 3 use `Student Name` as
demonstration text when `--name` is omitted. Run Python normally, without
`-O`, so the verification assertions remain enabled.

The added solutions create separate visible Chrome sessions, wait for
dialogs explicitly, read and handle each dialog, verify the webpage
response, and close the browser in `finally`. They do not set an implicit
wait. No shared helper module is required. The DemoQA button ID
`promtButton` is intentionally spelled that way in the scripts.

## Output and verification

When an added task solution runs, it writes a timestamped JSON report to
`Output/results/` and attempts to save a viewport screenshot to
`Output/screenshots/`. Screenshot evidence shows the webpage after dialogs
are handled; it does not claim to capture a native alert window. Paths are
based on the script location, independent of the terminal's current
directory. Reports include actual observations, pass/fail status, and any
exception. A screenshot problem is recorded separately. The supplied
exercise examples print to the console and do not automatically save
reports or screenshots.

This output edition includes actual headless Selenium executions against
a locally served copy of DemoQA client-side assets. All three final-task
programs and all three supplied exercise examples completed successfully.
These are local demonstrations, not live DemoQA test results. See
`Output/EXECUTION_NOTES.md` for evidence paths and execution context.

The delivered Python scripts still target the original live website when
run normally. Changed locators, response wording, overlays, or network
problems may require investigation if a future live execution fails.

## Submission instructions from the PDF

Submit Python source code and terminal output showing the alert text, the
confirm result, and the prompt response. Include screenshots of the browser
page where applicable. Run your programs to produce the actual evidence.

## Implementation references

- [Selenium: JavaScript alerts, prompts, and confirmations](https://www.selenium.dev/documentation/webdriver/interactions/alerts/)
- [Selenium: Waiting strategies](https://www.selenium.dev/documentation/webdriver/waits/)
- [Selenium: Python expected conditions](https://www.selenium.dev/selenium/docs/api/py/selenium_webdriver_support/selenium.webdriver.support.expected_conditions.html)
- [DemoQA Alerts](https://demoqa.com/alerts)
