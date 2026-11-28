
import ast
import httpx

from backend.services.code_analyzer import analyze_python_code


def analyze_github_repository(owner: str, repo: str) -> dict:
    """Analyze Python files in a public GitHub repository."""

    api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD"

    with httpx.Client(timeout=20.0, follow_redirects=True) as client:
        response = client.get(
            api_url,
            params={"recursive": "1"},
            headers={"Accept": "application/vnd.github+json"},
        )
        response.raise_for_status()
        tree = response.json()

        if tree.get("truncated"):
            raise ValueError(
                "Repository tree is too large; use a smaller repository."
            )

        paths = [
            item["path"]
            for item in tree.get("tree", [])
            if item.get("type") == "blob"
            and item["path"].endswith(".py")
            and item.get("size", 0) <= 100_000
        ][:20]

        files = []
        total_functions = 0
        total_classes = 0
        total_issues = 0

        for path in paths:
            raw_url = (
                f"https://raw.githubusercontent.com/"
                f"{owner}/{repo}/HEAD/{path}"
            )

            file_response = client.get(raw_url)
            if file_response.status_code != 200:
                continue

            code = file_response.text

            try:
                analysis = analyze_python_code(code)
            except (SyntaxError, ValueError):
                continue

            total_functions += len(analysis.get("functions", []))
            total_classes += len(analysis.get("classes", []))
            total_issues += analysis.get("issue_count", 0)

            files.append({
                "path": path,
                "valid_syntax": analysis["valid_syntax"],
                "functions": analysis.get("functions", []),
                "classes": analysis.get("classes", []),
                "issues": analysis.get("issues", []),
                "issue_count": analysis.get("issue_count", 0),
            })

    return {
        "repository": f"{owner}/{repo}",
        "files_analyzed": len(files),
        "total_functions": total_functions,
        "total_classes": total_classes,
        "total_issues": total_issues,
        "files": files,
    }
