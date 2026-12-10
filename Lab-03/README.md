# Lab 03 - Interacting with Form Elements

Source: `SQE_Lab_03_Interacting_with_Form_Elements.pdf` (5 pages).
The `Task-NN` numbers preserve the PDF's Example 1, Example 2, and
Exercises 3-6 numbering.

| Folder | Source heading | Page | Included program |
| --- | --- | --- | --- |
| `Tasks/Task-01` | Example 1 - Text Input, Clear, and Submit | 3 | Original extracted Google search example |
| `Tasks/Task-02` | Example 2 - Checkboxes and Radio Buttons | 3 | Added solution: check initial state, select checkbox and radio, verify both |
| `Tasks/Task-03` | Exercise 3 - Registration Form Basics | 4 | Added solution: fill and verify name, email, gender, and mobile |
| `Tasks/Task-04` | Exercise 4 - Checkbox State Verification | 4 | Added solution: verify both toggles and restoration of initial state |
| `Tasks/Task-05` | Exercise 5 - Radio Button Selection | 4 | Added solution: verify two selections and group exclusivity |
| `Tasks/Task-06` | Exercise 6 - Dropdown Selection | 4 | Added solution: select by text, index, and value; verify and print each selection |

## What was extracted and what was added

The source was visually checked. Example 1 contains complete code, which is
preserved with a provenance docstring. Example 2 has a description but no
code block; Exercises 3-6 contain prompts without solutions. Complete
implementations were added for Tasks 2-6 at your request. Their module
docstrings preserve the source prompt and explicitly identify the code as
an implementation added for this package.

Tasks 2-5 use the DemoQA practice form. They click labels associated with
the visually hidden checkbox/radio inputs, then check the actual input
states. Task 3 uses clearly marked demonstration data and verifies the
entered values without submitting the form, as the exercise requests.
Task 6 uses the standard `oldSelectMenu` dropdown on DemoQA's Select Menu
page. It reads option text, index, and value from the current page, then
uses and verifies all three selection methods.

## Running a task

Install the root project's requirements and Google Chrome as described in
the root README. From this lab directory, run a task such as:

```bash
python Tasks/Task-03/task_03_registration_form_basics.py
```

Run Python normally, without `-O`, so the verification assertions remain
enabled. Every added solution creates its own visible Chrome session,
uses explicit waits, checks the expected result, and closes the browser in
`finally`. An assertion or browser error produces a nonzero process exit.
No shared helper module is required.

Example 1 retains the PDF's original fixed delays and normal-path
`driver.quit()` behavior. It prints its output to the console and does not
automatically create the output files described below.

## Output and verification

When an added solution runs, it writes a timestamped JSON report to
`Output/results/` and attempts to save the current browser viewport to
`Output/screenshots/`. Output paths are based on the script location, so
they work regardless of the terminal's current directory. The JSON report
includes actual observations, pass/fail status, and any exception; a
screenshot problem is recorded separately. Each run uses unique filenames.

This output edition includes actual headless Selenium executions on local
demonstration targets. Task 1 used a clearly labelled local search practice
page; Tasks 2-6 used a locally served copy of DemoQA client-side assets.
These are not live Google or live DemoQA test results. All six local
executions completed successfully. The original external-site attempts for
Tasks 1-2 failed because the browser received blank pages; those diagnostic
records remain in the output folders. See `Output/EXECUTION_NOTES.md`.

The delivered Python scripts still target their original live websites
when run normally. Live HTML, overlays, and network availability can affect
execution, so inspect the current page if a locator or assertion fails.

## Submission instructions from the PDF

Submit four completed Python programs for Exercises 3-6, including relevant
console output or other results that demonstrate the interactions and
verification steps. Run the corresponding programs yourself to generate
your actual output evidence.

## Implementation references

- [Selenium: Interacting with web elements](https://www.selenium.dev/documentation/webdriver/elements/interactions/)
- [Selenium: Waiting strategies](https://www.selenium.dev/documentation/webdriver/waits/)
- [Selenium: Working with select list elements](https://www.selenium.dev/documentation/webdriver/support_features/select_lists/)
- [DemoQA practice form](https://demoqa.com/automation-practice-form)
- [DemoQA Select Menu](https://demoqa.com/select-menu)
