import re
from fractions import Fraction

NUMBER = re.compile(r"-?(?:\d+(?:\.\d{1,6})?|\.\d{1,6})\Z") # Apparently I did not close some () or something {}.
OPERATIONS = {"of", "what_percent", "increase", "decrease", "change"}

def parse_number(value):
    if not NUMBER.fullmatch(value):
        raise ValueError("Enter valid numbers (up to 6 decimal places).")
    number = Fraction(value)
    if abs(number) > 1_000_000_000:
        raise ValueError("Please use smaller numbers.")
    return number
def as_text(number):
    if number.denominator == 1:
        return str(number.numerator)
    return f"{number.numerator}/{number.denominator}"
def as_latex(number):
    if number.denominator == 1:
        return str(number.numerator)
    sign = "-" if number < 0 else ""
    return (
        rf"{sign}\frac{{{abs(number.numerator)}}}"
        rf"{{{number.denominator}}}"
    )
def solve_percentages(equation):
    if not isinstance(equation, str) or len(equation) > 160:
        raise ValueError("Invalid percentage expression.")
    parts = equation.split("|")
    if len(parts) != 3:
        raise ValueError("Invalid percentage expression.")
    operation, first, second = parts
    if operation not in OPERATIONS:
        raise ValueError("Unsupported percentage operation.")

    a = parse_number(first.strip())
    b = parse_number(second.strip())
    steps = []

    def add_step(title, latex):
        steps.append({"title": title, "latex": latex})
    if operation == "of":
        add_step(
            "percentageStepFormula",
            rf"{as_latex(a)}\%\ \text{{of}}\ {as_latex(b)}"
            rf"=\frac{{{as_latex(a)}}}{{100}}\cdot {as_latex(b)}"
        )
        answer = a * b / 100
    elif operation == "what_percent":
        if b == 0:
            raise ValueError("The total cannot be zero.")
        add_step(
            "percentageStepFormula",
            rf"\frac{{{as_latex(a)}}}{{as_latex(b)}}\cdot100\%"
        )
        answer = a / b * 100
    elif operation in ("increase", "decrease"):
        if b < 0:
            raise ValueError("The percentage cannot be negative.")
        sign = "+" if operation == "increase" else "-"
        multiplier = 1 + b / 100 if operation == "increase" else 1 - b / 100

        add_step(
            "percentageStepFormula",
            rf"{as_latex(a)}\left(1{sign}"
            rf"\frac{{{as_latex(b)}}}{{100}}\right)"
        )
        add_step(
            "percentageStepMultiplier",
            rf"{as_latex(a)}\cdot {as_latex(multiplier)}"
        )
        answer = a * multiplier
    else:
        if a <= 0:
            raise ValueError("The original value must be positive.")
        difference = b - a
        add_step(
            "percentageStepDifference",
            rf"{as_latex(b)}-{as_latex(a)}"
            rf"={as_latex(difference)}"
        )
        add_step(
            "percentageStepFormula",
            rf"\frac{{{as_latex(difference)}}}"
            rf"={{{as_latex(a)}}}\cdot100\%"
        )
        answer = difference / a * 100
        is_percent = operation in ("what_percent", "change")
        final_latex = as_latex(answer) + (r"\%" if is_percent else "")
        display_answer = as_text(answer) + ("%" if is_percent else "")

        add_step("percentageStepResult", final_latex)
        return {
            "type": "percentage",
            "operation": operation,
            "answer": display_answer,
            "final_latex": final_latex,
            "steps": steps,
        }



