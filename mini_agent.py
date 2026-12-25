"""A tiny AI agent: a language model in a loop with tools.

An "agent" is just this loop:
  1. Send the conversation and a list of tools to the model.
  2. If the model asks to call a tool, run that Python function yourself.
  3. Send the tool's result back to the model.
  4. Repeat until the model answers with plain text.

The tools below only work inside the ./workspace folder, and write_file asks
before it overwrites anything, so you can experiment safely.

Run it with:
    python mini_agent.py
    python mini_agent.py "Create notes.txt with a 3-line poem about the ocean."
"""

import datetime
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-helium")
WORKSPACE = Path(__file__).parent / "workspace"
MAX_STEPS = 10  # safety limit so the loop can never run forever


# --------------------------------------------------------------------------
# Tools: ordinary Python functions. The model never runs them itself;
# it only asks us to run them, and we send back the result.
# --------------------------------------------------------------------------

def _safe_path(filename: str) -> Path:
    """Resolve a filename and refuse anything outside the workspace folder."""
    WORKSPACE.mkdir(exist_ok=True)
    path = (WORKSPACE / filename).resolve()
    if path != WORKSPACE.resolve() and WORKSPACE.resolve() not in path.parents:
        raise ValueError(f"'{filename}' is outside the workspace folder.")
    return path


def list_files() -> dict:
    """List the files in the workspace folder."""
    WORKSPACE.mkdir(exist_ok=True)
    files = sorted(p.name for p in WORKSPACE.iterdir() if p.is_file())
    return {"files": files}


def read_file(filename: str) -> dict:
    """Read a text file from the workspace folder.

    Args:
        filename: Name of the file, for example "notes.txt".
    """
    path = _safe_path(filename)
    if not path.is_file():
        return {"error": f"File '{filename}' does not exist."}
    return {"content": path.read_text(encoding="utf-8")}


def write_file(filename: str, content: str) -> dict:
    """Create or overwrite a text file in the workspace folder.

    Args:
        filename: Name of the file, for example "notes.txt".
        content: The full text to write into the file.
    """
    path = _safe_path(filename)
    if path.exists():
        answer = input(f"  ? The agent wants to overwrite '{filename}'. Allow? [y/N] ")
        if answer.strip().lower() != "y":
            return {"error": "The user did not allow overwriting this file."}
    path.write_text(content, encoding="utf-8")
    return {"status": f"Wrote {len(content)} characters to '{filename}'."}


def current_time() -> dict:
    """Get the current local date and time."""
    return {"now": datetime.datetime.now().isoformat(timespec="seconds")}


TOOLS = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
    "current_time": current_time,
}

SYSTEM_PROMPT = (
    "You are a helpful coding assistant that can work with files in a small "
    "workspace folder. Use the tools when they help. When you are done, "
    "answer the user briefly and say which files you changed."
)


# --------------------------------------------------------------------------
# The agent loop
# --------------------------------------------------------------------------

def run_agent(client: genai.Client, task: str) -> str:
    # The conversation history. We resend it on every step so the model
    # remembers what happened before.
    contents: list[types.Content] = [
        types.Content(role="user", parts=[types.Part.from_text(text=task)])
    ]

    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        tools=list(TOOLS.values()),
        # By default the SDK would run Python functions by itself.
        # We turn that off so YOU can see every step of the loop.
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )

    for step in range(1, MAX_STEPS + 1):
        response = client.models.generate_content(
            model=MODEL, contents=contents, config=config
        )

        model_content = response.candidates[0].content
        contents.append(model_content)  # keep the model's turn in the history

        calls = [p.function_call for p in (model_content.parts or []) if p.function_call]
        if not calls:
            return response.text or ""

        # Run each requested tool and collect the results.
        result_parts = []
        for call in calls:
            args = dict(call.args or {})
            print(f"[step {step}] model calls {call.name}({args})")
            tool = TOOLS.get(call.name)
            if tool is None:
                result = {"error": f"Unknown tool '{call.name}'."}
            else:
                try:
                    result = tool(**args)
                except Exception as exc:  # tell the model what went wrong
                    result = {"error": str(exc)}
            print(f"[step {step}] result: {result}")
            result_parts.append(
                types.Part.from_function_response(name=call.name, response=result)
            )

        contents.append(types.Content(role="user", parts=result_parts))

    return "(Stopped: reached the maximum number of steps.)"


def main() -> None:
    if not os.getenv("GEMINI_API_KEY"):
        sys.exit(
            "GEMINI_API_KEY is not set.\n"
            "Copy .env.example to .env and paste your key from "
            "https://aistudio.google.com/apikey"
        )

    client = genai.Client()
    first_task = " ".join(sys.argv[1:])

    print("Mini agent ready. Type a task, or 'quit' to exit.")
    print("Try: List the files.  /  Create hello.txt that says hi.  /  What is in hello.txt?")
    while True:
        if first_task:
            task, first_task = first_task, ""
            print(f"\nYou: {task}")
        else:
            try:
                task = input("\nYou: ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
        if task.lower() in {"quit", "exit", "q"}:
            break
        if not task:
            continue
        print(f"\nAgent: {run_agent(client, task)}")


if __name__ == "__main__":
    main()
