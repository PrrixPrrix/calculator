Create a calculator 
python 3 calculator
enter 2 numbers and an operator
display and read result
no GUI
numeric inputs and non-zero divisor for first version

RUN: python3 calculator.py

chmod +x run.sh
./run.sh
Stop with crtl+C

hooks/pre-commit runs bash check.sh before every commit.
After cloning, enable it with:
    chmod +x hooks/pre-commit
    git config core.hooksPath hooks
The sccm-4910 Python environment (with pytest) must be active.

source/opt/python-venv/sccm-4910/bin/activate
bash check.sh
python3 batch_runner.py
podman  build -t calculator-batch:1.0
bash scripts/smoke_test.sh calculator:ci

Python 3.12.3
Podman 4.9.3
