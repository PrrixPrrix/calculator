"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""
import math
from calculator import add, subtract, multiply, divide
operations = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}

def process_calculation(operation, a_text, b_text):
    op = operation.strip()
    if op not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")
    if not (math.isfinite(a) and math.isfinite(b)):
        return ("ERROR", "", "INVALID_NUMBER")
    if op == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    return("OK", operations[op](a, b), "")

    raise NotImplementedError("Complete process_calculation for the coursework")
