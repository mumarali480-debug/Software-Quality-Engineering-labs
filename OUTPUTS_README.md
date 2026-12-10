# Generated outputs - read first

This edition contains actual captured output for the lab activities, with the
execution target stated in every report. It does not claim that all original
Python scripts were tested against live internet websites.

## Execution modes

- **Local practice pages:** Browser navigation, search input, and screenshot
  exercises used visibly labeled educational pages. These are not Google,
  Wikipedia, Python.org, or Selenium.dev screenshots.
- **Local application snapshots:** DemoQA and SauceDemo activities used
  unchanged client-side HTML, JavaScript, CSS, and assets downloaded from the
  public sites, served locally. Browser interactions and recorded outcomes are
  real; network conditions and live-service behavior are not being tested.
- **Supplied local examples:** The password-confirmation exercise and deliberate
  screenshot-failure demonstration ran on their included local practice pages.
- **Manual analysis:** Lab 02 classifications and reports are proposed judgments
  based on recorded local observations. Its life cycle exercise is explicitly
  a simulation, as required by the manual.
- **Live browser observations:** The separately labeled Live_Browser_Observations
  folder contains real hosted-browser captures of the live DemoQA form. These
  were browser interactions, not executions of the Python scripts.

## Where to look

- Each lab's Output/results/execution folder contains raw stdout, stderr,
  console transcripts, and execution.json for its programs.
- The `local_demo` execution folders are the primary demonstration runs.
- `execution.json` records the originally requested URL and the actual local
  URL. Inherited task JSON can retain its configured source URL; that value
  alone does not mean the run was against the live website.
- Output/screenshots contains genuine captured browser images. Some inherited
  filenames still mention Google or Wikipedia; use execution metadata to see
  the actual local demonstration target.
- The screenshot-ready report images and complete PDF collect the primary runs
  and label their modes directly on the page.
- `Output_Reports/Lab_Overviews` contains one image for every lab.
  `Output_Reports/Task_Cards` contains individual output and screenshot cards.
  `Output_Reports/All_Lab_Outputs.pdf` includes complete stdout and stderr,
  separately labeled result summaries, and the captured browser images.

## Preserved failures

Lab 06 Task 3 deliberately produces one passing test, one assertion failure,
and one error so that failure screenshots are generated. The original Lab 06
Exercise 3 also fails its Google-title assertion on the clearly labeled local
search page; this does not indicate a failure of the live Google page.

Lab 07's strict phone-input test detects letters retained in the text field
while submission validation rejects them. Both outcomes are reported. The
assertion was not weakened to manufacture a pass.

Lab 02's checkout challenge recorded all six conditions: three passed and three
need a stated requirement before they can be classified. The local run did not
establish three confirmed challenge defects; the manual's request for three
defect reports remains a follow-up, rather than being filled with invented bugs.

Preliminary `_initial` external-page attempts are retained as diagnostics.
External networking first returned empty pages, then rejected a proxy
certificate. Certificate checks were not disabled. A preliminary Lab 01
script exited 0 despite empty page titles; that run is explicitly marked
inconclusive and is excluded from the primary report.

Third-party application bundles and downloaded browser binaries are not
included in this archive. Original lab scripts retain their live-site URLs;
running those scripts normally on your computer targets the sites stated in
the manuals. The local output images are demonstration evidence, not a claim
that those original URLs passed a live Selenium test.
