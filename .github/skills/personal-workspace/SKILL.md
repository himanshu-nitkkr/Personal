# Personal Workspace Organizer

## Description
Organizes the multi-project personal workspace (`c:\Users\himbhatia\Personal`) across three project areas: **ProjectZ** (Manufacturing), **Trading**, and **General**. Invoked when the user asks to organize, clean up, or restructure their personal workspace.

## Git Repository
- Remote: `https://github.com/himbhatia_microsoft/Personal.git`
- Branch: `main`

## Trigger phrases & shortcuts

| User says | Action |
|-----------|--------|
| **"pull"** | `git pull origin main` — fetch latest from GitHub |
| **"push"** | Distill current conversation → save doc → stage, commit, push (see Push Workflow below) |
| **"organize"** | Run the full organize workflow (scan → classify → recommend → approve → execute) |
| "clean up my workspace" | Same as "organize" |
| "where should I put this file?" | Classify and suggest location |

## Workspace Structure Convention

```
Personal/
├── .venv/                        # Python env — root level, never moved
├── .github/skills/               # Skills (this file)
├── projectz/                     # Manufacturing brainstorming & research
│   ├── scripts/                  # Python scripts
│   ├── data/                     # Input data (Excel, CSV, raw)
│   └── docs/                     # Generated/reference documents (Word, PDF)
├── trading/                      # Trading problems & analysis
│   ├── scripts/
│   ├── data/
│   └── docs/
├── general/                      # Miscellaneous / personal (diet, health, etc.)
│   ├── scripts/
│   ├── data/
│   └── docs/
└── README.md                     # Living index of projects
```

## Project Classification Rules

| Project | Keywords / Patterns | Examples |
|---------|-------------------|----------|
| **projectz** | manufacturing, factory, india, production, WTP, supply chain, Problems-Projectz | `gen_consolidated.py`, `indian_manufacturing_problems.docx` |
| **trading** | trading, stock, options, market, portfolio, backtest, strategy, hedge | *(none yet)* |
| **general** | diet, health, fitness, personal, anything not matching above | `create_diet_plan.py`, `Diabetic_Diet_Plan.docx` |

## Workflow (when invoked)

### Step 1: Scan
- List ALL files recursively under `Personal/`, excluding `.venv/`, `.github/`, `__pycache__/`, and temp files (`~$*`).
- Read repo memory (`/memories/repo/personal-workspace.md`) for current known state.

### Step 2: Classify
- For each file NOT already in a project subfolder:
  - Match filename and first 20 lines of content against classification keywords.
  - Assign to `projectz`, `trading`, or `general`.
  - Determine subfolder: `.py` → `scripts/`, `.xlsx`/`.csv` → `data/`, `.docx`/`.pdf` → `docs/`.

### Step 3: Recommend
- Present a markdown table to the user:

  | File | Current Location | Suggested Location | Reason |
  |------|-----------------|-------------------|--------|

- If all files are already organized, say "Workspace is clean — no moves needed."

### Step 4: Ask Approval
- Wait for explicit "yes" / "approved" / user edits before moving anything.
- If user modifies a suggestion, respect their override.

### Step 5: Execute
- Move files using terminal `Move-Item` commands.
- After moving scripts, scan for hardcoded relative paths (e.g., file reads like `"Problems-Projectz.xlsx"`) and update them.
- Update repo memory with the new state.
- Update `README.md` with current file inventory.

### Step 6: Confirm
- Show final state as a tree view.
- Note any paths updated inside scripts.

## Push Workflow

When user says **"push"**, execute these steps in order:

### Step 1: Ask about Distill
- Ask the user: "Want me to distill this conversation before pushing?"
- Wait for explicit **yes** or **no**.
- If **no**, skip to Step 3.
- If **yes**, proceed to Step 2.

### Step 2: Distill
- Review the current conversation.
- Identify the **project** the conversation belongs to (projectz, trading, or general) using classification keywords.
- Create a polished markdown summary in `<project>/docs/` with the naming convention:
  `<Topic_Snake_Case>_<YYYY-MM-DD>.md`
  Example: `projectz/docs/Working_Capital_Business_Ideas_2026-05-02.md`
- The distilled doc must include:
  - **Title** and date
  - **Problem/Context** — concise summary of what was discussed
  - **Key Findings** — bullet points or table of main insights
  - **Decisions Made** — what was decided, if anything
  - **Open Questions** — unresolved items to pick up later
  - **Next Steps** — concrete actions
- Do NOT dump the raw conversation. Synthesize and distill.
- If the conversation was trivial (e.g., just a quick question with a one-line answer), skip distill and go straight to Step 2.

### Step 3: Commit & Push
- `git add -A`
- `git commit -m "<auto-summary of changes>"` — include the distilled doc name in the commit message
- `git push origin main`

### Step 4: Confirm
- Show what was distilled and pushed.

## Important Rules
- **NEVER move `.venv/`** or `.github/`.
- **NEVER delete files** — only move them.
- **Always ask before executing** — never auto-move.
- **Preserve git history context** — if `.git/` exists, suggest `git mv` instead.
- When creating new files for any project, place them directly in the correct subfolder — don't dump at root.
- If a new project area is needed (beyond projectz/trading/general), propose adding it and update this skill + repo memory.
