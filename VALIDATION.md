# Validation and execution evidence

Updated on 9 December 2026. See [OUTPUTS_README.md](OUTPUTS_README.md) for output locations and execution labels.

## Prior stage: source-package preparation

Before browser provisioning, the source package received these checks:

- All seven PDFs were read; practical-code pages were visually inspected, and source numbering, provenance, indentation, and folder coverage were checked.
- All 39 primary Python files were parsed and compiled. The original source ZIP's integrity and expected directories were checked.
- Lab 02's classification, report, life cycle, and challenge workflows were exercised with clearly synthetic inputs kept outside the deliverable. Simulated-driver checks covered observation preservation, screenshot errors, and `--resume`.
- Simulated-driver checks covered Lab 06 failure/error callbacks and screenshot capture before cleanup.
- Lab 07's local HTML IDs and constraints were checked; its JavaScript passed `node --check`. DemoQA's served source was inspected for field IDs, validation rules, and the absent password-confirmation field.

At that earlier stage, Selenium and a working local browser/driver were unavailable. Those were historical limits; they do not describe the output edition below.

## Output edition: completed execution and audit

- **39 primary activities have evidence:** 38 source-edition programs were executed, and Lab 02's interactive Task 02 is represented by an explicitly labeled automated exploration equivalent. The original interactive Task 02 was not executed.
- Selenium and official Chrome for Testing headless shell/ChromeDriver **159.0.8154.59** produced actual browser screenshots and logs. Browser targets were labeled local practice pages, unchanged downloaded DemoQA/SauceDemo client-side snapshots, or the supplied local examples. Reporting scripts also ran on the recorded observations.
- The primary records contain **36 zero-exit completions and 3 nonzero outcomes**. Completion does not imply a passing assertion where an extracted example only prints observations.
- Lab 06 Task 03 retains its intentional assertion failure and error. Lab 06 Exercise 03 retains its Google-title mismatch on a labeled local search page. Lab 07 Task 02 retains the strict phone-filtering failure while separately recording successful invalid-submission rejection.
- Lab 02 severity/priority choices are assistant-proposed judgments; its developer-fix/retest sequence is explicitly simulated. No peer review or live SauceDemo exploration is claimed.
- Live hosted-browser observations of DemoQA were collected separately. They are actual browser interactions, **not executions of the Python scripts**.
- A byte-for-byte comparison confirmed that all **39 primary `Tasks`/`Exercises` Python files are unchanged** from the source edition, with no missing or extra primary scripts. Supplemental execution-support files are separate.

## Limits and provenance

Local Selenium's external connection attempts returned empty responses or rejected the configured proxy certificate. Certificate checks were not disabled. The primary local runs do not test live-site networking, backend services, advertisements, consent flows, or current production availability. A preliminary zero-exit run with empty page titles is excluded from the primary evidence.

Execution metadata records modes and requested/actual URLs. Some original filenames and task reports retain configured website names; those names alone do not establish a live-site run. Third-party application bundles, downloaded browser binaries, and the earlier synthetic verification data are excluded from the output project. Recorded failures and their evidence are preserved; the 39 source-edition programs retain their configured URLs for normal execution on your computer.
