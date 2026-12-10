# Lab 07 - Form Validation using Selenium

Source: `SQE_Lab_07_Form_Validation_Hassan_Raza.pdf` (3 pages).

The source manual contains two code examples and three task instructions. The examples are extracted code; the task files contain **new Python solutions**, added as requested. Their headers make this distinction explicit.

## Generated outputs included

The `Output` folders now contain **actual Selenium screenshots, console logs, and JSON reports**. The execution context differs by task:

| Item | Execution target | Recorded outcome |
| --- | --- | --- |
| Task 01 | Local snapshot of DemoQA's downloaded client-side application | PASS: empty required values rejected. |
| Task 02 | Same local DemoQA snapshot | FAIL for strict letter-entry filtering; PASS for rejecting invalid submission; numeric positive control valid. |
| Task 03 | Included local password-confirmation HTML form | PASS: mismatch rejected and matching correction accepted. |
| Exercise 01 | Local DemoQA snapshot | Completed; printed actual border color. |
| Exercise 02 | Local DemoQA snapshot | Completed; printed actual invalid-email validation messages and the final valid-format value. |

**The snapshot runs are local demonstrations, not live-site Selenium results.** The downloaded application's HTML, JavaScript, CSS, and required visual assets were preserved without changing the form logic. Live external browser navigation in this execution environment was blocked by certificate/network configuration; certificate verification was not disabled. Third-party ad/analytics resources did not load in the local runs. A normal local Chrome installation running the task commands below still targets the live site.

The third-party application source snapshot is not redistributed in this folder. Execution metadata records requested and actual URLs; task result JSON files also carry a provenance annotation for local snapshot runs. The original test observations and assertions are preserved, including Task 02's failure. Computed CSS colors are the values sampled when the script reads them; a CSS transition may settle further before a later screenshot.


## Task solutions

The source task numbers **19-21** map to this lab's **Task-01, Task-02, and Task-03**. The source prompts appear on page 2.

| Folder | Source task | Python file | What it checks |
| --- | --- | --- | --- |
| `Tasks/Task-01/` | 19 | `task_01_required_fields.py` | Empty required fields are invalid, provide native validation messages, receive invalid CSS state, and do not open the success modal. |
| `Tasks/Task-02/` | 20 | `task_02_phone_alphabetical_characters.py` | Letter entry versus invalid submission rejection, plus a valid 10-digit numeric control. |
| `Tasks/Task-03/` | 21 | `task_03_password_confirmation.py` | A local form rejects mismatched passwords and accepts a corrected matching pair. |

### Task 01: What counts as validation feedback

This solution reads each required control's `validity`, `validationMessage`, computed border color, and `:invalid` state. It records actual messages without matching browser-specific or language-specific wording. The test also records visible inline messages, if present.

DemoQA's form uses `novalidate` and a custom submit handler. A native `validationMessage` property therefore **does not prove that a browser popup or inline message is visible**. The report distinguishes those observations and confirms that the form receives its `was-validated` style. It does not require a particular numeric RGB color.

### Task 02: A failure can be a correct test result

The script distinguishes these two requirements:

1. **Input filtering:** alphabetical characters never remain in the phone field.
2. **Submission validation:** an invalid phone value is rejected, with validation feedback.

The final assertion tests the literal, stricter input-filtering requirement. If letters remain in the input but the form correctly rejects them, the JSON report records `input_filtering_passed: false` and `submission_rejection_passed: true`, and the script exits with an assertion failure. This is a reported behavior of the website; it is not disguised as a passing input-filter test.

Inspection of DemoQA's served application source during preparation found a text phone input with numeric pattern `\d*` and a length of 10, without an input-filtering handler. **Submission rejection with a strict filtering failure is therefore expected from that inspected implementation.** This is an inference from source inspection; the website was not run in a browser here. The script records the actual outcome when you execute it.

Other mandatory fields are filled first so that an unrelated empty field cannot cause a false phone-test success. A 10-digit numeric control then confirms that the field can accept valid input. The script does not modify the site's validation rules.

### Task 03: Explicit local-page adaptation

The [DemoQA student registration form](https://demoqa.com/automation-practice-form) has no password-confirmation field, and the PDF does not provide another suitable target. The supplied `Resources/password_confirmation_form.html` is therefore a **separate local practice form** created for this task. This test is not a claim about DemoQA password behavior.

The script opens the local file by an absolute `file:` URI, enters two different passwords, verifies the visible mismatch error and blocked submission, corrects the confirmation, and verifies successful local validation. The HTML file works without a web server and sends no data. Keep the `Resources` folder with this lab.

## Preserved PDF examples

| Source example | File | Source page |
| --- | --- | --- |
| Exercise 1: Required Field Validation | `Exercises/Exercise-01/exercise_01_required_field_validation.py` | 1 |
| Exercise 2: Email Format Validation | `Exercises/Exercise-02/exercise_02_email_format_validation.py` | 2 |

These are the supplied scripts, with PDF layout and indentation cleaned up. They print observations and have no pass/fail assertions. Their original website locators, browser choices, waits, and test data were preserved. Unlike the added task solutions, the examples do not automatically write output files.

## Run a task

From the project root, after installing the root `requirements.txt` and Google Chrome:

```bash
python Lab-07/Tasks/Task-01/task_01_required_fields.py
python Lab-07/Tasks/Task-02/task_02_phone_alphabetical_characters.py
python Lab-07/Tasks/Task-03/task_03_password_confirmation.py
```

Add `--headless` to a task command to run without a visible Chrome window. The first two tasks require internet access to DemoQA. The third uses the included HTML file; Chrome and its driver must still be available. Run normally with Python, without its `-O` option, so assertions stay enabled.

To run an original PDF example:

```bash
python Lab-07/Exercises/Exercise-01/exercise_01_required_field_validation.py
```

## Outputs and verification limits

Each task creates timestamped files, anchored to its own lab directory regardless of your terminal's current working directory:

- `Output/screenshots/`: screenshots from the actual browser run.
- `Output/results/`: JSON reports with observations, `PASS`/`FAIL`/`ERROR`, and error details when applicable.

Assertion failures and unexpected errors are raised after the reporting cleanup, so a failed test does not appear as a successful command. Browser sessions are closed in `finally` blocks. The included screenshots and reports come from the executions listed above; no fabricated passing output is included.

All five Python files were checked for syntax. The local fixture's JavaScript syntax and required element IDs were checked. For this output edition, Selenium and the official Chrome for Testing headless shell with matching ChromeDriver 159.0.8154.59 were provisioned, and all five items were executed against the explicitly identified local targets above. The original extracted examples have no assertions; successful completion is not presented as a broader quality certification.

## Technical references

The inspected page and implementation details were checked on 9 December 2026:

- [DemoQA practice form](https://demoqa.com/automation-practice-form).
- [DemoQA application JavaScript served by that page at inspection time](https://demoqa.com/assets/index-D_rDx8ml.js). Asset filenames can change as the site updates.
- [Selenium waiting strategies](https://www.selenium.dev/documentation/webdriver/waits/) for explicit waits.
- [Selenium Python WebElement API](https://www.selenium.dev/selenium/docs/api/py/selenium_webdriver_remote/selenium.webdriver.remote.webelement.html) for element properties, CSS values, and interactions.
