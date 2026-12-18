# Agentic coding in VS Code with the UniStra AI API

This guide is intended for everyone who wants to start **agentic coding** with free models provided by the University of Strasbourg (UniStra). An AI agent works inside your code editor (here I am using VS Code). It can read your files, write code and run commands for you. You describe what you want in plain words. The agent does the work.

Here I used **Cline** which is a free extension for VS Code, and is essentially the bridge between the chosen model and the code editor. It works a bit like Claude Code and other coding agents.

Cline can use different AI models of UniStra. These models run on university servers ([portail.ia.unistra.fr](https://portail.ia.unistra.fr)). Your code stays at the university and it's all free.

> [!NOTE]
> API access is for university staff accounts. Some approved exceptions might exist.

## Contents

1. [What you need](#1-what-you-need)
2. [Get your UniStra API key](#2-get-your-unistra-api-key)
3. [Install and set up Cline](#3-install-and-set-up-cline)
4. [Choose a model](#4-choose-a-model)
5. [Protect your work with Git](#5-protect-your-work-with-git)
6. [Give Cline some rules](#6-give-cline-some-rules)
7. [Let Cline act without asking](#7-let-cline-act-without-asking)
8. [Example project built by the agent](#8-example-project-built-by-the-agent)

## 1. What you need

* **VS Code** installed on your computer.
* A **UniStra account** with API access to https://conversation.ia.unistra.fr
* **Git**. This is strongly recommended. Git saves a copy of your project before the agent changes anything. If you do not like the changes, you can undo them in one step.

## 2. Get your UniStra API key

An API key is like a password for programs. Cline needs it to talk to the UniStra models.

1. Go to https://conversation.ia.unistra.fr and log in with your UniStra account.
2. Click your name in the lower left corner.
3. Open **Settings** > **Account** > **API keys**.
4. Create a new key or copy your existing key.

> [!WARNING]
> Keep your API key secret. Never share it. Never post it online. Never write it into your code.

## 3. Install and set up Cline

### Install the extension

1. Open VS Code.
2. Open the Extensions panel. Press `Ctrl+Shift+X` on Windows and Linux. Press `Cmd+Shift+X` on macOS.
3. Search for **Cline** (published by Cline).
4. Click **Install**.

### Open a project folder

Cline can only work inside the folder that is open in VS Code.

1. Create a new empty folder. You can use the file explorer or type `mkdir my-project` in a terminal.
2. In VS Code, click **File** > **Open Folder...** and choose your folder.
3. VS Code asks: *"Do you trust the authors of the files in this folder?"* Click **Yes, I trust the authors**.

> [!TIP]
> Put your folder in a normal place on your computer, for example in your Documents. Cline cannot write in protected folders, read only folders or disconnected network drives.

### Connect Cline to UniStra

1. Click the **Cline icon** in the left sidebar.
   <img width="52" height="55" alt="image" src="https://github.com/user-attachments/assets/51e72bc2-28c3-4c2a-b72d-4e6add408a03" />
3. Click the **gear icon** to open the settings.
4. Enter these values exactly:

   | Setting | Value |
   |---|---|
   | API Provider | `OpenAI Compatible` |
   | Base URL | `https://conversation.ia.unistra.fr/api` |
   | API Key | your UniStra API key |
   | Model ID | `coder` |

<img width="1103" height="447" alt="image" src="https://github.com/user-attachments/assets/20cac9f3-9a52-4d16-b819-d42a8e9e3c04" />
5. Click **Done** to save.

### Cline is gone after opening a new folder?

Don't worry. Cline is still installed. You just cannot see it. The new folder is probably not trusted yet.

Look at the status bar in the bottom left corner. If you see **Restricted Mode**, click it and trust your folder.

## 4. Choose a model

Use **`coder`** as your default model. It is the best choice for most coding work. All available models can be found here: https://conversation.ia.unistra.fr/api/models

| Model ID | Name | Size and features | Input / Output limit | When to use it |
|---|---|---|---|---|
| `coder` | Coder : Qwen 4 | 35B A3B FP8, vision and reasoning | 224k / 32k | **Your first choice.** Editing code and running commands. |
| `qwen3` | Unistra : Qwen 3.8 | 27B NVFP4, vision and reasoning | 224k / 32k | Backup when `coder` is busy or changes too much. |
| `gemma` | Unistra : Gemma 4 | 31B NVFP4, vision and reasoning | 224k / 32k | Good for planning and reviewing code. |
| `mistral-small` | Unistra : Mistral Small 4 | 119B, vision | 96k / 32k | Has less room for long tasks with many files. |

### Models to avoid in Cline

* **Preset assistants.** Examples are `documentation-unistra`, `recherche-acadmique-openalex`, `recherche-datagouv`, `rechercher-sur-legifrance`, `assistant-notion`, `eu-funding-tenders-portal`, `qcm-moodle-generator-aiken`, `talk-trainer` and `assistant-biodiversit`. These are chat assistants connected to outside tools. They are not made for coding.
* **`ministral`** (Ministral 3 3B). This model is very small. It only accepts 24k input and 8k output tokens.

### What to expect

`coder` is fast and free. Your code stays on university servers. It is great for everyday work.

But it is not as strong as the best commercial models. Large projects with many files can be hard for it. Follow these tips:

* Give it small tasks. Work on 1 to 3 files at a time.
* Start a new task in Cline for each new feature.
* Always check the changes before you keep them.

## 5. Protect your work with Git

**Do this before anything else.**

Cline has two modes:

* **Plan mode.** Cline thinks and suggests a plan. It does not change anything.
* **Act mode.** Cline changes files and runs commands.

Before you use Act mode, save a clean copy of your project with Git. Then you can always go back.

Open a terminal in VS Code (**Terminal** > **New Terminal**) and run:

```bash
git init
git add .
git commit -m "Baseline before Cline edits"
git checkout -b cline/my-feature
```

What these commands do:

1. `git init` turns your folder into a Git project.
2. `git add .` and `git commit` save the current state of all files.
3. `git checkout -b` creates a separate branch. Cline works there. Your saved copy stays safe.

> [!TIP]
> Is your folder still empty? Then use `git commit --allow-empty -m "Baseline before Cline edits"` instead.
>
> Using Git for the first time? Git first asks for your name and email. Run `git config --global user.name "Your Name"` and `git config --global user.email "you@unistra.fr"`.

## 6. Give Cline some rules

You can give Cline rules that it follows in every task. This works like the `CLAUDE.md` file in Claude Code. Cline also reads an `AGENTS.md` file if you put one in your main folder.

Create a file named `.clinerules/01-agentic-coding.md` in your project and paste this text:

```markdown
# Agentic Coding Rules

* Make a plan before you change several files. Only change what the task needs.
* Make small changes that are easy to check. Do not rewrite whole files. Do not rename public functions unless I ask.
* After each change, run real checks such as tests, linter or type checker. Show me the exact commands and results.
* If a command fails twice with the same error, stop. Explain what you think the problem is instead of trying again.
* Follow the style of the existing code. Never write passwords or keys into the code. Tell me about your assumptions and special cases.
```

Keep this file short. Cline reads it in every step, and a long file uses up space for your actual work.

Check that the file is switched **on** in Cline's **Rules** panel (click the small balance/scale icon below the prompt window). For me this was the case, but please check.

<img width="1112" height="358" alt="image" src="https://github.com/user-attachments/assets/c62e2109-51dd-4c3b-b1c1-2db87d4a9fbd" />

## 7. Let Cline act without asking everytime (while still respecting rules)

By default, Cline asks you before each action. I personally found this a bit cumbersome and you can allow some actions without asking. Look for the options in the bar above the **Run Command** and **Reject** buttons.

<img width="1105" height="355" alt="image" src="https://github.com/user-attachments/assets/e30e1e8d-cb06-47c3-ae1a-8b166f75f929" />

* **Read files** and **Edit files**: turn these on only if you will check the changes in Git afterwards.
* **Execute commands**: turn this on only after you saved your project with Git (see section 5).

> [!NOTE]
> A new setting only applies to the next actions. It does not apply to a command that is already waiting for your answer.

## 8. Example project built by the agent

This example shows what an agent can do with very little input.

**I did not write any code.** I only wrote a text file named `ProjectIdeas.txt` that contains just one single sentence, and then asked Cline to build it. I first used it **Plan** mode (using a prompt like this "Read `ProjectIdeas.txt` and execute the idea") and only once I was happy with the plan, I switched to **Act** mode.

**Cline did all the rest by itself.** It read the text file, then it planned the project, chose a data source (it might not be the best choice, but it's just an example), and wrote the Python scripts. It also created the list of needed packages and installed them. Next, it downloaded real data from the internet and ran the scripts and made the chart. We only approved its actions and checked the result.

### The project idea

This is the full content of `ProjectIdeas.txt`:

```text
Create a python seaborn scatter plot of scientific publication per year in France and Germany, each country should be a different hue.
```

That is all. The file does not say where the data comes from and it does not say how to count publications or which years to show. Cline made these choices on its own (again, maybe not the best choice). It picked the free OpenAlex database, decided how to count, and chose 1990 as the start year.

### What Cline built

Cline created this project structure:

```text
my-project/
├── ProjectIdeas.txt          <- the only file I wrote
├── requirements.txt          <- list of Python packages
├── fetch_data.py             <- downloads the data
├── plot_publications.py      <- draws the chart
├── data/
│   └── publications_france_germany.csv
└── output/
    └── publications_france_germany.png
```

**`fetch_data.py` gets the data.**

* It asks the free [OpenAlex](https://openalex.org/) database how many scientific works were published each year. It counts works with at least one author from France (`fr`) or Germany (`de`).
* It saves the results in `data/publications_france_germany.csv`.
* The file has three columns: `year`, `country` and `publications`.

**`plot_publications.py` draws the chart.**

* It reads the CSV file.
* It uses Pandas, Matplotlib and Seaborn to draw a scatter plot.
* Each country gets its own color and marker shape.
* It saves the chart as `output/publications_france_germany.png`.

This is the resulting chart:

<img width="1062" height="613" alt="image" src="https://github.com/user-attachments/assets/cde9608a-9016-4ca2-9b38-f46e90f62b01" />

### Reproduce this project yourself

You can repeat this experiment in about 15 minutes. You do not need to know Python.

**Step 1. Prepare a folder.**

Create a new empty folder and open it in VS Code (see section 3). Then save a first Git copy (see section 5).

**Step 2. Write the project idea.**

Create a file named `ProjectIdeas.txt` in your folder. Paste the same sentence we used:

```text
Create a python seaborn scatter plot of scientific publication per year in France and Germany, each country should be a different hue.
```

You can also add more details. For example, you can name the data source or the years you want. But as always with LLMs: The more precise your text, the closer the result will be to what you have in mind.

**Step 3. Check Cline.**

Make sure Cline is connected to UniStra and uses the `coder` model (see sections 3 and 4).

**Step 4. Ask Cline to build it.**

Start a new task in Cline. Choose **Plan** mode first. Paste for example this message:

```text
Read ProjectIdeas.txt and build this project in Python.
Create a virtual environment in .venv and a requirements.txt file.
Install the packages, run the scripts and check that the chart is created.
Tell me which commands you ran.
```

Read the plan that Cline suggests. If it looks good, switch to **Act** mode.

**Step 5. Watch and approve.**

Cline now creates files and runs commands. It asks you before each action. Read what it wants to do and click **Approve**. If you see an error, let Cline try to fix it. You can also copy the error message into the chat and ask Cline to fix it.

**Step 6. Check the result.**

Open `output/publications_france_germany.png`. You should see the chart with France and Germany. Also open the CSV file in `data` and look at the numbers.

Your code will probably look a bit different from mine. That is normal since LLM tend not to write exactly the same code every time.

**Step 7. Save your work.**

If you like the result, save it with Git:

```bash
git add .
git commit -m "Publications chart built by Cline"
```

### Run the scripts again by hand

You can run the finished scripts yourself at any time.

**On Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe fetch_data.py --start-year 1990 --end-year 2026
.venv\Scripts\python.exe plot_publications.py
```

**On macOS and Linux:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python fetch_data.py --start-year 1990 --end-year 2026
.venv/bin/python plot_publications.py
```

You only need the first two lines once. They create the virtual environment and install the packages.

Optional: set your email for faster OpenAlex access before you run `fetch_data.py`.

```powershell
# Windows (PowerShell)
$env:OPENALEX_EMAIL = "you@unistra.fr"
```

```bash
# macOS and Linux
export OPENALEX_EMAIL="you@unistra.fr"
```

This is just a small example and you can use the same approach for bigger scientific work (multi-step data cleaning, statistics, machine learning, reports). But keep in mind: Context is king and this model's ability to read/process context is somewhat limited. But it still works great and your data stays safe.
