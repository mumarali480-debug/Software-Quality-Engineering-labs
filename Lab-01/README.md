# Lab 01 - Launch Browser & Navigate URLs

Source: `SQE_Lab_01.pdf` (8 pages).

| Folder | Source activity | Content |
| --- | --- | --- |
| Tasks/Task-01 | Example 1, pp. 4-5 | Extracted complete browser-navigation example |
| Tasks/Task-02 | Example 2, pp. 5-6 | Extracted maximize/title/URL example |
| Tasks/Task-03 | Exercise 3, p. 6 | Added solution: three-website navigation |
| Tasks/Task-04 | Exercise 4, p. 6 | Added solution: browser history |
| Tasks/Task-05 | Exercise 5, p. 6 | Added solution: refresh verification |
| Tasks/Task-06 | Exercise 6, p. 7 | Added solution: complete navigation test |

The PDF requests Exercises 3-6 for submission. Examples 1-2 are also included
so all numbered practical activities are available. The original examples are
preserved, including their short `time.sleep` calls; PDF indentation was cleaned.

## Run

From the project root after installing `requirements.txt`:

```bash
python Lab-01/Tasks/Task-01/task_01_basic_navigation.py
python Lab-01/Tasks/Task-03/task_03_three_websites.py
```

Run each file separately. Added solutions use the permitted choice of websites:
Example.com, Python.org, and Selenium.dev. They verify navigation and save actual
run information and a final screenshot in `Output/results` and
`Output/screenshots`, independent of the terminal's current folder. Original
examples print to the terminal only. Internet and a usable Chrome installation
are required. These scripts have been syntax-checked; live website runs were not
performed while preparing the package.

## Generated output edition

All six programs have now been executed through Selenium on explicitly labeled
local navigation/search practice pages. They exited 0 and produced actual
console logs and screenshots. These are not live Google/Wikipedia/Python.org
results. See Output/results/execution/*_local_demo and OUTPUTS_README.md in
the project root. The original Python source remains unchanged.
