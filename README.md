
# Agentic Coding in VS Code with UniStra's AI API (Cline)

A practical setup guide for University of Strasbourg (UniStra) colleagues who want to use an agentic coding assistant inside VS Code (similar to Claude Code or others) backed by UniStra's sovereign OpenAI-compatible API (`portail.ia.unistra.fr`).

> **Eligibility note:** API access is reserved for university staff accounts (or approved exceptions).

---

## 1. Prerequisites

- **VS Code** installed on your machine.
- **UniStra SSO account** with API access to [`https://conversation.ia.unistra.fr`](https://conversation.ia.unistra.fr).
- **Git** (strongly recommended for safe checkpoints before letting an agent edit files).

---

## 2. Get Your UniStra API Key

1. Go to [`https://conversation.ia.unistra.fr`](https://conversation.ia.unistra.fr) and sign in with your UniStra credentials.
2. Open **Profile (your name, lower left) > Settings > Account > API keys**.
3. Generate or copy your **API key**.

> **Security:** NEVER share/post your API key.

---

## 3. Install & Configure Cline in VS Code

1. Open VS Code and open **Extensions** (`Ctrl+Shift+X` on Windows/Linux, `Cmd+Shift+X` on macOS).
2. Search for **Cline** (by Cline) and click **Install**.
3. Create and open a project folder that Cline can access:
   - Create a dedicated folder on disk (e.g., `mkdir my-project` in your terminal, or create a new folder from the file dialog).
   - In VS Code, click **File > Open Folder...** and select that folder.
   - When prompted *"Do you trust the authors of the files in this folder?"*, click **Yes, I trust the authors** (avoid placing code inside restricted, read-only, or unmounted paths where Cline cannot write).
4. Click the **Cline** icon in the left sidebar and open **Settings** (gear icon).
5. Configure the provider with these exact values:
   - **API Provider:** `OpenAI Compatible`
   - **Base URL:** `https://conversation.ia.unistra.fr/api`
   - **API Key:** paste your UniStra token
   - **Model ID:** `coder` (see also [Which Model ID Should You Use?](#4-which-model-id-should-you-use))
6. Click **Done** to save.

### If Cline "disappears" when opening a new folder

It's still installed, just not visible. Likely, because the new folder is not yet trusted.

- Check the bottom-left status bar for **Restricted Mode** and click **Trust** for your folder.

---

## 4. Which Model ID Should You Use?

Use **`coder` (`Coder : Qwen 4`)** as your default Model ID in Cline.

| Model ID | Display Name | Size / Notes | Input / Output Limit | Recommended Role |
| :--- | :--- | :--- | :--- | :--- |
| `coder` | Coder : Qwen 4 | 35B A3B FP8, vision & reasoning | 224k / 32k | **Primary pick** for edits, diffs, and shell loops |
| `qwen3` | Unistra : Qwen 3.8 | 27B NVFP4, vision & reasoning | 224k / 32k | Backup if `coder` is congested or over-edits |
| `gemma` | Unistra : Gemma 4 | 31B NVFP4, vision & reasoning | 224k / 32k | Good secondary option for planning/review |
| `mistral-small` | Unistra : Mistral Small 4 | 119B, vision | 96k / 32k | Smaller context ceiling for multi-file loops |

**Models to skip in Cline:**

- **MCP/preset wrappers** (e.g., `documentation-unistra`, `recherche-acadmique-openalex`, `recherche-datagouv`, `rechercher-sur-legifrance`, `assistant-notion`, `eu-funding-tenders-portal`, `qcm-moodle-generator-aiken`, `talk-trainer`, `assistant-biodiversit`): chat presets wired to external MCP tools rather than clean coding backends.
- **`ministral`** (`Ministral-3-3B-Instruct-2512`): hidden model with only **24k input / 8k output** tokens.

> **Practical expectation:** coder (Qwen 4 35B A3B) is fast, free through UniStra, and keeps your code on university servers, so it's great for everyday work. Just don't expect frontier-model performance on big/multi-file projects. Give it small tasks (1–3 files at a time), start a fresh task for each new feature, and double-check the changes before keeping them.

---

## 5. Git Safety Setup (Do This First)

Before running Cline in **Act** mode (there is also a **Plan** mode), create a clean checkpoint so you can undo anything in one step:

```bash
git init
git add .
git commit -m "Baseline before Cline edits"
git checkout -b cline/my-feature
```

---

## 6. Project Rules File (.clinerules/01-agentic-coding.md)

Save workspace-level instructions in `.clinerules/01-agentic-coding.md` (similar to CLAUDE.md; Cline also detects AGENTS.md at the repo root). Keep it short so it does not eat context tokens on every turn, and make sure it is toggled ON in Cline's Rules panel.

**Template:**

Create `.clinerules/01-agentic-coding.md` with the following content:

```markdown
# Agentic Coding Rules

- Plan before editing multi-file changes; keep edits scoped to the requested task.
- Prefer small, verifiable diffs over full rewrites; do not rename public APIs unless asked.
- Run real checks after edits (tests, linter, type checker) and report exact commands and results.
- If a command fails twice with the same error, stop and summarize hypotheses instead of looping.
- Follow existing repo conventions, never hardcode secrets, and flag assumptions or edge cases.
```

**Why these rules are in the file:**

- **Plan first & small diffs:** Stops coder from touching unrelated files or refactoring things you did not ask for.
- **Run real checks:** Agents can sound confident even when code fails; listing real commands forces verification.
- **Stop on repeated errors:** Prevents retry loops that burn context and time.
- **Conventions & no hardcoded secrets:** Keeps code consistent and lowers the risk of leaking tokens or credentials.
- **Flag assumptions & edge cases:** Shows where to double-check before merging.

---

## 7. Auto-Approve Settings

Cline lets you auto-approve actions from the bar above Run Command / Reject:

- Enable Read files and Edit files only if you are comfortable reviewing diffs in Git afterward.
- Enable Execute commands only after you have a clean Git commit or branch checkpoint.
- **Note:** Changing auto-approve settings applies to subsequent actions, not a command that is already pending.
