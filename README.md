# Agentic Dev Starter

A small, beginner-friendly starter kit for **agentic development**: writing code with AI agents, and building your own agents in Python. Everything here runs on **free tiers**, starting with Google Gemini. No credit card needed to begin.

**Leia em português: [README.pt-BR.md](README.pt-BR.md)**

## What you will do

1. Get a free Google Gemini API key (about 2 minutes).
2. Set up Python and keep your key out of git.
3. Run `hello_gemini.py`: your first call to Gemini.
4. Run `mini_agent.py`: a tiny agent that uses tools, so you can see how agents work.
5. Start agentic coding with free tools such as Gemini CLI, OpenCode, Aider, Cline or GitHub Copilot Free.
6. Use the cheat sheet to find more free token sources.

You need a computer (Windows, macOS or Linux), a Google account, and about 30 minutes.

---

## 1. Get a free Google Gemini API key

1. Open [Google AI Studio: API keys](https://aistudio.google.com/apikey) and sign in with your Google account.
2. Accept the terms if asked. AI Studio creates a project and an API key for new users automatically.
3. If you don't see a key, click **Create API key**.
4. Copy the key and keep it somewhere safe, like a password. You'll paste it into a `.env` file in step 2.

The free tier gives you free input and output tokens on several models, with daily and per-minute limits. You can see your own limits in AI Studio. Don't turn on billing unless you decide to pay. Details: [pricing](https://aistudio.google.com/docs/pricing) and [rate limits](https://aistudio.google.com/docs/rate-limits).

> On the free tier, Google may use your prompts to improve its products. Don't paste passwords, private documents or other people's personal data into free-tier prompts.

## 2. Set up Python

Install these first if you don't have them:

- **Python 3.11 or newer**: [python.org/downloads](https://www.python.org/downloads/). On Windows, tick "Add python.exe to PATH" in the installer.
- **Git**: [git-scm.com/downloads](https://git-scm.com/downloads).
- A code editor such as [VS Code](https://code.visualstudio.com/) (optional, but helpful).

Then download this repository and install the dependencies.

**macOS / Linux**

```bash
git clone https://github.com/m3au/agentic-dev-starter.git
cd agentic-dev-starter
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/m3au/agentic-dev-starter.git
cd agentic-dev-starter
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Now open `.env` in your editor and replace `your-key-here` with your Gemini API key:

```
GEMINI_API_KEY=paste-your-key-here
```

**Keep your key out of git.** The `.env` file is listed in `.gitignore`, so git ignores it. Never paste your key into code, screenshots or chats. If a key leaks, delete it in AI Studio and create a new one.

## 3. Run your first Gemini call

```bash
python hello_gemini.py
python hello_gemini.py "Explain what an API is, in two sentences."
```

The script reads your key from `.env`, sends your prompt to the free model `gemini-helium`, and prints the answer. To try another free-tier model, set `GEMINI_MODEL` in `.env`, for example `GEMINI_MODEL=gemini-3.8-flash`.

## 4. Run a tiny agent

```bash
python mini_agent.py
```

Try tasks like:

- `Create hello.txt that says hi to the world.`
- `What files are there? What is inside hello.txt?`
- `Make a file called today.txt with the current date and time.`

The agent can list, read and write files, but only inside a `workspace/` folder, and it asks you before overwriting a file.

What happens inside is the core of every agent:

1. Your task and the list of tools go to the model.
2. The model replies with a request to call a tool, for example `write_file(...)`.
3. Your Python code runs that function and sends the result back.
4. The loop repeats until the model answers with plain text.

The script prints every tool call, so you can watch the loop. Read [`mini_agent.py`](mini_agent.py): it's short and commented.

## 5. Start agentic coding with free tiers

Agentic coding tools read your project, edit files and run commands for you, asking before risky steps. Pick one:

### Gemini CLI (free with your Google account)

Google's open-source coding agent for the terminal. Signed in with a personal Google account, it includes up to 1,000 model requests per day for free ([quotas](https://geminicli.com/docs/resources/quota-and-pricing/)).

1. Install [Node.js 20 or newer](https://nodejs.org/).
2. Install and start it:

```bash
npm install -g @google/gemini-cli
cd agentic-dev-starter
gemini
```

3. Choose **Login with Google** and sign in with your personal Google account.

More: [installation guide](https://geminicli.com/docs/get-started/installation/) and [source code](https://github.com/google-gemini/gemini-cli).

### OpenCode (open source, with free models)

An open-source coding agent for the terminal, desktop or web. It offers several models that are free for a limited time ([models](https://opencode.ai/docs/console/models/)).

```bash
curl -fsSL https://opencode.ai/v2/install | bash    # macOS / Linux
npm install -g @opencode/cli                        # or via npm
opencode
```

Then pick a model marked "Free". Some free models may keep or use your prompts to improve the model, so check the privacy notes on that page. Install options: [opencode.ai/docs](https://opencode.ai/docs/).

### Aider (open source, bring your Gemini key)

A terminal pair-programmer that edits files in a git repository.

```bash
python -m pip install aider-install
aider-install
cd agentic-dev-starter
aider --model gemini/gemini-helium
```

Aider reads `GEMINI_API_KEY` from your environment or `.env`. See [Aider + Gemini](https://aider.chat/docs/llms/gemini.html) and [install guide](https://aider.chat/docs/install.html).

### Cline (VS Code extension, bring your own key)

An agent inside VS Code. Install the **Cline** extension, open its settings, choose Google Gemini as the provider and paste your Gemini API key. See [installing Cline](https://docs.cline.bot/getting-started/installing-cline).

### GitHub Copilot Free (inside your editor)

GitHub's free plan includes a monthly allowance of AI credits and up to 2,000 code completions per month, with automatic model selection ([plans](https://docs.github.com/en/copilot/get-started/plans)). Enable it on your GitHub account ([Copilot plans](https://github.com/features/copilot/plans)), then install the GitHub Copilot extension in VS Code.

## 6. Free token sources cheat sheet

Checked on 25 December 2026. Free tiers change often, so check each provider's page for current limits.

| Provider | What's free | Sign up | Best for |
| --- | --- | --- | --- |
| **Google AI Studio (Gemini API)** | Free input and output tokens on models such as `gemini-helium`, `gemini-3.8-flash` and `gemini-3.5-flash-lite`, within rate limits | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | Your first API calls and Python agents (this repo) |
| **Gemini CLI** | Up to 1,000 requests/day with a personal Google account, or 250/day with a free Gemini API key | [geminicli.com](https://geminicli.com/docs/resources/quota-and-pricing/) | Agentic coding in the terminal |
| **OpenCode** | Several models free for a limited time, inside OpenCode | [opencode.ai](https://opencode.ai/docs/console/models/) | Trying different open models for coding |
| **GitHub Copilot Free** | Monthly AI credit allowance, up to 2,000 completions/month | [github.com/features/copilot/plans](https://github.com/features/copilot/plans) | AI help inside VS Code |
| **Groq** | Free tier with rate limits, very fast open models | [console.groq.com/keys](https://console.groq.com/keys) | Fast responses, experimenting with open models |
| **OpenRouter** | Models with IDs ending in `:free`: 50 requests/day and 20/minute without purchased credits | [openrouter.ai](https://openrouter.ai/models?q=free) | One key for many models |
| **Cloudflare Workers AI** | 10,000 Neurons per day | [developers.cloudflare.com](https://developers.cloudflare.com/workers-ai/platform/pricing/) | Small open models through an API |
| **Mistral Free plan** | Limited free access to Vibe, including Vibe for code in the terminal | [mistral.ai/pricing](https://mistral.ai/pricing/) | Another free coding assistant to compare |

Notes:

- **GitHub Models** was retired on 30 July 2026, so older tutorials that mention it no longer work.
- **Cerebras** currently offers a $5 trial credit that expires after 30 days and asks for a payment method, not a permanent free tier.

## Troubleshooting

- `GEMINI_API_KEY is not set`: make sure `.env` is in the same folder as the script and contains your key.
- `401 UNAUTHENTICATED` right after creating a key: new keys can take about a minute to activate. Wait and retry.
- `429 RESOURCE_EXHAUSTED`: you hit a free-tier rate limit. Wait a minute (daily limits reset at midnight Pacific time), or switch `GEMINI_MODEL` to another free model.
- `python` not found on Windows: try `py` instead.
- Model not found: the model name may have changed. Check the [models list](https://aistudio.google.com/docs/models) and set `GEMINI_MODEL`.

## Next steps

- Add your own tool to `mini_agent.py`, for example a calculator or a word counter.
- Ask Gemini CLI or OpenCode to explain this repository to you, then ask it to add a feature.
- Learn how git works so you can undo changes an agent makes: [Git basics](https://docs.github.com/en/get-started/git-basics/set-up-git).

## License

[MIT](LICENSE)
