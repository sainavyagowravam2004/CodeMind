
import httpx


def fetch_github_file(owner: str, repo: str, path: str) -> str:
    """Fetch a public file from a GitHub repository."""

    url = (
        f"https://raw.githubusercontent.com/"
        f"{owner}/{repo}/HEAD/{path}"
    )

    response = httpx.get(url, timeout=15.0, follow_redirects=True)
    response.raise_for_status()

    return response.text
