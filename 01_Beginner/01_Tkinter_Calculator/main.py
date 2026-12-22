import ast
import math
import operator
import tkinter as tk

# Only basic arithmetic operators are allowed; Python expressions and
# function calls are deliberately rejected.
_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_calculate(expression):
    """Evaluate a restricted arithmetic expression without using eval()."""
    if len(expression) > 100:
        raise ValueError("Expression is too long.")

    tree = ast.parse(expression, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError("Expression is too complex.")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            value = node.value
            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError("Numbers must be finite.")
            if abs(value) > 1e100:
                raise ValueError("Number is too large.")
            return value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            if isinstance(node.op, ast.Pow) and abs(evaluate(node.right)) > 10:
                raise ValueError("Exponent is too large.")
            result = _OPERATORS[type(node.op)](
                evaluate(node.left), evaluate(node.right)
            )
            if isinstance(result, (int, float)):
                if isinstance(result, float) and not math.isfinite(result):
                    raise ValueError("Result is not finite.")
                if abs(result) > 1e100:
                    raise ValueError("Result is too large.")
            return result
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPERATORS:
            return _OPERATORS[type(node.op)](evaluate(node.operand))
        raise ValueError("Only basic arithmetic is supported.")

    return evaluate(tree)


def click(value):
    entry.insert(tk.END, value)


def clear():
    entry.delete(0, tk.END)


def calculate():
    expression = entry.get().strip()
    try:
        if not expression:
            raise ValueError("Enter an expression.")
        result = safe_calculate(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except (SyntaxError, ValueError, ZeroDivisionError, OverflowError):
        entry.delete(0, tk.END)
        entry.insert(0, "Error")



def main():
    global entry
    root = tk.Tk()
    root.title("Calculator")
    root.geometry("300x400")
    root.resizable(False, False)
    
    entry = tk.Entry(root, font=("Arial", 20), justify="right")
    entry.pack(fill="x", padx=10, pady=10)
    
    buttons = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"],
    ]
    
    for row in buttons:
        frame = tk.Frame(root)
        frame.pack(expand=True, fill="both")
        for btn in row:
            if btn == "=":
                command = calculate
            else:
                command = lambda value=btn: click(value)
            tk.Button(
                frame, text=btn, font=("Arial", 18), command=command
            ).pack(side="left", expand=True, fill="both")
    
    tk.Button(
        root, text="C", font=("Arial", 18), bg="red", fg="white", command=clear
    ).pack(fill="x", padx=10, pady=10)
    
    root.mainloop()


if __name__ == "__main__":
    main()
