# Inventory Management System — Build Plan

*For local LLM (Qwen 3 via LM Studio), run sequentially.*

## What we're building

An inventory management web app for a **Micro/Small/Medium Enterprise (MSME) factory in India**. Single-tenant, runs on the office LAN, used by ~5–20 people (factory manager, store keepers, accountant, sales).

**Functional scope of v1:**

- Master data: items (with HSN code + GST rate), suppliers, customers, warehouses
- Stock operations: goods receipt, goods issue, stock transfer, stock adjustment
- Purchase orders → goods receipt against PO
- Sales orders → dispatch against SO
- Reports: stock balance, stock ledger (movement history), reorder list, GST purchase/sales summary
- Basic auth (single admin user; multi-user added later)
- CSV import for items

**Indian specifics baked in:**

- GSTIN format validation (15-char) on parties
- HSN code on items
- GST rate per item (0 / 5 / 12 / 18 / 28%)
- CGST + SGST for intra-state, IGST for inter-state transactions
- INR currency throughout, 2-decimal money handling

## Tech stack (decided — do not let the LLM second-guess this)

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.11+ | Most training data for local LLMs |
| Web framework | FastAPI | Auto OpenAPI docs, async-ready, well-documented |
| ORM | SQLAlchemy 2.x | Standard, mature |
| Database | SQLite | Zero setup; swap to PostgreSQL later if needed |
| Templates | Jinja2 | Server-rendered HTML — simplest path for CRUD apps |
| UI styling | Bootstrap 5 (CDN) | No build step |
| Forms | Pydantic models | Validation shared with API |
| Testing | pytest | Standard |
| Migrations | Alembic (Phase 8) | For v1 we use `Base.metadata.create_all` |

**No** React / Vue / SPA. **No** microservices. **No** Docker for dev. Keep it boring.

## Target project structure

```
inventory-system/
├── BUILD_PLAN.md                  (this file)
├── README.md
├── requirements.txt
├── .gitignore
├── inventory.db                   (SQLite, gitignored)
├── app/
│   ├── __init__.py
│   ├── main.py                    (FastAPI app entry)
│   ├── config.py                  (settings)
│   ├── database.py                (engine + session)
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── item.py
│   │   ├── party.py               (suppliers + customers)
│   │   ├── warehouse.py
│   │   ├── stock.py               (StockBalance, StockMovement)
│   │   ├── purchase.py            (PurchaseOrder + lines)
│   │   ├── sales.py               (SalesOrder + lines)
│   │   └── user.py
│   ├── schemas/                   (Pydantic request/response models)
│   ├── services/                  (business logic — testable)
│   ├── routers/                   (FastAPI routes)
│   ├── templates/                 (Jinja2 HTML)
│   └── static/                    (CSS, JS, logo)
├── tests/
│   └── test_smoke.py
└── scripts/
    ├── init_db.py
    └── seed_data.py
```

## How to use this file

1. **Run tasks in order.** Each task builds on the previous.
2. **Copy the "Prompt" block into LM Studio verbatim.** Save the LLM's output to the file paths it tells you (or that the task lists).
3. **When a task says "Context to paste,"** paste the current contents of those files at the *top* of the prompt so the LLM has them in scope. Local LLMs forget across long chats — don't rely on chat history.
4. **Run the verification step** after each task. If it fails, paste the error back into the same chat and ask the LLM to fix it — don't move to the next task until the current one works.
5. **For tasks marked `[hard]`**, enable Qwen's thinking mode (`/think` if your build supports it, or set "Enable thinking" in LM Studio if available). For trivial tasks (`[easy]`), thinking adds latency without much benefit.
6. **Keep prompts focused.** If the LLM starts drifting into unrelated suggestions, cut the conversation, start a new chat, and re-paste the necessary context.

> **Cost-benefit reminder:** Local models will sometimes produce buggy code on the first try. Budget ~2 tries per task. If it fails 3+ times in a row, the prompt probably needs to be split into two smaller prompts — or that task is genuinely beyond the model's reach and should go to a cloud model.

---

# Phase 0 — Setup

## Task 1: Project scaffolding `[easy]`

**Goal:** Create the repo skeleton, requirements, and gitignore.

**Output files:** `requirements.txt`, `.gitignore`, `README.md`, `app/__init__.py`, `app/main.py`, `scripts/.gitkeep`, `tests/.gitkeep`

**Acceptance:**
- [ ] `pip install -r requirements.txt` succeeds
- [ ] `uvicorn app.main:app --reload` starts and `GET /` returns `{"status": "ok"}`

**Prompt:**

```
You are a senior Python developer setting up a new project. Create the initial scaffolding for an inventory management system for an Indian MSME factory.

Tech stack: Python 3.11+, FastAPI, SQLAlchemy 2.x, SQLite, Jinja2, Pydantic v2, pytest.

Produce these files with full contents:

1. `requirements.txt` — pinned versions of fastapi, uvicorn[standard], sqlalchemy, pydantic, pydantic-settings, jinja2, python-multipart, passlib[bcrypt], itsdangerous, pytest, httpx (for testing)

2. `.gitignore` — Python defaults plus `inventory.db`, `inventory.db-*`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `.env`

3. `README.md` — one paragraph describing the project, then a "Quick start" section with: clone, create venv, install requirements, run `python scripts/init_db.py`, run `uvicorn app.main:app --reload`, open http://localhost:8000

4. `app/__init__.py` — empty file

5. `app/main.py` — FastAPI app instance with a single `GET /` route returning `{"status": "ok", "service": "inventory"}`. Use this exact pattern:
   from fastapi import FastAPI
   app = FastAPI(title="Inventory Management", version="0.1.0")

Return the complete contents of each file in separate fenced code blocks, labeled with the file path.
```

**Verify:** `pip install -r requirements.txt && uvicorn app.main:app --reload` then `curl http://localhost:8000/` returns `{"status":"ok","service":"inventory"}`.

---

## Task 2: Config and database connection `[easy]`

**Output files:** `app/config.py`, `app/database.py`, `app/models/__init__.py`, `app/models/base.py`

**Acceptance:**
- [ ] `Settings` reads `DATABASE_URL` from env with default `sqlite:///./inventory.db`
- [ ] `get_db()` is a FastAPI dependency yielding a session and closing it after the request
- [ ] `Base` is the SQLAlchemy declarative base, importable from `app.models.base`

**Prompt:**

```
Continuing the inventory management project. Create the configuration and database layer.

Produce these files:

1. `app/config.py` — Pydantic Settings class with:
   - DATABASE_URL: str = "sqlite:///./inventory.db"
   - SECRET_KEY: str = "change-me-in-production"
   - APP_NAME: str = "Inventory Management"
   Use pydantic_settings.BaseSettings. Add a module-level `settings = Settings()` instance.

2. `app/database.py` — SQLAlchemy 2.x style:
   - Create engine from settings.DATABASE_URL. For SQLite include connect_args={"check_same_thread": False}.
   - Create SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
   - Define a FastAPI dependency `get_db()` that yields a session and closes it in finally.

3. `app/models/__init__.py` — empty for now (we'll add imports as we create models).

4. `app/models/base.py` — Use SQLAlchemy 2.x DeclarativeBase:
   from sqlalchemy.orm import DeclarativeBase
   class Base(DeclarativeBase):
       pass

Return complete file contents.
```

**Verify:** `python -c "from app.database import engine, get_db; from app.models.base import Base; print('ok')"` prints `ok`.

---

# Phase 1 — Data models

Each model is its own task because local LLMs handle one focused model well but get sloppy when asked to produce 5 models in one prompt.

## Task 3: Item model `[easy]`

**Output files:** `app/models/item.py`, update `app/models/__init__.py`

**Prompt:**

```
Create the Item model for the inventory system. Use SQLAlchemy 2.x style (DeclarativeBase, Mapped, mapped_column).

File: app/models/item.py

Fields:
- id: int, primary key, autoincrement
- code: str, max 50, unique, indexed, required (e.g. "RM-001", "FG-A205")
- name: str, max 200, required
- description: str, nullable, Text type
- hsn_code: str, max 8, nullable (Indian HSN code for GST)
- unit_of_measure: str, max 20, required (e.g. "kg", "pcs", "litre", "metre")
- gst_rate: Numeric(5, 2), required (must be one of 0, 5, 12, 18, 28 — add a CHECK constraint)
- category: enum string "raw_material" | "wip" | "finished_good", required, indexed. Use SQLAlchemy Enum.
- reorder_point: Numeric(15, 3), nullable
- min_stock: Numeric(15, 3), nullable
- max_stock: Numeric(15, 3), nullable
- purchase_price: Numeric(15, 2), nullable (last known purchase rate in INR)
- sale_price: Numeric(15, 2), nullable (list sale price in INR)
- is_active: bool, default True, nullable=False
- created_at, updated_at: datetime, server_default=func.now(), updated_at uses onupdate=func.now()

Add a __repr__ method showing id, code, name.

Also update app/models/__init__.py to add `from app.models.item import Item`.

Return both files complete.
```

**Verify:** `python -c "from app.models.item import Item; print(Item.__tablename__, [c.name for c in Item.__table__.columns])"`

---

## Task 4: Party model (suppliers + customers) `[easy]`

**Output files:** `app/models/party.py`, update `app/models/__init__.py`

**Prompt:**

```
Create the Party model. A "party" is either a supplier or a customer — same table with a `party_type` field. This avoids duplicating address/GSTIN logic.

File: app/models/party.py

Fields:
- id: int PK
- party_type: enum "supplier" | "customer", required, indexed
- name: str, max 200, required
- gstin: str, max 15, nullable (Indian GST registration number)
- pan: str, max 10, nullable (Indian PAN)
- contact_person: str, max 100, nullable
- phone: str, max 20, nullable
- email: str, max 100, nullable
- address_line1: str, max 200, nullable
- address_line2: str, max 200, nullable
- city: str, max 100, nullable
- state: str, max 50, nullable (e.g. "Maharashtra", "Karnataka")
- state_code: str, max 2, nullable (GST state code, e.g. "27" for Maharashtra)
- pincode: str, max 6, nullable
- is_active: bool, default True
- created_at, updated_at: datetime

Add an index on (party_type, name) so supplier/customer lists query fast.

Return the model file + updated app/models/__init__.py.
```

---

## Task 5: Warehouse model `[easy]`

**Output files:** `app/models/warehouse.py`, update `__init__.py`

**Prompt:**

```
Create the Warehouse model.

File: app/models/warehouse.py

Fields:
- id: int PK
- code: str, max 20, unique, required (e.g. "WH-MAIN", "WH-DISPATCH")
- name: str, max 100, required
- address: str, Text, nullable
- state: str, max 50, nullable (used for GST place-of-supply)
- state_code: str, max 2, nullable
- is_active: bool, default True
- created_at, updated_at: datetime

Update app/models/__init__.py to include Warehouse.
```

---

## Task 6: Stock balance and stock movement models `[easy]`

**Output files:** `app/models/stock.py`, update `__init__.py`

**Prompt:**

```
Create two related models for stock tracking.

File: app/models/stock.py

Model 1: StockBalance — current stock per item per warehouse.
- id: int PK
- item_id: FK to items.id, required, indexed
- warehouse_id: FK to warehouses.id, required, indexed
- quantity: Numeric(15, 3), default 0
- updated_at: datetime, server_default=func.now(), onupdate=func.now()
- UniqueConstraint on (item_id, warehouse_id) — one row per item per warehouse

Add relationships: item = relationship("Item"), warehouse = relationship("Warehouse")

Model 2: StockMovement — append-only ledger of every stock change.
- id: int PK
- item_id: FK to items.id, required, indexed
- warehouse_id: FK to warehouses.id, required, indexed
- movement_type: enum, required, one of:
  "purchase_receipt" | "sales_dispatch" | "transfer_in" | "transfer_out" | "adjustment_in" | "adjustment_out"
- quantity: Numeric(15, 3), required (always positive; movement_type indicates direction)
- reference_type: str, max 50, nullable (e.g. "purchase_order", "sales_order")
- reference_id: int, nullable (FK target depends on reference_type)
- reference_number: str, max 50, nullable (human-readable doc number)
- notes: str, Text, nullable
- created_by: str, max 100, nullable (username for audit)
- created_at: datetime, server_default=func.now(), indexed (we'll query by date range for ledger)

Add relationships to item and warehouse.

Update app/models/__init__.py.
```

---

## Task 7: Purchase Order models `[easy]`

**Output files:** `app/models/purchase.py`, update `__init__.py`

**Prompt:**

```
Create Purchase Order models.

File: app/models/purchase.py

Model 1: PurchaseOrder
- id: int PK
- po_number: str, max 30, unique, required, indexed (e.g. "PO-2025-0001")
- supplier_id: FK to parties.id, required
- warehouse_id: FK to warehouses.id, required (delivery warehouse)
- order_date: Date, required, default today
- expected_date: Date, nullable
- status: enum "draft" | "approved" | "partially_received" | "received" | "cancelled", default "draft", indexed
- subtotal: Numeric(15, 2), default 0 (sum of line item amounts before GST)
- cgst_amount: Numeric(15, 2), default 0
- sgst_amount: Numeric(15, 2), default 0
- igst_amount: Numeric(15, 2), default 0
- total_amount: Numeric(15, 2), default 0
- notes: str, Text, nullable
- created_by: str, max 100, nullable
- created_at, updated_at: datetime

Relationships: supplier = relationship("Party"), warehouse = relationship("Warehouse"),
lines = relationship("PurchaseOrderLine", back_populates="purchase_order", cascade="all, delete-orphan")

Model 2: PurchaseOrderLine
- id: int PK
- purchase_order_id: FK to purchase_orders.id, required, indexed
- item_id: FK to items.id, required
- quantity: Numeric(15, 3), required
- received_quantity: Numeric(15, 3), default 0 (for partial receipts)
- rate: Numeric(15, 2), required (per-unit price in INR)
- amount: Numeric(15, 2), required (quantity * rate, before GST)
- gst_rate: Numeric(5, 2), required (snapshot from item at time of PO)
- cgst_amount: Numeric(15, 2), default 0
- sgst_amount: Numeric(15, 2), default 0
- igst_amount: Numeric(15, 2), default 0
- total_amount: Numeric(15, 2), required (amount + all GST)

Relationships: purchase_order = relationship(back_populates="lines"), item = relationship("Item")

Update app/models/__init__.py.
```

---

## Task 8: Sales Order models `[easy]`

**Output files:** `app/models/sales.py`, update `__init__.py`

**Prompt:**

```
Create Sales Order models — same shape as Purchase Order but for sales.

File: app/models/sales.py

Model 1: SalesOrder
- id: int PK
- so_number: str, max 30, unique, required, indexed (e.g. "SO-2025-0001")
- customer_id: FK to parties.id, required
- warehouse_id: FK to warehouses.id, required (source warehouse)
- order_date: Date, required, default today
- dispatch_date: Date, nullable
- status: enum "draft" | "approved" | "partially_dispatched" | "dispatched" | "cancelled", default "draft", indexed
- subtotal, cgst_amount, sgst_amount, igst_amount, total_amount: Numeric(15, 2), default 0
- notes: Text, nullable
- created_by: str, max 100, nullable
- created_at, updated_at: datetime

Relationships: customer = relationship("Party"), warehouse = relationship("Warehouse"),
lines = relationship("SalesOrderLine", back_populates="sales_order", cascade="all, delete-orphan")

Model 2: SalesOrderLine
- Same fields as PurchaseOrderLine but with sales_order_id (FK to sales_orders.id) and dispatched_quantity instead of received_quantity.

Update app/models/__init__.py.
```

---

## Task 9: User model `[easy]`

**Output files:** `app/models/user.py`, update `__init__.py`

**Prompt:**

```
Create a simple User model for authentication.

File: app/models/user.py

Fields:
- id: int PK
- username: str, max 50, unique, required, indexed
- password_hash: str, max 200, required (bcrypt hash)
- full_name: str, max 100, required
- role: enum "admin" | "manager" | "operator", required, default "operator"
- is_active: bool, default True
- created_at: datetime

Add a helper method `set_password(plain: str)` that uses passlib.hash.bcrypt to hash and store.
Add a helper method `verify_password(plain: str) -> bool`.

Update app/models/__init__.py.
```

---

# Phase 2 — Init and seed

## Task 10: DB init + seed script `[medium]`

**Output files:** `scripts/init_db.py`, `scripts/seed_data.py`

**Context to paste:** All files from `app/models/` (so the LLM sees every model when generating seed data).

**Acceptance:**
- [ ] `python scripts/init_db.py` creates `inventory.db` with all tables
- [ ] `python scripts/seed_data.py` inserts: 1 admin user, 2 warehouses, 3 suppliers, 3 customers, 10 items (mix of raw_material/wip/finished_good), zero stock balances (those build up via movements)

**Prompt:**

```
[Paste the contents of app/models/__init__.py and every model file above this prompt.]

We've now defined all SQLAlchemy models. Create two scripts.

Script 1: scripts/init_db.py
- Import every model so SQLAlchemy metadata sees them.
- Call Base.metadata.create_all(bind=engine).
- Print "Database initialized at <path>" and the list of tables created.

Script 2: scripts/seed_data.py
- Use SessionLocal to insert sample data realistic for an Indian MSME factory:
  - 1 admin user: username="admin", password="admin123" (hashed), role="admin"
  - 2 warehouses: WH-MAIN (Pune, MH, state_code=27), WH-DISPATCH (Pune, MH, state_code=27)
  - 3 suppliers with valid-looking GSTINs and addresses (mix of Maharashtra and Karnataka so we see intra+inter-state)
  - 3 customers, similar mix
  - 10 items: 5 raw materials (steel, aluminum sheet, screws, paint, oil), 2 WIP (assembled bracket, painted body), 3 finished goods (Model A, Model B, Model C). Realistic HSN codes, GST rates of 18% for most. Include reorder_point and min_stock for the raw materials.
- Idempotent: if data already exists (check by querying username="admin"), print "Already seeded" and exit.
- Print a summary of what was inserted.

Use Decimal() (from decimal import Decimal) for all numeric fields. Use date.today() and datetime.utcnow() where needed.

Return both scripts complete.
```

**Verify:** `python scripts/init_db.py && python scripts/seed_data.py` runs without error. `sqlite3 inventory.db ".tables"` lists all tables.

---

# Phase 3 — Master data CRUD

## Task 11: Pydantic schemas for items `[easy]`

**Output files:** `app/schemas/__init__.py`, `app/schemas/item.py`

**Prompt:**

```
Create Pydantic v2 schemas for Item CRUD operations.

File: app/schemas/__init__.py (empty)

File: app/schemas/item.py

Three classes:

1. ItemBase — fields shared by create/update/read:
   code (str), name (str), description (Optional[str]), hsn_code (Optional[str]),
   unit_of_measure (str), gst_rate (Decimal), category (Literal["raw_material","wip","finished_good"]),
   reorder_point (Optional[Decimal]), min_stock (Optional[Decimal]), max_stock (Optional[Decimal]),
   purchase_price (Optional[Decimal]), sale_price (Optional[Decimal])
   Validate gst_rate is in {0, 5, 12, 18, 28}.
   Validate code is uppercase, alphanumeric+dash, length 2-50.

2. ItemCreate(ItemBase) — used for POST. No id.

3. ItemRead(ItemBase) — used for GET/list. Has id: int, is_active: bool, created_at: datetime, updated_at: datetime.
   Set model_config = ConfigDict(from_attributes=True) so it can be built from SQLAlchemy instances.

Use field_validator for the gst_rate and code checks.
```

---

## Task 12: Item service layer `[medium]`

**Output files:** `app/services/__init__.py`, `app/services/item_service.py`

**Context to paste:** `app/models/item.py`, `app/schemas/item.py`

**Prompt:**

```
[Paste app/models/item.py and app/schemas/item.py above.]

Create the service layer for Items. Services contain business logic; they accept a Session and Pydantic input, and return SQLAlchemy models (which routers convert to ItemRead).

File: app/services/__init__.py (empty)

File: app/services/item_service.py

Functions:

def create_item(db: Session, data: ItemCreate) -> Item:
    - Check if item with this code already exists -> raise ValueError("Item code already exists")
    - Create Item from data.model_dump()
    - db.add, db.commit, db.refresh, return

def get_item(db: Session, item_id: int) -> Item | None:
    - db.query(Item).filter(Item.id == item_id).first()

def get_item_by_code(db: Session, code: str) -> Item | None: ...

def list_items(db: Session, *, search: str | None = None, category: str | None = None,
               is_active: bool | None = True, limit: int = 100, offset: int = 0) -> list[Item]:
    - Build query with optional filters
    - search: matches code or name (ILIKE %search%)
    - Return ordered by code asc

def update_item(db: Session, item_id: int, data: ItemCreate) -> Item:
    - Get item, raise ValueError if not found
    - Update all fields from data
    - commit, refresh, return

def delete_item(db: Session, item_id: int) -> None:
    - Soft delete: set is_active = False
    - (We never hard-delete masters because stock movements may reference them)

Return the file complete.
```

---

## Task 13: Item API router `[medium]`

**Output files:** `app/routers/__init__.py`, `app/routers/items.py`, update `app/main.py`

**Context to paste:** `app/services/item_service.py`, `app/schemas/item.py`

**Prompt:**

```
[Paste app/services/item_service.py and app/schemas/item.py above.]

Create FastAPI routes for items.

File: app/routers/__init__.py (empty)

File: app/routers/items.py

Use APIRouter(prefix="/api/items", tags=["items"]).

Routes:
- POST   /api/items           -> create_item, returns ItemRead, status 201. On ValueError return 400.
- GET    /api/items           -> list_items with query params: search, category, is_active, limit, offset. Returns list[ItemRead].
- GET    /api/items/{id}      -> get_item, 404 if not found, returns ItemRead.
- PUT    /api/items/{id}      -> update_item, returns ItemRead, 404 if not found.
- DELETE /api/items/{id}      -> delete_item, returns 204.

Use Depends(get_db) for the session.

Also update app/main.py to include this router: app.include_router(items.router)

Return app/routers/items.py and the updated app/main.py.
```

**Verify:** Start server, then:
```
curl -X POST http://localhost:8000/api/items -H "Content-Type: application/json" -d '{"code":"TEST-001","name":"Test Item","unit_of_measure":"pcs","gst_rate":18,"category":"raw_material"}'
curl http://localhost:8000/api/items
```

---

## Task 14: Base HTML template + navbar `[medium]`

**Output files:** `app/templates/base.html`, `app/templates/index.html`, update `app/main.py`

**Prompt:**

```
Create the base Jinja2 template with Bootstrap 5 navbar, and a homepage.

File: app/templates/base.html

A full HTML5 page with:
- <head>: title block "{% block title %}{{ app_name }}{% endblock %}", Bootstrap 5 CSS from CDN, basic <style> for body padding-top: 70px.
- <body>:
  - A fixed-top Bootstrap navbar with brand "Inventory" and nav links: Dashboard (/), Items (/items), Suppliers (/suppliers), Customers (/customers), Warehouses (/warehouses), Stock (/stock), POs (/purchase-orders), SOs (/sales-orders), Reports (/reports).
  - A <main class="container"> containing {% block content %}{% endblock %}.
  - Bootstrap 5 JS bundle from CDN at end of body.
  - {% block scripts %}{% endblock %} for per-page JS.

File: app/templates/index.html

extends base.html. Title "Dashboard". Content: a few placeholder Bootstrap cards titled "Items", "Low stock alerts", "Open POs", "Open SOs" — for now just static counts (e.g. "—"). We'll wire them up later.

Update app/main.py to:
- Mount Jinja2Templates(directory="app/templates")
- Add a GET / route that renders index.html. (Replace the existing JSON-returning route.)
- Mount static files at /static if app/static directory exists.

Return all three files.
```

**Verify:** Open http://localhost:8000/ in browser — see navbar and dashboard cards.

---

## Task 15: Items HTML pages `[medium]`

**Output files:** `app/templates/items/list.html`, `app/templates/items/form.html`, update `app/routers/items.py`

**Context to paste:** `app/routers/items.py`, `app/templates/base.html`

**Prompt:**

```
[Paste app/routers/items.py and app/templates/base.html above.]

Add server-rendered HTML pages for items (in addition to the existing JSON API).

File: app/templates/items/list.html
- extends base.html
- shows a Bootstrap table of all items with columns: Code, Name, Category, UoM, GST%, Reorder Point, Active, Actions (Edit / Deactivate)
- search box at top: GET form with input "search", select "category" (all/raw_material/wip/finished_good), submit button
- "Add Item" button at top-right linking to /items/new
- show "(no items found)" empty state

File: app/templates/items/form.html
- extends base.html
- form posts to /items (new) or /items/{id}/edit
- fields: code, name, description, hsn_code, unit_of_measure, gst_rate (select with options 0/5/12/18/28), category (select), reorder_point, min_stock, max_stock, purchase_price, sale_price
- show validation errors if any (use a flash messages pattern: dict passed in context as `errors`)
- "Save" and "Cancel" buttons

Add HTML routes in app/routers/items.py (separate from /api/items routes):
- GET /items                  -> list page (uses query params search, category)
- GET /items/new              -> form (empty)
- POST /items                 -> create then redirect to /items
- GET /items/{id}/edit        -> form pre-filled
- POST /items/{id}/edit       -> update then redirect to /items
- POST /items/{id}/deactivate -> soft-delete, redirect to /items

Use form parsing (Form(...)) and convert to ItemCreate. On validation errors, re-render the form with errors dict.

Return the two templates and the updated router file.
```

**Verify:** Visit /items in browser. Create a new item via the form. Confirm it appears in the list.

---

## Task 16: Suppliers + Customers CRUD (combined party module) `[hard]`

**Output files:** `app/schemas/party.py`, `app/services/party_service.py`, `app/routers/parties.py`, `app/templates/parties/list.html`, `app/templates/parties/form.html`, update `app/main.py`

**Context to paste:** `app/models/party.py`, the existing items templates as a style reference.

**Prompt:**

```
[Paste app/models/party.py and one items template as a reference.]

Build full CRUD for parties (suppliers and customers — one table, distinguished by party_type).

The /suppliers and /customers URLs both render the same template with different filters.

Schemas (app/schemas/party.py):
- PartyBase: name, gstin (Optional, max 15, validate format if provided: r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[0-9A-Z]{1}Z[0-9A-Z]{1}$"), pan, contact_person, phone, email, address_line1, address_line2, city, state, state_code, pincode
- PartyCreate(PartyBase): party_type: Literal["supplier","customer"]
- PartyRead(PartyBase): id, party_type, is_active, created_at, updated_at, with from_attributes=True

Services (app/services/party_service.py):
- create_party, get_party, list_parties (filtered by party_type, search, is_active), update_party, deactivate_party

Router (app/routers/parties.py):
- /api/parties (CRUD endpoints, party_type as query param for list)
- /suppliers -> list page filtered to party_type=supplier
- /suppliers/new, /suppliers/{id}/edit, /suppliers/{id}/deactivate
- /customers, /customers/new, etc. (mirror)

Templates: a single list.html and form.html under app/templates/parties/ — pass `party_type` in the context so the title and form action change appropriately.

Register the router in app/main.py.

Return all files complete.
```

**Verify:** Add a supplier and a customer through the UI. Confirm GSTIN validation rejects invalid formats.

---

## Task 17: Warehouses CRUD `[medium]`

Mirror Task 16 for warehouses. Smaller scope — fewer fields. Use the same pattern.

**Output files:** `app/schemas/warehouse.py`, `app/services/warehouse_service.py`, `app/routers/warehouses.py`, `app/templates/warehouses/list.html`, `app/templates/warehouses/form.html`

**Prompt:**

```
[Paste app/models/warehouse.py and the parties router as a style reference.]

Mirror the same pattern as parties but for warehouses (single entity, no type discriminator).

Routes:
- /api/warehouses (CRUD)
- /warehouses, /warehouses/new, /warehouses/{id}/edit, /warehouses/{id}/deactivate

Templates and services follow the same pattern. Register the router in app/main.py.

Return all files.
```

---

# Phase 4 — Stock operations

## Task 18: Stock balance helper service `[medium]`

**Output files:** `app/services/stock_service.py`

**Context to paste:** `app/models/stock.py`, `app/models/item.py`, `app/models/warehouse.py`

**Prompt:**

```
[Paste app/models/stock.py, item.py, warehouse.py above.]

Create a stock service with the core helper used by every stock operation. This is the heart of the inventory system — get it right.

File: app/services/stock_service.py

Function: apply_movement(db, item_id, warehouse_id, movement_type, quantity, *, reference_type=None, reference_id=None, reference_number=None, notes=None, created_by=None) -> StockMovement
- quantity must be positive Decimal; raise ValueError otherwise.
- Determine direction: movement_types ending in "_in", "_receipt", "transfer_in", "adjustment_in", "purchase_receipt" are INCOMING (+); "_out", "sales_dispatch", "transfer_out", "adjustment_out" are OUTGOING (-).
- For OUTGOING, check StockBalance.quantity >= quantity. Raise ValueError("Insufficient stock") if not.
- Upsert StockBalance row: if (item_id, warehouse_id) row exists, update quantity. Else insert with starting quantity = 0 then apply.
- Insert a StockMovement row recording the change.
- Commit and return the StockMovement.

Function: get_balance(db, item_id, warehouse_id) -> Decimal
- Return the current quantity or 0 if no row.

Function: list_balances(db, *, warehouse_id=None, item_id=None, only_below_reorder=False) -> list[dict]
- Returns list of dicts with item, warehouse, quantity, reorder_point.
- If only_below_reorder=True, only items where quantity < item.reorder_point AND reorder_point is not null.

Return the file complete.
```

---

## Task 19: Stock In (Goods Receipt) `[medium]`

**Output files:** `app/schemas/stock.py`, `app/routers/stock.py`, `app/templates/stock/in.html`, update `app/main.py`

**Context to paste:** `app/services/stock_service.py`

**Prompt:**

```
[Paste app/services/stock_service.py above.]

Create a "Stock In" feature: a form where the operator records a manual goods receipt (e.g. opening stock, or returns).

Schemas (app/schemas/stock.py):
- StockInCreate: item_id (int), warehouse_id (int), quantity (Decimal, > 0), reference_number (Optional str), notes (Optional str)

Router (app/routers/stock.py):
- GET /stock/in   -> render form with dropdowns of active items and warehouses
- POST /stock/in  -> validate, call apply_movement(movement_type="adjustment_in", reference_type="manual_stock_in"), redirect to /stock with a success flash

Template app/templates/stock/in.html:
- form with item dropdown (show "code — name"), warehouse dropdown, quantity input, reference_number, notes
- on error, re-render with the error message shown in a Bootstrap alert

Also create app/templates/stock/index.html as a landing page that links to:
- "Stock In (Receipt)" -> /stock/in
- "Stock Out (Issue)" -> /stock/out  (we'll build this next)
- "Stock Transfer" -> /stock/transfer
- "Stock Adjustment" -> /stock/adjust
- "View balances" -> /reports/stock-balance

Register the router. Return all files.
```

**Verify:** Use the form to add 100 units of an item. Then `curl http://localhost:8000/api/items` and verify via SQL: `sqlite3 inventory.db "SELECT * FROM stock_balances;"`

---

## Task 20: Stock Out, Transfer, Adjustment `[hard]`

**Output files:** add routes to `app/routers/stock.py`, add `app/templates/stock/out.html`, `app/templates/stock/transfer.html`, `app/templates/stock/adjust.html`

**Context to paste:** `app/services/stock_service.py`, `app/routers/stock.py`

**Prompt:**

```
[Paste app/services/stock_service.py and the existing app/routers/stock.py above.]

Extend the stock router with three more operations.

1. Stock Out (manual goods issue):
   - GET/POST /stock/out
   - Form: item, warehouse, quantity, reference_number, notes
   - Calls apply_movement(movement_type="adjustment_out", reference_type="manual_stock_out")

2. Stock Transfer (between warehouses):
   - GET/POST /stock/transfer
   - Form: item, source_warehouse, destination_warehouse, quantity, notes
   - In a single DB transaction: apply_movement(transfer_out) on source THEN apply_movement(transfer_in) on destination. If either fails, rollback. Use db.begin() or wrap in try/except with db.rollback().

3. Stock Adjustment (correction after physical count):
   - GET/POST /stock/adjust
   - Form: item, warehouse, new_quantity (the count result), reason (Text), notes
   - Compute delta = new_quantity - current_balance. If delta > 0, apply adjustment_in. If delta < 0, apply adjustment_out (with abs(delta)). If 0, skip.

For each: validate inputs, on error re-render form with alert, on success redirect to /stock with a green flash.

Use Pydantic schemas (StockOutCreate, StockTransferCreate, StockAdjustCreate) following the same pattern.

Return updated router, three new templates, and updated schemas file.
```

---

# Phase 5 — Purchase Orders

## Task 21: PO creation service `[hard]`

**Output files:** `app/schemas/purchase.py`, `app/services/purchase_service.py`

**Context to paste:** `app/models/purchase.py`, `app/models/item.py`, `app/models/party.py`, `app/models/warehouse.py`

**Prompt:**

```
[Paste the four models above.]

Build the PO creation service. The tricky part is GST splitting and totals computation.

Schemas (app/schemas/purchase.py):
- POLineCreate: item_id, quantity (Decimal > 0), rate (Decimal >= 0)
- POCreate: supplier_id, warehouse_id, order_date (date, default today), expected_date (Optional), notes (Optional), lines: list[POLineCreate] (min 1 item)
- POLineRead: ...all fields from PurchaseOrderLine with item_code and item_name pulled in
- PORead: ...all fields from PurchaseOrder including supplier_name, warehouse_name, lines

Services (app/services/purchase_service.py):

def generate_po_number(db) -> str:
    - Format: PO-YYYY-NNNN, sequential per financial year (Apr-Mar in India)
    - Determine FY: if month >= 4, year = current_year, else year = current_year - 1. Use FY label like "2025" for Apr-2025 to Mar-2026.
    - Count existing POs in this FY + 1, zero-pad to 4 digits.

def create_purchase_order(db, data: POCreate, created_by: str | None) -> PurchaseOrder:
    - Generate po_number.
    - Load supplier; determine intra-state vs inter-state: compare supplier.state_code with warehouse.state_code.
    - For each line: load item, snapshot gst_rate from item, compute amount = quantity * rate.
      - If intra-state: cgst = amount * (gst_rate/2/100), sgst = same, igst = 0.
      - If inter-state: igst = amount * (gst_rate/100), cgst = sgst = 0.
      - Round each tax to 2 decimals (Decimal quantize to "0.01" with ROUND_HALF_UP).
      - line.total_amount = amount + cgst + sgst + igst.
    - Sum lines into PO totals.
    - status="draft". Commit, return PO.

def list_purchase_orders(db, *, status=None, supplier_id=None, limit=50) -> list[PurchaseOrder]:
    ...

def get_purchase_order(db, po_id) -> PurchaseOrder | None: ...

def approve_purchase_order(db, po_id) -> PurchaseOrder:
    - Only if status="draft". Set status="approved". Commit.

def cancel_purchase_order(db, po_id) -> PurchaseOrder:
    - Allowed only if status in ("draft", "approved"). Set status="cancelled".

Return both files complete.
```

---

## Task 22: PO API + UI `[hard]`

**Output files:** `app/routers/purchase.py`, `app/templates/purchase/list.html`, `app/templates/purchase/form.html`, `app/templates/purchase/view.html`, update `app/main.py`

**Context to paste:** `app/services/purchase_service.py`, `app/schemas/purchase.py`

**Prompt:**

```
[Paste app/services/purchase_service.py and app/schemas/purchase.py above.]

Build the PO router with API + HTML.

API:
- POST /api/purchase-orders -> create_purchase_order, returns PORead
- GET  /api/purchase-orders -> list with optional ?status= and ?supplier_id=
- GET  /api/purchase-orders/{id} -> PORead
- POST /api/purchase-orders/{id}/approve
- POST /api/purchase-orders/{id}/cancel

HTML:
- GET /purchase-orders -> list page (table with PO number, date, supplier name, status badge, total amount, actions)
  - Filter dropdown: status, supplier
  - "New PO" button
- GET /purchase-orders/new -> form with:
  - Supplier dropdown (active suppliers only)
  - Warehouse dropdown
  - Order date (today), expected date
  - A dynamic line items section: a table with "+ Add line" button. Each line row has: item dropdown, qty input, rate input, computed amount (JS, read-only).
  - Bottom totals row: subtotal, CGST, SGST, IGST, total — these are computed server-side after submit; show "—" in the form.
  - Use vanilla JS (no framework) for adding/removing line rows. Lines come back as parallel form arrays: item_id[], quantity[], rate[].
- POST /purchase-orders -> parse the parallel arrays, build POCreate, call service, redirect to /purchase-orders/{id}
- GET /purchase-orders/{id} -> view page showing header info + line items table + status badge + buttons (Approve, Cancel — only when status allows).
- POST /purchase-orders/{id}/approve and /cancel -> call service, redirect back to view.

Register router. Return router and three templates.
```

**Verify:** Create a PO with 3 line items. Check that GST splits correctly for intra-state vs inter-state supplier.

---

## Task 23: Goods receipt against PO `[hard]`

**Output files:** update `app/services/purchase_service.py`, update `app/routers/purchase.py`, `app/templates/purchase/receive.html`

**Context to paste:** existing purchase_service.py, stock_service.py

**Prompt:**

```
[Paste purchase_service.py, stock_service.py above.]

Add "receive goods against a PO" flow.

Service function:

def receive_purchase_order(db, po_id, receipts: list[dict], created_by: str | None) -> PurchaseOrder:
    - receipts is a list of {po_line_id: int, receive_quantity: Decimal}.
    - PO status must be "approved" or "partially_received".
    - For each receipt:
      - Find the PO line. Check receive_quantity > 0 and (line.received_quantity + receive_quantity) <= line.quantity.
      - Call stock_service.apply_movement(item, warehouse=po.warehouse_id, movement_type="purchase_receipt", quantity=receive_quantity, reference_type="purchase_order", reference_id=po.id, reference_number=po.po_number, created_by=created_by)
      - line.received_quantity += receive_quantity
    - Recompute PO status: if all lines fully received -> "received"; if some -> "partially_received".
    - Commit. Return PO.

Router:
- GET /purchase-orders/{id}/receive -> form: lists each PO line with received-to-date, remaining, and a "qty to receive now" input (default 0). Disabled if status is not approvable.
- POST /purchase-orders/{id}/receive -> parse, call service, redirect to view page with success flash.

Template app/templates/purchase/receive.html: standard table layout, submit button "Confirm Receipt".

Return the updated service + router and the new template.
```

**Verify:** Approve a PO, receive part of it. Check that stock balance increased. Receive the rest. Confirm PO status becomes "received".

---

# Phase 6 — Sales Orders

## Task 24: SO end-to-end `[hard]`

**Output files:** `app/schemas/sales.py`, `app/services/sales_service.py`, `app/routers/sales.py`, `app/templates/sales/list.html`, `app/templates/sales/form.html`, `app/templates/sales/view.html`, `app/templates/sales/dispatch.html`, update `app/main.py`

**Context to paste:** purchase service and router (as a template), sales models, stock service

**Prompt:**

```
[Paste app/services/purchase_service.py, app/routers/purchase.py, app/models/sales.py, app/services/stock_service.py above.]

Build the Sales Order flow — mirror the PO flow.

Differences from PO:
- Number format SO-YYYY-NNNN
- Status: draft -> approved -> partially_dispatched -> dispatched -> cancelled
- Dispatch (not receipt) — uses movement_type="sales_dispatch", reduces stock from the SO's warehouse
- GST: place-of-supply is the CUSTOMER's state. If customer.state_code == warehouse.state_code (intra-state) -> CGST+SGST. Else (inter-state) -> IGST.
- Dispatch validation: cannot dispatch more than ordered, cannot dispatch if insufficient stock at warehouse.

Build:
- Schemas: SOLineCreate, SOCreate, SOLineRead, SORead
- Services: generate_so_number, create_sales_order, list_sales_orders, get_sales_order, approve_sales_order, cancel_sales_order, dispatch_sales_order (receipts -> dispatches structure)
- Router: API endpoints + HTML pages (list, form, view, dispatch)
- Templates following the same pattern as POs

Register the router. Return all files.
```

**Verify:** Create a customer in Maharashtra (same state as warehouse) and one in Karnataka. Create an SO to each. Confirm CGST+SGST on the first, IGST on the second.

---

# Phase 7 — Reports

## Task 25: Stock balance report `[medium]`

**Output files:** `app/routers/reports.py`, `app/templates/reports/stock_balance.html`, update `app/main.py`

**Context to paste:** `app/services/stock_service.py`

**Prompt:**

```
[Paste app/services/stock_service.py above.]

Create the reports module. First report: stock balance.

Router file app/routers/reports.py.

GET /reports -> simple landing page (app/templates/reports/index.html) with links to:
- Stock Balance
- Stock Ledger (we'll build next)
- Reorder Report
- GST Purchase Summary
- GST Sales Summary

GET /reports/stock-balance:
- Query params: warehouse_id (optional, default: all), category (optional), only_below_reorder (bool)
- Table columns: Item Code, Item Name, Category, Warehouse, Quantity, UoM, Reorder Point, Status (OK / LOW)
- Status is LOW (red badge) if reorder_point set and quantity < reorder_point.
- Filter form at top.
- Bottom: CSV download link (GET /reports/stock-balance?format=csv with same filters)

When format=csv, return a StreamingResponse with media_type="text/csv" and Content-Disposition attachment.

Templates: index.html (landing) and stock_balance.html (the report).

Register the router. Return all files.
```

---

## Task 26: Stock ledger (movement history) `[medium]`

**Output files:** add route to `app/routers/reports.py`, `app/templates/reports/stock_ledger.html`

**Prompt:**

```
[Paste app/routers/reports.py and app/models/stock.py above.]

Add a stock ledger report — per-item, per-warehouse, chronological list of every movement.

GET /reports/stock-ledger:
- Required query params: item_id, warehouse_id
- Optional: from_date, to_date (default last 30 days)
- Form at top with item dropdown, warehouse dropdown, date range.
- Below: running-balance ledger table. Columns: Date, Movement Type (with friendly label and color), Reference (e.g. "PO-2025-0001"), Quantity In, Quantity Out, Running Balance, Notes.
- Opening balance row at top (balance as of from_date - 1).
- Closing balance row at bottom.

To compute running balance: walk movements in date order, accumulate.
Opening balance = sum of all incoming - outgoing movements before from_date.

Add a CSV export variant too.

Return updated router and new template.
```

---

## Task 27: Reorder + GST reports `[medium]`

**Output files:** add to `app/routers/reports.py`, `app/templates/reports/reorder.html`, `app/templates/reports/gst_purchase.html`, `app/templates/reports/gst_sales.html`

**Prompt:**

```
[Paste app/routers/reports.py, app/models/purchase.py, app/models/sales.py above.]

Add three reports.

1. Reorder Report — GET /reports/reorder
   - Lists items where any warehouse balance is below reorder_point.
   - Columns: Item Code, Name, Current Stock (sum across warehouses), Reorder Point, Suggested Order Qty (= max_stock - current, if max_stock set, else min_stock * 2).
   - CSV export.

2. GST Purchase Summary — GET /reports/gst-purchase
   - Required query params: from_date, to_date (default current month).
   - Lists all approved/received POs in range.
   - Columns: PO Number, Date, Supplier Name, Supplier GSTIN, Taxable Amount, CGST, SGST, IGST, Total.
   - Footer row with totals.
   - CSV export — formatted to be useful for GSTR-2 filing later.

3. GST Sales Summary — GET /reports/gst-sales
   - Same shape but for dispatched SOs (status partially_dispatched/dispatched).
   - Columns include customer name, customer GSTIN, place of supply (customer state).
   - Footer totals.
   - CSV export.

Return updated router and three new templates.
```

---

# Phase 8 — Polish

## Task 28: Simple auth (login + session) `[hard]`

**Output files:** `app/services/auth_service.py`, `app/routers/auth.py`, `app/templates/auth/login.html`, update `app/main.py` (add SessionMiddleware), and add a `current_user` dependency

**Context to paste:** `app/models/user.py`

**Prompt:**

```
[Paste app/models/user.py above.]

Add session-based authentication.

1. Install SessionMiddleware in app/main.py:
   from starlette.middleware.sessions import SessionMiddleware
   app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

2. app/services/auth_service.py:
   - authenticate(db, username, password) -> User | None
   - get_user_by_username(db, username) -> User | None

3. app/routers/auth.py:
   - GET /login -> render login form
   - POST /login -> validate credentials; on success store user_id and username in request.session, redirect to /; on failure re-render with error.
   - GET /logout -> clear session, redirect to /login

4. Dependency in app/services/auth_service.py:
   def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
       - Read request.session.get("user_id"); if None or user not found, raise HTTPException(303, headers={"Location": "/login"}) — redirect, not 401, since this is a browser app.
   def require_admin(user = Depends(get_current_user)) -> User:
       - Raise 403 if user.role != "admin"

5. Apply Depends(get_current_user) to ALL existing routers that mutate data. The /login route is public.

6. Template app/templates/auth/login.html — Bootstrap centered form. Show error if present.

7. In base.html, add a navbar dropdown on the right showing the username and a "Logout" link.

Return all files. Update main.py to register the auth router and middleware.
```

**Verify:** `admin / admin123` logs in. Logout works. Trying to visit /items without logging in redirects to /login.

---

## Task 29: User management `[medium]`

**Output files:** `app/schemas/user.py`, `app/services/user_service.py`, `app/routers/users.py`, `app/templates/users/list.html`, `app/templates/users/form.html`

**Context to paste:** `app/models/user.py`, the parties CRUD as a style reference

**Prompt:**

```
[Paste app/models/user.py and one of the parties templates above.]

Build user CRUD, admin-only.

Schemas: UserCreate (username, password, full_name, role), UserUpdate (full_name, role, is_active, optional new_password), UserRead.

Services: create_user (hash password before save), update_user, list_users, deactivate_user, change_password.

Router: /users (list), /users/new (form), /users/{id}/edit (form), /users/{id}/deactivate
- All routes use Depends(require_admin).
- New password fields are optional on edit; if blank, keep existing password.

Templates following the existing pattern. Register the router.
```

---

## Task 30: CSV import for items `[medium]`

**Output files:** `app/routers/import_data.py`, `app/templates/import/items.html`, update navbar

**Prompt:**

```
[Paste app/services/item_service.py above.]

Add a CSV import for items.

GET /import/items -> page with:
- A "Download template" link that returns a CSV with the right headers.
- A file upload form.

POST /import/items:
- Parse uploaded CSV (use Python's csv.DictReader).
- For each row: create ItemCreate, attempt create_item.
- Track successes, failures (with row number and error).
- Re-render the page with a summary: "N imported, M failed" plus a table of failures.

Template app/templates/import/items.html: file input, drag-and-drop optional, results section.

Required CSV columns: code, name, description, hsn_code, unit_of_measure, gst_rate, category, reorder_point, min_stock, max_stock, purchase_price, sale_price.

Add a "Import" link to the navbar.

Return the new router, template, and updated base.html.
```

---

# Final validation

Once all tasks are complete, run this smoke test manually:

- [ ] Login as `admin`
- [ ] Create one new item via UI
- [ ] Import 5 items via CSV
- [ ] Add 1 supplier (Maharashtra) and 1 customer (Karnataka)
- [ ] Create a PO with 2 line items for the supplier
- [ ] Approve the PO
- [ ] Receive partial quantity (1 line fully, 1 line 50%)
- [ ] Verify stock balance increased on the receipt warehouse
- [ ] Create an SO for the Karnataka customer for 1 of the received items
- [ ] Approve and dispatch the SO
- [ ] Verify stock balance decreased
- [ ] Check stock ledger shows both movements with running balance
- [ ] Check GST Purchase Summary shows the PO with CGST+SGST (intra-state with MH supplier and MH warehouse)
- [ ] Check GST Sales Summary shows the SO with IGST (inter-state with KA customer)
- [ ] Logout, try to visit /items, confirm redirect to login

If all 14 pass: you have a working v1.

---

# What's deliberately NOT in v1

These are real MSME needs but they add complexity that's worth deferring until v1 is stable:

| Feature | Why deferred |
|---|---|
| Bill of Materials (BOM) and production orders | Significant data model addition; needed only when you start tracking conversion of RM → FG explicitly |
| Batch / lot / serial number tracking | Industry-specific; adds traceability complexity |
| E-invoice / E-way bill (IRN, QR codes) | Regulatory integration via NIC portal; can be added when turnover crosses the threshold |
| Multi-currency | Most MSMEs operate INR-only |
| Multi-company / multi-branch | v1 is single tenant |
| GSTR-1 / GSTR-3B JSON export | Once GST reports are stable, generate the GSTN-compliant JSON |
| Email/SMS alerts on low stock | Notification layer can come later |
| Mobile app | The web UI is responsive enough; native app is overkill until you have it in users' hands |
| Barcode / QR scanning | High value-add but needs camera/scanner integration |
| Dashboards with charts | Bootstrap cards are enough for v1; add Chart.js later |
| Permissions per route (granular RBAC) | v1 has 3 hard-coded roles (admin/manager/operator) checked at the router |

Pick the next 2–3 to build in v2 based on what your actual users complain about first.
