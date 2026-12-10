# Execution context for the included outputs

**These results come from actual Selenium executions on local demonstration
targets. They are not live-site test results.**

The scripts were executed in headless Chrome with their browser interactions
and assertions preserved. A wrapper explicitly mapped the original requested
URLs to local targets and captured actual stdout, stderr, exit codes,
browser-session details, and screenshots before closing each browser.

- The three final-task solutions and three supplied exercise examples ran
  against a local copy of DemoQA client-side assets.
- All six local demonstrations returned exit code 0.
- Authored Tasks 1 and 3 used the documented sample name `Student Name`.
  Original Exercise 3 retained the source manual's sample name `Hassan Raza`.
- Screenshots show the webpage after dialogs were handled. The actual dialog
  messages are recorded in console output; screenshots do not depict native
  alert windows.

## Where to find the evidence

Each `results/execution/*_local_demo/` folder contains:

- `console.txt`: readable combined console evidence and execution mode.
- `stdout.txt` and `stderr.txt`: the program's actual captured output.
- `execution.json`: exit code, local execution mode, requested-to-local URL
  mappings, final browser URL/title, and screenshot paths.

Matching screenshots are under `screenshots/execution/*_local_demo/`.
Authored task programs also wrote their normal timestamped JSON reports and
screenshots directly within the standard output folders.

The `url` value in a task's own JSON report is its original requested URL
constant. During these runs the wrapper mapped that request to the local
URL recorded in `execution.json`. Preserve this distinction when sharing
or citing the output. The raw output files have not been edited to imply
that local execution occurred on the live site.

No source-code correction was needed for these local demonstrations.
