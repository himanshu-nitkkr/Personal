# Copilot Instructions — Personal Workspace

## Repo
- Remote: `https://github.com/himbhatia_microsoft/Personal.git` (branch: `main`)

## Shortcuts
- **"pull"** → `git pull origin main`
- **"push"** → ask if user wants to distill current conversation. If yes, create a polished doc in the relevant project's `docs/` folder. Then `git add -A && git commit -m "<auto-summary>" && git push origin main`.
- **"organize"** → invoke the organize skill at `.github/skills/personal-workspace/SKILL.md`

## Projects
| ID | Domain | Status |
|----|--------|--------|
| `projectz/` | Manufacturing problems in India, factory research, WTP analysis | Active |
| `trading/` | Trading strategies, market analysis, backtesting | Scaffolded |
| `general/` | Diet, health, miscellaneous personal | Active |

## Folder Convention
Every project has: `scripts/`, `data/`, `docs/`
- `.py` files → `scripts/`
- `.xlsx`, `.csv` → `data/`
- `.docx`, `.pdf` → `docs/`
- **Never place files at workspace root** — classify into a project first.

## Classification Keywords
- **projectz**: manufacturing, factory, india, production, WTP, supply chain, consolidated
- **trading**: trading, stock, options, market, portfolio, backtest, strategy, hedge
- **general**: diet, health, fitness, personal (fallback)

## Script Dependencies
- `projectz/scripts/gen_consolidated.py` reads from `projectz/data/` and `projectz/docs/`, outputs to `projectz/docs/`
- `projectz/scripts/gen_merged.py` outputs to `projectz/data/`
- `projectz/scripts/read_docs.py` reads from `projectz/docs/`
- `general/scripts/create_diet_plan.py` outputs to `general/docs/`
- All scripts use `os.path` relative to their own directory — do not use absolute paths.
