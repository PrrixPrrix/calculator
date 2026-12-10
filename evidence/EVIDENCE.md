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

- Checked-out source commit and CI run: cef0478002c31e7eac4d33f2b86d104ed282ceb0
- Test gate, image build and smoke-test outcomes: bash check.sh for test gate, podman build -t calculator:ci . for image build and bash scripts/smoke_test.sh calculator:ci for smoke test. Test gate outputs 13 passed, image build says podman image was built and smoke test says 4 successed, 2 failed
- Smoke fixture and expected-output check: smoke input has 6 calculations, including 2 errors. smoke expected has the correct answers.
- Failure handling: CI steps run in order and stops when one fails. A failed test is no image built.

## 6. Reproduction notes

- Checkout tested during development: 8b2fdd5 is the hash for testing. (HEAD -> main, origin/main, origin/HEAD) Merge pull request #20 from PrrixPrrix/lab10-deployment.
- Documented setup and commands tried: Followed README.md -> Setup environment, bash check and hook setup, ran batch run, podman build and smoke tests
- Outcome and any limitations: All commands worked. 13 Passed, 0 exit code for batch, podman image built and smoke test passed. Limitation of unable to run without python environment. Docker had to use chmod 0644


