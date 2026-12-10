# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: c3c875024c28acb425c29986444617748083b2a5 
- Reused lab files, tests and examples: reused calculator.py and test_calculator.py
- Feature branch and PR: Test feature in evidence
- Self-review: make sure that the 4 functions in calculator.py were the same and unchanged. Ensured that the calculations were correctly made.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 and R2, used test_batch_calculator.py with 4 operations, zero division, whitespace, unknown operation and invalid number
- Expected result and actual failure: adding 7 and 4 should give ok 11, instead it give notimplementederror
- Before/fix commits: [hashes]
- Failing/passing local runs: before gave 6 fails, 7 passed, after gave 13 pass. evidence in evidence folder
- Failing/passing CI runs: screenshot in evidence folder
- CI diagnosis: merging to main failed on latest ubuntu. The float numbers said were invalid when they were real
- Cause and implementation fix: notimplementederror was raised because the float number was not recognised.

## 3. Repeatable checks and local hook

- Common check script: check.sh test_batch_calculator.py test_calculator.py
- Prerequisites and hook installation: activate python sccm-4910 environment, chmod +x hooks/pre-commit, git config core.hooksPath hooks
- Blocked commit attempt: base commit: 48af195 on branch lab10-deployment
- Permitted commit after the fix: [lab10-deployment 9ca6b20] fixed process calculation for blocked commit / 1 file changed, 7 insertions(+)
- Hook limitations and independent CI checks: only available on host machine with enabled environment. It can be bypassed with git commit --no-verify. The checks are enforced even with the hook being skipped.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: saed runs to evidence folder. 
commands: 
python3 batch_runner.py data/[mixed file].csv mixed-results.csv > evidence/native-mixed.out 2> evidence/native-mixed.err
python3 batch_runner.py data/[normal file].csv results.csv > evidence/native-normal.out 2> evidence/native-normal.err
- Container build/run commands and image tag: docker build -t calculator-batch:1.0 .
docker run --rm -v "$PWD:/work" -w /work calculator-batch:1.0 \
  python3 batch_runner.py data/[mixed file].csv evidence/container-mixed-results.csv
- Input/output transfer: $PWD:/work connects to the calculator folder, reads data and outputs result
- Mixed-run interpretation: the runner prints a summary line to output, saved in evidence/native-mixed.out. Says how many errors there were and how many were fine. An error was 2,ERROR,,DIVISION_BY_ZERO and a successful record was 7,OK,3.25,
- Python version and Docker environment: python version 3.12.2, docker podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
