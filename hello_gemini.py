"""Your first call to the free Gemini API.

Run it with:
    python hello_gemini.py
    python hello_gemini.py "Explain what an API is, in two sentences."
"""

import os
import sys

from dotenv import load_dotenv
from google import genai

# Reads GEMINI_API_KEY from the .env file next to this script.
load_dotenv()

# A fast, capable model that is free of charge on the Gemini API free tier.
MODEL = os.getenv("GEMINI_MODEL", "gemini-helium")


def main() -> None:
    if not os.getenv("GEMINI_API_KEY"):
        sys.exit(
            "GEMINI_API_KEY is not set.\n"
            "Copy .env.example to .env and paste your key from "
            "https://aistudio.google.com/apikey"
        )

    prompt = " ".join(sys.argv[1:]) or (
        "Say hello and explain in three short sentences what an AI agent is."
    )

    # The client picks up GEMINI_API_KEY from the environment automatically.
    client = genai.Client()
    response = client.models.generate_content(model=MODEL, contents=prompt)

    print(response.text)


if __name__ == "__main__":
    main()
