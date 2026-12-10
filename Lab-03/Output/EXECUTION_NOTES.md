# Execution context for the included outputs

**These results come from actual Selenium executions on local demonstration
targets. They are not live-site test results.**

The scripts were executed in headless Chrome with their browser interactions
and assertions preserved. A wrapper explicitly mapped the original requested
URLs to local targets and captured actual stdout, stderr, exit codes,
browser-session details, and screenshots before closing each browser.

- Task 1 ran against an educational local search page that visibly identifies
  itself as a local demo. It accepts the query and updates its title; it does
  not send a search request to Google or return internet search results.
- Tasks 2-6 ran against a local copy of DemoQA client-side assets.
- All six local demonstrations returned exit code 0.
- The original external-site attempts for Tasks 1 and 2 failed on blank pages.
  Their `_initial` folders preserve the actual failures and are not successful
  output examples.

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
