import math
from typing import Annotated

def calculate_expression(
    expression: Annotated[str, "A mathematical expression to evaluate."]
) -> str:
    """Evaluate a mathematical expression using python's eval()."""
    try:
        # Warning: eval is dangerous in production, but okay for a trusted local demo
        allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
        result = eval(expression, {"__builtins__": None}, allowed_names)
        return f"Result: {result}"
    except Exception as e:
        return f"Error evaluating expression: {e}"

def search_text_in_file(
    filepath: Annotated[str, "The path to the file to search in"],
    keyword: Annotated[str, "The keyword to search for"]
) -> str:
    """Search for a keyword in a given text file and return the matching lines."""
    try:
        results = []
        with open(filepath, 'r', encoding='utf-8') as f:
            for i, line in enumerate(f):
                if keyword.lower() in line.lower():
                    results.append(f"Line {i+1}: {line.strip()}")
        
        if not results:
            return f"Keyword '{keyword}' not found in {filepath}."
        return "\n".join(results)
    except Exception as e:
        return f"Error reading file {filepath}: {e}"

# Add your custom tools here, for example: query_database(), search_google() etc.
