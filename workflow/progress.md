# Research checkpoint

ORA-12 attempt 1 complete. Artifact commit `266d13bc324d7aeded9e54aea16557eb874f3513`. Checks and reviewed hashes are in workflow/reports/ORA-12-attempt-1.json. Run `python scripts/check_workflow.py next` to select the next eligible card.

The three-completion invocation limit was reached with ORA-01, ORA-07 and ORA-12 accepted. No other pending card has satisfied dependencies. ORA-02 requires the Bondetti article and supplements. ORA-10 requires the Dobson experimental article and Destaillats CFAM review. Retry the appropriate blocked task when source access changes. All recovery and acceptance records remain local on research/apaa-audit. GitHub rejected the checkpoint push under its commit-email privacy protection (GH007).

At 703a773 the live queue passes check and next reports BLOCKED. The separate regression suite passed all 11 tests during ORA-01. Rerun on the final committed queue: seven passed, one failed and three errored (workflow/logs/final-workflow-tests.txt). WorkflowChecks.setUp copies the live queue, while these four tests assume initial pending states. Preserve the accepted queue. A separate test-maintenance change can use a fixed initial fixture.

ORA-02 resumed at b2a4c54, attempt 2. Crossref and OpenAlex now respond after the environment update. Verify the article and supplement contents.
