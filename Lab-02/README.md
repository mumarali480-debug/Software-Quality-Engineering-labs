# Lab 02 - Defect Life Cycle, Bug Reporting, Severity & Priority

Source: `STQA_Lab_Manual_02.pdf` (8 pages).

This supplied Lab 02 is a **manual Software Testing and Quality Assurance lab**
using SauceDemo, spreadsheets, screenshots, and peer triage. It is not a Selenium
element-location lab, even though Lab 03 refers to an element-location Lab 02.
The attached PDF contains no Python programs. All scripts here are added support
for the actual manual activities in the attached file.

## Task mapping

| Folder | Source activity | What the script does |
| --- | --- | --- |
| Tasks/Task-01 | Task 1, p. 6 | Opens problem_user, verifies Products, saves a screenshot and environment information |
| Tasks/Task-02 | Task 2, p. 6 | Measures login-to-Products time for two accounts; guides manual exploration and records observations |
| Tasks/Task-03 | Task 3, p. 6 | Asks which observations are defects; records severity, priority, and their justifications |
| Tasks/Task-04 | Task 4, p. 6 | Builds formal CSV/JSON defect reports from your classifications |
| Exercises/Exercise-01 | Section 7, p. 7 | Records peer triage, a labeled life cycle simulation, and defect metrics |
| Exercises/Exercise-02 | Section 10, pp. 7-8 | Provides six checkout conditions and records manual results plus observed/hypothetical reports |

## Run in order

From the project root, after installing the dependencies:

```bash
python Lab-02/Tasks/Task-01/task_01_environment_setup.py --roll-number YOUR_ROLL_NUMBER
python Lab-02/Tasks/Task-02/task_02_exploratory_bug_hunting.py
python Lab-02/Tasks/Task-03/task_03_classify_defects.py
python Lab-02/Tasks/Task-04/task_04_formal_defect_reports.py
python Lab-02/Exercises/Exercise-01/exercise_01_lifecycle_simulation.py
python Lab-02/Exercises/Exercise-02/exercise_02_checkout_challenge.py
```

Task 2 is interactive: use the browser to investigate, then type observations in
the terminal. It saves each entered observation before attempting a screenshot.
Use `--resume "path/to/raw_observations_....csv"` when continuing an earlier run;
this preserves old observations and avoids repeating recorded login timings.
Tasks 3 and 4 select the most
recent preceding CSV by default; use `--input "path/to/file.csv"` to choose a
specific run. These two scripts and the supplemental worksheets use only
Python's standard library. Tasks 1 and 2 require Selenium and Chrome.

Task 1 creates `Output/results/LAB02_<roll number>` for its environment report.
The later tasks save timestamped CSV/JSON files directly under `Output/results`;
screenshots go under `Output/screenshots`. Open CSVs in Excel or import them into
Google Sheets. The `Templates` folder provides blank worksheets you can fill in
manually. No observations, classifications, or screenshots are prefilled as
executed results.

For the challenge worksheet alone:

```bash
python Lab-02/Exercises/Exercise-02/exercise_02_checkout_challenge.py --template-only
```

## Manual deliverables still require your work

The PDF asks for at least **8 raw observations**, **5 formal defect reports**,
peer-triage notes for **3 defects**, challenge results, and a **5-7 sentence
conclusion**. Its challenge section asks for at least **6 test conditions and
3 real or hypothetical defects**. The scripts record your evidence; they do not
guarantee you will find those counts. Successful behavior and timing measurements
are observations, not automatically defects. Confirm requirements and reproduce
suspected issues before classifying them.

Exchange reports with your partner yourself. The life cycle script only records
decisions and a clearly labeled simulation; it sends nothing to anyone. A
`Fixed` or retest comment in that simulation is not a claim about the live site's
development process. The timing comparison is one sample per account in a fresh
Chrome session, measured from Login click until the Products heading is visible.
It is not a controlled performance benchmark.

## References and validation

- Source task wording and accounts: supplied PDF, pp. 4 and 6-8.
- Sauce Labs login selectors: [official login component](https://github.com/saucelabs/sample-app-web/blob/main/src/pages/Login.jsx).
- [Official Sauce Labs Selenium login example](https://docs.saucelabs.com/web-apps/automated-testing/playwright/selenium-grid/) supplies the `data-test` username/password/login-button selectors.

Scripts are syntax-checked. Offline CSV/classification/report behavior is checked
with synthetic verification inputs outside this deliverable; live SauceDemo
browser sessions were not run while preparing the package.


## Included output edition

Actual local-snapshot evidence is now included. See `Output/EXECUTION_NOTES.md`
for execution scope, automated equivalents, proposed classifications, explicit
lifecycle simulation, and the checkout follow-up that remains.
