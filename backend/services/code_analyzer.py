
import ast


def analyze_python_code(code: str) -> dict:
    """Perform basic static analysis of Python source code."""

    try:
        tree = ast.parse(code)
    except SyntaxError as error:
        return {
            "valid_syntax": False,
            "issues": [
                {
                    "line": error.lineno,
                    "message": error.msg
                }
            ]
        }

    functions = []
    classes = []
    issues = []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.append(node.name)

            if ast.get_docstring(node) is None:
                issues.append({
                    "line": node.lineno,
                    "message": f"Function '{node.name}' has no docstring"
                })

        elif isinstance(node, ast.ClassDef):
            classes.append(node.name)

            if ast.get_docstring(node) is None:
                issues.append({
                    "line": node.lineno,
                    "message": f"Class '{node.name}' has no docstring"
                })

    return {
        "valid_syntax": True,
        "functions": functions,
        "classes": classes,
        "issues": issues,
        "issue_count": len(issues)
    }
