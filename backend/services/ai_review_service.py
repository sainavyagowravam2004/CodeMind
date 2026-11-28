
import os
import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Check your root .env file."
    )

# Set Gemini request timeout to 30 seconds
client = genai.Client(
    api_key=API_KEY,
    http_options=types.HttpOptions(
        timeout=30000
    )
)

MODEL_NAME = "gemini-3.8-flash"


def review_code(code: str) -> str:
    """Review Python code using Gemini AI."""

    if not code or not code.strip():
        raise ValueError("Please provide code to review.")

    prompt = f"""
You are an experienced software engineer reviewing code.

Analyze the code and provide:

1. A short explanation of what the code does.
2. Potential bugs and edge cases.
3. Code quality and readability improvements.
4. Security concerns, if any.
5. An improved version when useful.

Be specific. Distinguish confirmed problems from possible risks.

Code to review:
```text
{code}
```
"""

    try:
        interaction = client.interactions.create(
            model=MODEL_NAME,
            input=prompt
        )

        result = interaction.output_text

        if not result:
            raise RuntimeError("Gemini returned an empty response.")

        return result

    except Exception as error:
        logging.exception("Gemini AI review failed")

        raise RuntimeError(
            "Gemini AI review failed or timed out. "
            "Please check your internet connection and try again."
        ) from error
