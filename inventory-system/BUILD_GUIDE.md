# Inventory System — Build Guide (aider-archi workflow)

> **What this is:** the operational playbook for running BUILD_PLAN.md's 30 tasks via aider + Gemini-as-architect + Qwen-as-editor.
> **Use this alongside `BUILD_PLAN.md`** — that file has the task prompts; this file has how to run them.

---

## TL;DR — what each session looks like

```bash
cd /Users/himanshubhatia/personal/TestLocalLLM
source .venv/bin/activate          # if you added the chpwd hook, this is automatic
aider-archi                         # opens aider with Gemini (architect) + Qwen (editor)
```

Inside aider:
1. Open `../inventory-system/BUILD_PLAN.md` in a side window
2. Find the next task → copy the **prompt block** (between the triple backticks under `**Prompt:**`)
3. Paste into aider's `>` prompt
4. Aider's architect (Gemini) thinks → editor (Qwen) produces diffs
5. For each proposed file change, aider asks `Apply edit? (Y)es/(N)o` — review the diff, press `Y` to apply
6. Run the verify command from BUILD_PLAN.md (or use the cheat sheet below) in another terminal
7. If verify passes → next task. If it fails → paste the error back into aider; let it fix.

---

## One-time setup (do this first, before Task 1)

```bash
# Wipe the existing in-progress code (everything except gitignore + requirements.txt)
cd /Users/himanshubhatia/personal/TestLocalLLM
rm -rf app scripts tests
rm -f README.md .aider.chat.history.md .aider.input.history
rm -rf .aider.tags.cache.v4

# Re-create the venv at the new location (the old one was deleted during the move)
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

After this, `TestLocalLLM/` has only:
- `.gitignore`
- `requirements.txt`
- `.venv/` (gitignored)

That's the clean slate to start Task 1 from.

---

## Prerequisites checklist

Before running aider-archi:

- [ ] LM Studio is open and serving Qwen 3 Coder 30B at `http://localhost:1234` (Developer tab → Start Server)
- [ ] You can reach the endpoint: `curl http://127.0.0.1:1234/v1/models` returns JSON
- [ ] `GEMINI_API_KEY` is set in `~/.zshrc` (one-time)
- [ ] You're in `TestLocalLLM/` with venv activated (you'll see `(.venv)` in your prompt)

---

## Aider commands cheat sheet

At any aider `>` prompt:

| Command | What it does |
|---|---|
| `/add <file>` | Add a file to chat — model can now read + edit it |
| `/drop <file>` | Remove from chat (saves tokens) |
| `/ls` | List all project files + which are in chat |
| `/run <cmd>` | Run a shell command; output goes back to the model so it can react |
| `/diff` | Show pending edits |
| `/undo` | Undo last aider commit |
| `/help` | Full command list |
| `/exit` | Quit aider (auto-commits any approved changes) |
| `/model openai/qwen/qwen3-coder-30b` | Switch model (must use `openai/` prefix for LM Studio models) |
| `/chat-mode ask` | Read-only mode (no file edits proposed) |
| `/chat-mode code` | Single-model edit mode (drops out of architect/editor) |

---

## Batching strategy

To save time without losing quality, paste 2-3 closely-related task prompts back-to-back. **Do not batch `[hard]` tasks.**

### Suggested batches

| Batch | Tasks | Notes |
|---|---|---|
| **A** | Tasks 3 + 4 + 5 | Item, Party, Warehouse models — all independent SQLAlchemy classes |
| **B** | Tasks 6 + 7 | Stock + Purchase models — related domains |
| (solo) | Task 8 — Sales models (or batch with 7) | OK to add to batch B if context allows |
| (solo) | Task 9 — User model | Distinct concern |
| **C** | Tasks 11 + 12 + 13 | Item schemas + service + router — one vertical slice |
| **D** | Tasks 14 + 15 | Base HTML + items pages — UI layer pair |
| (solo) | Task 16 `[hard]` | Parties CRUD — too complex to batch |
| (solo) | Task 17 | Warehouses CRUD |
| **E** | Tasks 18 + 19 | Stock service + first consumer (stock in) |
| (solo) | Task 20 `[hard]` | Stock out/transfer/adjust — three operations |
| (solo) | Tasks 21, 22, 23 `[hard]` | PO trio — each solo |
| (solo) | Task 24 `[hard]` | Sales orders |
| **F** | Tasks 25 + 26 | Stock balance + ledger reports |
| (solo) | Task 27 | Three GST reports already bundled |
| (solo) | Task 28 `[hard]` | Auth — too risky to combine |
| (solo) | Tasks 29, 30 | User mgmt + CSV import |

**Total: ~17 aider sessions instead of 30 individual task pastes.**

### How to paste a batch

Just paste both/all task prompts at the same `>` prompt, separated by a blank line. Aider treats them as one work item. Example:

```
[paste Task 3 prompt here]

[paste Task 4 prompt here]

[paste Task 5 prompt here]
```

The architect will plan all three together; the editor will produce diffs for each file.

---

## Verify commands cheat sheet

All commands run from `TestLocalLLM/` with `(.venv)` activated.

| After Task | Verify |
|---|---|
| 1 | `uvicorn app.main:app --reload` in one terminal + `curl http://localhost:8000/` in another → `{"status":"ok","service":"inventory"}` |
| 2 | `python -c "from app.database import engine, get_db; from app.models.base import Base; print('ok')"` |
| 3 | `python -c "from app.models import Item; print(Item.__tablename__, [c.name for c in Item.__table__.columns])"` |
| 4 | `python -c "from app.models import Party; print(Party.__tablename__)"` |
| 5 | `python -c "from app.models import Warehouse; print(Warehouse.__tablename__)"` |
| 6 | `python -c "from app.models import StockBalance, StockMovement; print('ok')"` |
| 7 | `python -c "from app.models import PurchaseOrder, PurchaseOrderLine; print('ok')"` |
| 8 | `python -c "from app.models import SalesOrder, SalesOrderLine; print('ok')"` |
| 9 | `python -c "from app.models import User; print('ok')"` |
| 10 | `python scripts/init_db.py && python scripts/seed_data.py` → creates `inventory.db` with seed data |
| 13 | Start server, then: `curl -X POST http://localhost:8000/api/items -H "Content-Type: application/json" -d '{"code":"TEST-001","name":"Test","unit_of_measure":"pcs","gst_rate":18,"category":"raw_material"}'` |
| 14 | Visit `http://localhost:8000/` in browser — see Bootstrap navbar + dashboard cards |
| 15 | Visit `/items` — see list + add an item via form |
| 16 | Visit `/suppliers` and `/customers` — add one of each; confirm GSTIN validation rejects invalid formats |
| 17 | Visit `/warehouses` — add one |
| 19 | Use `/stock/in` form to receive 100 units of an item; then `sqlite3 inventory.db "SELECT * FROM stock_balances;"` |
| 20 | Same as 19 but for /stock/out, /stock/transfer, /stock/adjust |
| 22 | Create a PO with 3 line items; verify GST splits correctly intra-state vs inter-state |
| 23 | Approve PO, receive partial qty; check stock balance increased; receive rest; status becomes "received" |
| 24 | Create customers in MH and KA; SO to each; verify CGST+SGST vs IGST |
| 25 | Visit `/reports/stock-balance`; download CSV |
| 26 | Visit `/reports/stock-ledger?item_id=1&warehouse_id=1`; verify running balance |
| 27 | Visit `/reports/reorder`, `/reports/gst-purchase`, `/reports/gst-sales` |
| 28 | `admin / admin123` logs in; logout works; visiting `/items` without login redirects to `/login` |
| 29 | Admin can create a new user via UI; non-admin can't access `/users` |
| 30 | Import a CSV with 5 items; verify they appear in `/items` |

### Final smoke test (after Task 30)

Run end-to-end from the BUILD_PLAN's "Final validation" checklist:
1. Login as `admin`
2. Create one item via UI → import 5 via CSV
3. Add MH supplier + KA customer
4. PO with 2 line items → approve → receive partial
5. Verify stock balance up
6. SO to KA customer → approve → dispatch
7. Verify stock balance down
8. Stock ledger shows both movements
9. GST Purchase Summary shows CGST+SGST (intra-state)
10. GST Sales Summary shows IGST (inter-state)
11. Logout, try `/items`, confirm redirect

---

## Common gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `command not found: python` | Venv not activated | `source .venv/bin/activate` |
| `command not found: aider` | Shell didn't pick up PATH | Open new terminal, or `source ~/.zshrc` |
| `LLM Provider NOT provided` in aider | Used `qwen/...` instead of `openai/qwen/...` when switching model | Always include `openai/` prefix for LM Studio models |
| `Missing credentials` error | `/model` mid-session lost the LM Studio endpoint config | Exit aider, restart with the alias (e.g., `aider-archi`) |
| `command not found: .python` (with dot) | Typo or stray character | Retype without leading `.` |
| Aider says `No git repo found` | TestLocalLLM has no `.git` after the move | `git init && git add . && git commit -m "starting"` *inside* TestLocalLLM, or skip — aider works without it (loses repo map feature only) |
| LM Studio returns "model not found" | Alias model ID doesn't match what's loaded | `curl http://127.0.0.1:1234/v1/models` to see exact IDs; update alias in `~/.zshrc` |
| `litellm.BadRequestError: ... 429 RESOURCE_EXHAUSTED` | Hit Gemini Flash free-tier rate limit | Wait the indicated seconds; or temporarily switch to `aider-local` (Qwen only) for less-critical tasks |
| Backticks in pasted command (`` `python ...` ``) | Copied markdown formatting | Strip the backticks before pasting into shell |
| `ModuleNotFoundError: No module named 'app.X'` | Filename plural/singular mismatch with import | Match either the file or the import — check `app/models/__init__.py` |

---

## Decision tree: which alias to use?

| Situation | Alias |
|---|---|
| Most tasks | `aider-archi` (Gemini plans + Qwen executes) |
| Gemini free tier rate-limited | `aider-local` (Qwen only) |
| Want to compare model quality on the same task | `aider-qwen-chat` (different local model) |
| Trivial task (rename a variable, add a print) | `aider-local` — faster, no cloud call |
| Hit a `[hard]` task and Qwen keeps failing | `aider-cloud` (Gemini does everything; uses more cloud quota) |

---

## When to commit + push

After each successful batch (or every 2-3 tasks):

```bash
# from TestLocalLLM/
git status
git add app/ scripts/  # adjust based on what's new
git commit -m "Tasks N-M: <one-line summary>"
cd ..
git push
```

Or — if you trust aider's auto-commits, it commits inside TestLocalLLM after each approved change. You'd then just push the personal repo periodically.

---

## What to do if a task gets stuck

1. **First try**: paste the error back into aider — let the editor fix it
2. **Second try**: switch `/chat-mode ask` to discuss the problem, then back to `/chat-mode architect`
3. **Third try**: exit aider, restart with `aider-cloud` (pure Gemini) — runs through one cloud model end-to-end, often resolves edge cases
4. **Fourth try**: come back to Claude Code; paste the task + the failing output here; I'll diagnose

Don't burn more than ~15 minutes on one task in aider before escalating.

---

## Where this file lives, where prompts live

- **This file (`BUILD_GUIDE.md`)** — workflow + cheat sheets + gotchas (you're reading it)
- **`BUILD_PLAN.md`** (same folder) — the 30 task prompt blocks; ignore its "How to use this file" section, follow this guide instead
- **Generated code** — in `../TestLocalLLM/` (sibling folder)
