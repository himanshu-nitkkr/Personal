"""
Pay-on-Dispatch — Unit Economics Model Generator
=================================================

Generates a multi-sheet Excel model for the Pay-on-Dispatch business:
  - README             : how the model is built and how to use it
  - Assumptions        : every lever in one place
  - Cohort Engine      : month-by-month for 60 months (factories, originations,
                         live book, revenue/cost/EBITDA)
  - Annual P&L         : 5-year summary
  - Capital Plan       : equity raises, cash position, FLDG collateral
  - Path to 500Cr AUM  : milestone tracker
  - Scenarios          : Base / Upside / Downside side-by-side

Run:   python projectz/scripts/gen_pod_unit_economics.py
Out:   projectz/data/PoD_Unit_Economics_Model.xlsx

All assumptions live in the ASSUMPTIONS dict at the top of this file. Edit those
values and re-run to flex the model.

Currency conventions:
  * Monthly figures shown in Rs Lakh (1 Lakh = 1,00,000)
  * Annual figures shown in Rs Crore (1 Cr = 100 Lakh = 1,00,00,000)
  * SaaS subscription stored in absolute Rupees per factory per month
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

# ---------------------------------------------------------------------------
# ASSUMPTIONS
# ---------------------------------------------------------------------------
# These are the BASE-case inputs. Scenarios apply multipliers on top.
ASSUMPTIONS = {
    # --- Origination volume ---
    "tenor_days": 75,
    "invoices_per_factory_per_month": 4,
    # Avg invoice ticket grows as we move from small factories -> mid factories
    "avg_ticket_lakh_start": 10,        # Rs Lakh in Month 0
    "avg_ticket_lakh_end": 20,          # Rs Lakh by Month 60

    # --- Phase 1 (Months 0-18) : SaaS + DSA ---
    # We are a sourcing channel for a partner NBFC. They take all credit risk;
    # we earn an origination fee per disbursal.
    "dsa_origination_fee_pct": 0.012,   # 1.2% of invoice value, paid by partner

    # --- Phase 2/3 (Months 18+) : FLDG with regulated lender ---
    # We set the borrower price; lender takes hurdle yield; we keep spread + fees.
    "borrower_discount_pct": 0.025,     # 2.5% discount on 75-day invoice (~12.2% annualized)
    "lender_cost_of_capital_phase2": 0.100,  # 10.0% annualized hurdle (early FLDG partner)
    "lender_cost_of_capital_phase3": 0.085,  # 8.5% as track record builds
    "fldg_servicing_fee_pct": 0.005,    # 0.5% of invoice as servicing fee
    "fldg_collateral_pct": 0.05,        # 5% of live book parked as collateral (RBI cap)

    # --- SaaS subscription ---
    "saas_per_factory_per_month_inr": 5000,  # Rs per factory per month

    # --- Default rates ---
    # MSME B2B trade finance with verified A-tier-buyer receivables: industry NPAs
    # at Drip Capital, Cashflo, Mintifi sit at 0.3-0.6% on origination. We model
    # conservatively at 0.6% in Phase 2 (early underwriting) and IMPROVE to 0.5%
    # in Phase 3 as data flywheel matures. Defaults should fall, not rise.
    "default_rate_phase1_dsa": 0.0,     # Partner bears credit risk; we don't book provisions
    "default_rate_phase2": 0.006,       # 0.6% on origination volume
    "default_rate_phase3": 0.005,       # 0.5% as data flywheel improves underwriting

    # --- Factory ramp curve: (month, paying-factory count) ---
    # Conservative ramp: Y5 = 5,500 factories ~= 0.05% of MSMEs, ~3-5% of
    # eligible mid-corporate factories. At avg Rs5Cr/yr origination per factory,
    # this delivers ~Rs28K Cr Y5 origination volume = ~3% of addressable SOM.
    "factory_ramp": [
        (0, 0), (3, 20), (6, 50), (9, 100), (12, 200),
        (18, 500), (24, 1000), (30, 1700), (36, 2500),
        (42, 3300), (48, 4000), (54, 4800), (60, 5500),
    ],

    # --- Team ramp: (month, headcount) ---
    "team_ramp": [
        (0, 6), (6, 8), (12, 15), (18, 22),
        (24, 32), (30, 45), (36, 60),
        (42, 75), (48, 90), (54, 105), (60, 120),
    ],
    "avg_cost_per_person_lakh_per_year": 18,  # Blended (engineering + sales + credit ops + leadership)

    # --- Tech & infra ---
    "tech_base_lakh_per_month": 2,
    "tech_per_1000_factories_lakh_per_month": 1,

    # --- Sales & Marketing ---
    "sm_pct_of_revenue": 0.18,          # Variable
    "sm_min_lakh_per_month": 5,         # Floor

    # --- G&A ---
    "ga_pct_of_revenue": 0.10,          # Variable
    "ga_min_lakh_per_month": 4,         # Floor

    # --- Phase boundaries ---
    "phase1_end_month": 18,             # SaaS + DSA
    "phase2_end_month": 48,             # FLDG scale (then NBFC prep beyond)

    # --- Capital raises: (month, amount_in_cr, label, post_money_cr) ---
    # Capital is sized to fund FLDG collateral as the book grows. At 5% FLDG,
    # a Rs10K Cr book locks Rs500 Cr in collateral. Plus working capital.
    "capital_raises": [
        (0, 4, "Seed", 24),
        (12, 25, "Pre-A", 130),
        (24, 60, "Series A", 380),
        (32, 150, "Series B", 1150),
        (44, 350, "Series C", 3500),
    ],
}

# ---------------------------------------------------------------------------
# SCENARIOS
# ---------------------------------------------------------------------------
SCENARIOS = {
    "Base": {
        "factory_ramp_multiplier": 1.0,
        "default_rate_multiplier": 1.0,
        "discount_multiplier": 1.0,
    },
    "Upside": {
        "factory_ramp_multiplier": 1.25,    # 25% faster MSME acquisition
        "default_rate_multiplier": 0.75,    # better underwriting
        "discount_multiplier": 1.05,        # slightly better pricing
    },
    "Downside": {
        "factory_ramp_multiplier": 0.65,    # slower acquisition
        "default_rate_multiplier": 1.6,     # cyclical defaults
        "discount_multiplier": 0.92,        # competition compresses pricing
    },
}

# ---------------------------------------------------------------------------
# STYLING HELPERS
# ---------------------------------------------------------------------------
NAVY = "1F3864"
DARK_BLUE = "2E5597"
BLUE = "4472C4"
LIGHT_BLUE = "D9E1F2"
LIGHT_GREEN = "E2EFDA"
LIGHT_YELLOW = "FFF2CC"
LIGHT_GREY = "F2F2F2"
RED = "C00000"
GREEN = "548235"

THIN = Side(style="thin", color="BFBFBF")
BORDER_ALL = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

WHITE_BOLD = Font(bold=True, color="FFFFFF", size=11)
WHITE_TITLE = Font(bold=True, color="FFFFFF", size=14)
HEADER_FILL = PatternFill(start_color=BLUE, end_color=BLUE, fill_type="solid")
TITLE_FILL = PatternFill(start_color=NAVY, end_color=NAVY, fill_type="solid")
SECTION_FILL = PatternFill(start_color=DARK_BLUE, end_color=DARK_BLUE, fill_type="solid")
INPUT_FILL = PatternFill(start_color=LIGHT_YELLOW, end_color=LIGHT_YELLOW, fill_type="solid")
OUTPUT_FILL = PatternFill(start_color=LIGHT_GREEN, end_color=LIGHT_GREEN, fill_type="solid")
ALT_FILL = PatternFill(start_color=LIGHT_GREY, end_color=LIGHT_GREY, fill_type="solid")

CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)
RIGHT = Alignment(horizontal="right", vertical="center")

FMT_LAKH = '_-* #,##0.0_-;[Red]-* #,##0.0_-;_-* "-"??_-;_-@_-'
FMT_CR = '_-* #,##0.00_-;[Red]-* #,##0.00_-;_-* "-"??_-;_-@_-'
FMT_PCT = "0.0%"
FMT_INT = "#,##0"
FMT_INR = '"₹"#,##0'


def set_col_widths(ws: Worksheet, widths: list[int]) -> None:
    for idx, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w


def write_title_row(ws: Worksheet, row: int, title: str, span: int) -> None:
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)
    cell = ws.cell(row=row, column=1, value=title)
    cell.font = WHITE_TITLE
    cell.fill = TITLE_FILL
    cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[row].height = 28


def write_section_row(ws: Worksheet, row: int, title: str, span: int) -> None:
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)
    cell = ws.cell(row=row, column=1, value=title)
    cell.font = WHITE_BOLD
    cell.fill = SECTION_FILL
    cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[row].height = 22


def write_header_row(ws: Worksheet, row: int, headers: list[str]) -> None:
    for col, h in enumerate(headers, 1):
        c = ws.cell(row=row, column=col, value=h)
        c.font = WHITE_BOLD
        c.fill = HEADER_FILL
        c.alignment = CENTER
        c.border = BORDER_ALL
    ws.row_dimensions[row].height = 36


# ---------------------------------------------------------------------------
# RAMP / INTERPOLATION
# ---------------------------------------------------------------------------
def interpolate(curve: list[tuple[int, float]], x: int) -> float:
    """Piece-wise linear interpolation. curve is sorted (month, value) tuples."""
    if x <= curve[0][0]:
        return float(curve[0][1])
    if x >= curve[-1][0]:
        return float(curve[-1][1])
    for i in range(len(curve) - 1):
        x0, y0 = curve[i]
        x1, y1 = curve[i + 1]
        if x0 <= x <= x1:
            if x1 == x0:
                return float(y0)
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return float(curve[-1][1])


def avg_ticket_lakh(month: int, a: dict) -> float:
    return a["avg_ticket_lakh_start"] + (a["avg_ticket_lakh_end"] - a["avg_ticket_lakh_start"]) * (month / 60)


def phase_for_month(month: int, a: dict) -> str:
    if month < a["phase1_end_month"]:
        return "Phase 1: SaaS + DSA"
    if month < a["phase2_end_month"]:
        return "Phase 2: FLDG Scale"
    return "Phase 3: NBFC Prep"


def mode_for_month(month: int, a: dict) -> str:
    return "DSA" if month < a["phase1_end_month"] else "FLDG"


def default_rate(month: int, a: dict) -> float:
    if month < a["phase1_end_month"]:
        return a["default_rate_phase1_dsa"]
    if month < a["phase2_end_month"]:
        return a["default_rate_phase2"]
    return a["default_rate_phase3"]


def cost_of_capital(month: int, a: dict) -> float:
    if month < a["phase2_end_month"]:
        return a["lender_cost_of_capital_phase2"]
    return a["lender_cost_of_capital_phase3"]


# ---------------------------------------------------------------------------
# CORE MODEL
# ---------------------------------------------------------------------------
@dataclass
class MonthRow:
    month: int
    quarter: int
    year: int
    phase: str
    mode: str
    factories: float
    avg_ticket_lakh: float
    invoices: float
    origination_lakh: float
    live_book_lakh: float
    # Revenue components (Rs Lakh)
    rev_dsa_origination: float
    rev_nim: float
    rev_servicing: float
    rev_saas: float
    rev_total: float
    # Cost components (Rs Lakh)
    cost_people: float
    cost_tech: float
    cost_sm: float
    cost_ga: float
    cost_fldg_provisions: float
    cost_total: float
    # Profitability
    ebitda: float
    # Capital
    fldg_collateral_lakh: float
    equity_raised_cr: float
    equity_label: str
    cash_balance_cr: float
    # Defaults summary
    default_rate: float
    cost_of_capital: float


def build_model(assumptions: dict, scenario: dict) -> list[MonthRow]:
    """Build 61-month (0..60) cohort model."""
    a = assumptions
    s = scenario

    # Apply scenario adjustments
    factory_mult = s["factory_ramp_multiplier"]
    default_mult = s["default_rate_multiplier"]
    discount_mult = s["discount_multiplier"]

    rows: list[MonthRow] = []
    origination_history: list[float] = []  # Track origination per month for live book

    cash_balance_cr = 0.0
    equity_lookup = {month: (amount, label) for month, amount, label, _ in a["capital_raises"]}

    for m in range(0, 61):
        phase = phase_for_month(m, a)
        mode = mode_for_month(m, a)
        factories = max(0.0, interpolate(a["factory_ramp"], m) * factory_mult)
        ticket = avg_ticket_lakh(m, a)
        invoices = factories * a["invoices_per_factory_per_month"]
        origination = invoices * ticket  # Rs Lakh
        origination_history.append(origination)

        # Live book: rolling sum of last 'tenor' days of originations
        # Approx: live book = origination[m] + origination[m-1] + 0.5 * origination[m-2]
        # Captures 75-day tenor in monthly buckets
        live_book = (
            origination_history[m]
            + (origination_history[m - 1] if m >= 1 else 0.0)
            + 0.5 * (origination_history[m - 2] if m >= 2 else 0.0)
        )

        # ----- REVENUE -----
        rev_dsa = 0.0
        rev_nim = 0.0
        rev_servicing = 0.0

        if mode == "DSA":
            rev_dsa = origination * a["dsa_origination_fee_pct"]
        else:
            # NIM = live_book * (gross_yield_annual - cost_of_capital_annual) / 12
            gross_yield_annual = a["borrower_discount_pct"] * discount_mult * (365.0 / a["tenor_days"])
            coc_annual = cost_of_capital(m, a)
            spread_annual = max(0.0, gross_yield_annual - coc_annual)
            rev_nim = live_book * spread_annual / 12.0
            rev_servicing = origination * a["fldg_servicing_fee_pct"]

        rev_saas = factories * a["saas_per_factory_per_month_inr"] / 100000.0  # Rs to Lakh
        rev_total = rev_dsa + rev_nim + rev_servicing + rev_saas

        # ----- COSTS -----
        team = interpolate(a["team_ramp"], m)
        cost_people = team * a["avg_cost_per_person_lakh_per_year"] / 12.0
        cost_tech = a["tech_base_lakh_per_month"] + (factories / 1000.0) * a["tech_per_1000_factories_lakh_per_month"]
        cost_sm = max(rev_total * a["sm_pct_of_revenue"], a["sm_min_lakh_per_month"])
        cost_ga = max(rev_total * a["ga_pct_of_revenue"], a["ga_min_lakh_per_month"])

        # FLDG provisions: only in Phase 2/3, applied on origination at the time of origination
        if mode == "FLDG":
            cost_fldg = origination * default_rate(m, a) * default_mult
        else:
            cost_fldg = 0.0

        cost_total = cost_people + cost_tech + cost_sm + cost_ga + cost_fldg
        ebitda = rev_total - cost_total

        # FLDG collateral lock-up (capital tied up, NOT a P&L item)
        fldg_collateral = live_book * a["fldg_collateral_pct"] if mode == "FLDG" else 0.0

        # ----- CAPITAL -----
        equity_raised, equity_label = equity_lookup.get(m, (0.0, ""))
        # Cash balance: prev + raise - burn (ebitda is monthly Lakh; convert to Cr)
        ebitda_cr = ebitda / 100.0
        # Capital tied up in FLDG: ramp the collateral monthly
        prev_collateral_cr = (rows[-1].fldg_collateral_lakh / 100.0) if rows else 0.0
        cur_collateral_cr = fldg_collateral / 100.0
        delta_collateral_cr = cur_collateral_cr - prev_collateral_cr  # additional cash locked
        cash_balance_cr = cash_balance_cr + equity_raised + ebitda_cr - delta_collateral_cr

        rows.append(MonthRow(
            month=m,
            quarter=(m // 3) + 1,
            year=(m // 12) + 1,
            phase=phase,
            mode=mode,
            factories=factories,
            avg_ticket_lakh=ticket,
            invoices=invoices,
            origination_lakh=origination,
            live_book_lakh=live_book,
            rev_dsa_origination=rev_dsa,
            rev_nim=rev_nim,
            rev_servicing=rev_servicing,
            rev_saas=rev_saas,
            rev_total=rev_total,
            cost_people=cost_people,
            cost_tech=cost_tech,
            cost_sm=cost_sm,
            cost_ga=cost_ga,
            cost_fldg_provisions=cost_fldg,
            cost_total=cost_total,
            ebitda=ebitda,
            fldg_collateral_lakh=fldg_collateral,
            equity_raised_cr=equity_raised,
            equity_label=equity_label,
            cash_balance_cr=cash_balance_cr,
            default_rate=default_rate(m, a) * default_mult if mode == "FLDG" else 0.0,
            cost_of_capital=cost_of_capital(m, a) if mode == "FLDG" else 0.0,
        ))

    return rows


# ---------------------------------------------------------------------------
# SHEET WRITERS
# ---------------------------------------------------------------------------
def write_readme(wb: Workbook) -> None:
    ws = wb.active
    ws.title = "README"
    set_col_widths(ws, [2, 28, 90])

    write_title_row(ws, 1, "  Pay-on-Dispatch — Unit Economics Model", 4)
    ws.cell(row=3, column=2, value="Purpose").font = Font(bold=True, size=12)
    ws.cell(row=3, column=3, value=(
        "60-month unit economics model for the Pay-on-Dispatch business. Tracks factory "
        "acquisition, origination flow, live book, revenue mix, cost structure, and capital "
        "needs across three phases: SaaS+DSA -> FLDG Scale -> NBFC Prep."
    )).alignment = LEFT_WRAP

    ws.cell(row=5, column=2, value="How to read").font = Font(bold=True, size=12)
    notes = [
        "1. Assumptions sheet holds every lever. Yellow-shaded cells are inputs.",
        "2. Cohort Engine is the month-by-month engine. All other sheets aggregate from here.",
        "3. Annual P&L summarizes 5 years for investor/board view.",
        "4. Capital Plan shows cash balance, equity raises, FLDG collateral lock-up.",
        "5. Path to 500Cr AUM is the milestone tracker.",
        "6. Scenarios sheet shows Base / Upside / Downside outcomes side-by-side.",
        "7. All monthly figures in Rs Lakh. All annual rollups in Rs Crore.",
    ]
    for i, n in enumerate(notes):
        ws.cell(row=6 + i, column=3, value=n).alignment = LEFT_WRAP

    ws.cell(row=15, column=2, value="Currency").font = Font(bold=True, size=12)
    ws.cell(row=15, column=3, value="Rs L = 1,00,000  |  Rs Cr = 100 Lakh = 1,00,00,000").alignment = LEFT_WRAP

    ws.cell(row=17, column=2, value="Phases").font = Font(bold=True, size=12)
    phases = [
        "Phase 1 (M0-M18) - SaaS + DSA: We are a sourcing channel for a partner NBFC. They fund 100%, take all credit risk. We earn a 1.2% origination fee + Rs5K/factory/mo SaaS.",
        "Phase 2 (M18-M48) - FLDG Scale: We move to RBI's Default-Loss-Guarantee structure. We park 5% first-loss collateral; partner lender funds 100%; we keep NIM (gross yield - lender hurdle) + 0.3% servicing.",
        "Phase 3 (M48+) - NBFC Prep: Continue FLDG with tighter cost of capital (better partner terms). Begin NBFC license process for Year 5+.",
    ]
    for i, p in enumerate(phases):
        ws.cell(row=18 + i, column=3, value=p).alignment = LEFT_WRAP
        ws.row_dimensions[18 + i].height = 36

    ws.cell(row=22, column=2, value="Companion document").font = Font(bold=True, size=12)
    ws.cell(row=22, column=3, value="projectz/docs/Pay_on_Dispatch_Ecosystem_Deep_Dive.md").alignment = LEFT_WRAP

    ws.cell(row=24, column=2, value="To regenerate").font = Font(bold=True, size=12)
    ws.cell(row=24, column=3, value="python projectz/scripts/gen_pod_unit_economics.py").alignment = LEFT_WRAP

    ws.sheet_view.showGridLines = False


def write_assumptions(wb: Workbook, a: dict) -> None:
    ws = wb.create_sheet("Assumptions")
    set_col_widths(ws, [4, 50, 18, 14, 60])

    write_title_row(ws, 1, "  Assumptions (Base Case)", 5)

    sections = [
        ("Origination volume", [
            ("Tenor", a["tenor_days"], "days", "Avg loan tenor (dispatch-to-buyer-payment)"),
            ("Invoices per factory per month", a["invoices_per_factory_per_month"], "count", "Avg billable shipments to A/B-tier buyers per factory per month"),
            ("Avg ticket (Month 0)", a["avg_ticket_lakh_start"], "Rs Lakh", "Starting invoice size (small factories)"),
            ("Avg ticket (Month 60)", a["avg_ticket_lakh_end"], "Rs Lakh", "End-state invoice size (mid-corporate factories)"),
        ]),
        ("Phase 1 — SaaS + DSA (Months 0-18)", [
            ("DSA origination fee", a["dsa_origination_fee_pct"], "%", "Fee paid by partner NBFC per disbursal; we bear 0% credit risk"),
            ("SaaS subscription", a["saas_per_factory_per_month_inr"], "Rs/factory/mo", "Dispatch-to-Cash Cockpit subscription"),
        ]),
        ("Phase 2/3 — FLDG (Months 18+)", [
            ("Borrower discount on invoice", a["borrower_discount_pct"], "%", "All-in discount to factory; this becomes our gross yield"),
            ("Lender cost of capital (Phase 2)", a["lender_cost_of_capital_phase2"], "%", "Hurdle yield demanded by partner lender, annualized"),
            ("Lender cost of capital (Phase 3)", a["lender_cost_of_capital_phase3"], "%", "Better terms once book is seasoned and brand established"),
            ("FLDG servicing fee", a["fldg_servicing_fee_pct"], "%", "Retained on each invoice for collections/servicing"),
            ("FLDG collateral", a["fldg_collateral_pct"], "%", "First-loss cash collateral parked with lender (RBI cap 5%)"),
        ]),
        ("Defaults", [
            ("Default rate — Phase 1 (DSA)", a["default_rate_phase1_dsa"], "%", "Partner bears risk; zero on our P&L"),
            ("Default rate — Phase 2 (FLDG)", a["default_rate_phase2"], "%", "Applied to origination volume; conservative early-stage"),
            ("Default rate — Phase 3 (FLDG)", a["default_rate_phase3"], "%", "IMPROVES vs Phase 2 — data flywheel matures, A-tier buyer mix"),
        ]),
        ("Cost structure", [
            ("Avg cost per person", a["avg_cost_per_person_lakh_per_year"], "Rs Lakh/yr", "Blended (eng + sales + credit ops + leadership)"),
            ("Tech base cost", a["tech_base_lakh_per_month"], "Rs Lakh/mo", "Cloud, software, baseline infra"),
            ("Tech per 1,000 factories", a["tech_per_1000_factories_lakh_per_month"], "Rs Lakh/mo", "Variable infra scaling with volume"),
            ("S&M as % of revenue", a["sm_pct_of_revenue"], "%", "Variable; floor of Rs 5L/mo"),
            ("S&M floor", a["sm_min_lakh_per_month"], "Rs Lakh/mo", "Minimum monthly spend"),
            ("G&A as % of revenue", a["ga_pct_of_revenue"], "%", "Variable; floor of Rs 4L/mo"),
            ("G&A floor", a["ga_min_lakh_per_month"], "Rs Lakh/mo", "Minimum monthly spend"),
        ]),
        ("Phase boundaries", [
            ("Phase 1 ends at month", a["phase1_end_month"], "month", "Transition from DSA to FLDG"),
            ("Phase 2 ends at month", a["phase2_end_month"], "month", "Transition to NBFC prep"),
        ]),
    ]

    row = 3
    for section_name, items in sections:
        write_section_row(ws, row, section_name, 5)
        row += 1
        for label, value, unit, note in items:
            ws.cell(row=row, column=2, value=label).font = Font(bold=False)
            cell = ws.cell(row=row, column=3, value=value)
            cell.fill = INPUT_FILL
            cell.alignment = RIGHT
            if "%" in unit:
                cell.number_format = FMT_PCT
            elif unit in ("Rs Lakh", "Rs Lakh/yr", "Rs Lakh/mo", "Rs Cr"):
                cell.number_format = FMT_LAKH
            elif unit == "Rs/factory/mo":
                cell.number_format = FMT_INR
            else:
                cell.number_format = FMT_INT
            cell.border = BORDER_ALL
            ws.cell(row=row, column=4, value=unit).alignment = CENTER
            ws.cell(row=row, column=5, value=note).alignment = LEFT_WRAP
            row += 1
        row += 1

    # Factory ramp table
    write_section_row(ws, row, "Factory acquisition ramp", 5)
    row += 1
    ws.cell(row=row, column=2, value="Month").font = Font(bold=True)
    ws.cell(row=row, column=3, value="Paying factories").font = Font(bold=True)
    row += 1
    for month, factories in a["factory_ramp"]:
        ws.cell(row=row, column=2, value=month).alignment = RIGHT
        c = ws.cell(row=row, column=3, value=factories)
        c.fill = INPUT_FILL
        c.alignment = RIGHT
        c.number_format = FMT_INT
        row += 1
    row += 1

    # Team ramp table
    write_section_row(ws, row, "Team ramp", 5)
    row += 1
    ws.cell(row=row, column=2, value="Month").font = Font(bold=True)
    ws.cell(row=row, column=3, value="Headcount").font = Font(bold=True)
    row += 1
    for month, team in a["team_ramp"]:
        ws.cell(row=row, column=2, value=month).alignment = RIGHT
        c = ws.cell(row=row, column=3, value=team)
        c.fill = INPUT_FILL
        c.alignment = RIGHT
        c.number_format = FMT_INT
        row += 1
    row += 1

    # Capital plan table
    write_section_row(ws, row, "Capital raises (planned)", 5)
    row += 1
    headers = ["Round", "Month", "Amount (Rs Cr)", "Post-money (Rs Cr)", "Notes"]
    for col, h in enumerate(headers, 1):
        c = ws.cell(row=row, column=col, value=h)
        c.font = Font(bold=True)
        c.fill = ALT_FILL
    row += 1
    raise_notes = {
        "Seed": "Product build, 1 cluster pilot, lender LOI",
        "Pre-A": "Multi-cluster expansion, FLDG go-live",
        "Series A": "FLDG collateral for ~Rs 1,000 Cr book",
        "Series B": "FLDG collateral for ~Rs 3,500 Cr book; second lender",
        "Series C": "NBFC license/acquisition; co-lending; pan-India",
    }
    for month, amount, label, post in a["capital_raises"]:
        ws.cell(row=row, column=1, value=label).font = Font(bold=True)
        ws.cell(row=row, column=2, value=month).alignment = RIGHT
        c = ws.cell(row=row, column=3, value=amount); c.fill = INPUT_FILL; c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=row, column=4, value=post); c.alignment = RIGHT; c.number_format = FMT_LAKH
        ws.cell(row=row, column=5, value=raise_notes.get(label, "")).alignment = LEFT_WRAP
        row += 1

    ws.sheet_view.showGridLines = False


def write_cohort_engine(wb: Workbook, rows: list[MonthRow]) -> None:
    ws = wb.create_sheet("Cohort Engine")
    headers = [
        "Month", "Year", "Phase", "Mode",
        "Factories", "Avg Ticket\n(Rs L)", "Invoices/mo",
        "Origination\n(Rs L)", "Live Book\n(Rs L)",
        "Rev: DSA\nOrig Fee", "Rev: NIM", "Rev: Servicing", "Rev: SaaS",
        "TOTAL\nRevenue",
        "Cost: People", "Cost: Tech", "Cost: S&M", "Cost: G&A",
        "Cost: FLDG\nProvisions",
        "TOTAL\nCost",
        "EBITDA",
        "FLDG\nCollateral\n(Rs L)",
        "Equity\nRaised\n(Rs Cr)",
        "Cash Balance\n(Rs Cr)",
    ]

    set_col_widths(ws, [7, 6, 18, 7, 10, 9, 11, 12, 12,
                       11, 10, 11, 10, 13,
                       11, 10, 10, 10, 11, 12, 11,
                       12, 11, 13])

    write_title_row(ws, 1, "  Cohort Engine — 60 Months", len(headers))
    write_header_row(ws, 3, headers)
    ws.freeze_panes = "E4"

    for i, r in enumerate(rows):
        row = 4 + i
        is_alt = (i % 2 == 1)
        fill = ALT_FILL if is_alt else None

        cells = [
            (r.month, FMT_INT, RIGHT),
            (r.year, FMT_INT, RIGHT),
            (r.phase, None, LEFT_WRAP),
            (r.mode, None, CENTER),
            (round(r.factories, 0), FMT_INT, RIGHT),
            (round(r.avg_ticket_lakh, 1), FMT_LAKH, RIGHT),
            (round(r.invoices, 0), FMT_INT, RIGHT),
            (round(r.origination_lakh, 1), FMT_LAKH, RIGHT),
            (round(r.live_book_lakh, 1), FMT_LAKH, RIGHT),
            (round(r.rev_dsa_origination, 2), FMT_LAKH, RIGHT),
            (round(r.rev_nim, 2), FMT_LAKH, RIGHT),
            (round(r.rev_servicing, 2), FMT_LAKH, RIGHT),
            (round(r.rev_saas, 2), FMT_LAKH, RIGHT),
            (round(r.rev_total, 2), FMT_LAKH, RIGHT),
            (round(r.cost_people, 2), FMT_LAKH, RIGHT),
            (round(r.cost_tech, 2), FMT_LAKH, RIGHT),
            (round(r.cost_sm, 2), FMT_LAKH, RIGHT),
            (round(r.cost_ga, 2), FMT_LAKH, RIGHT),
            (round(r.cost_fldg_provisions, 2), FMT_LAKH, RIGHT),
            (round(r.cost_total, 2), FMT_LAKH, RIGHT),
            (round(r.ebitda, 2), FMT_LAKH, RIGHT),
            (round(r.fldg_collateral_lakh, 1), FMT_LAKH, RIGHT),
            (r.equity_raised_cr if r.equity_raised_cr else None, FMT_LAKH, RIGHT),
            (round(r.cash_balance_cr, 2), FMT_LAKH, RIGHT),
        ]
        for col, (val, fmt, align) in enumerate(cells, 1):
            c = ws.cell(row=row, column=col, value=val)
            if fmt:
                c.number_format = fmt
            c.alignment = align
            c.border = BORDER_ALL
            if fill:
                c.fill = fill
            # Highlight EBITDA in green/red
            if col == 21 and val is not None:
                if val > 0:
                    c.font = Font(color=GREEN, bold=True)
                else:
                    c.font = Font(color=RED)
            # Highlight Total Revenue
            if col == 14:
                c.font = Font(bold=True)
            # Highlight Total Cost
            if col == 20:
                c.font = Font(bold=True)
            # Equity raise highlight
            if col == 23 and val:
                c.fill = PatternFill(start_color=LIGHT_BLUE, end_color=LIGHT_BLUE, fill_type="solid")
                c.font = Font(bold=True, color=NAVY)

    ws.sheet_view.showGridLines = False


def write_annual_pnl(wb: Workbook, rows: list[MonthRow]) -> None:
    ws = wb.create_sheet("Annual P&L")
    set_col_widths(ws, [4, 36, 14, 14, 14, 14, 14])

    write_title_row(ws, 1, "  Annual P&L Summary (Rs Crore unless noted)", 7)
    headers = ["#", "Metric", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5"]
    write_header_row(ws, 3, headers)

    # Aggregate by year
    by_year = {y: [r for r in rows if r.year == y and r.month > 0] for y in range(1, 6)}
    # Year 1 = months 1..12, Year 2 = months 13..24, etc. (month 0 is "pre-launch")

    def avg(seq):
        return sum(seq) / len(seq) if seq else 0.0

    def sum_by_year(attr):
        return {y: sum(getattr(r, attr) for r in by_year[y]) / 100.0 for y in range(1, 6)}  # Lakh -> Cr

    def avg_by_year(attr):
        return {y: avg([getattr(r, attr) for r in by_year[y]]) for y in range(1, 6)}

    def end_of_year(attr, year):
        target_month = year * 12
        for r in rows:
            if r.month == target_month:
                return getattr(r, attr)
        return 0.0

    metrics: list[tuple[str, dict, str, bool]] = []  # (label, values, fmt, is_section)

    metrics.append(("VOLUME METRICS", {}, "", True))
    metrics.append(("Avg paying factories", avg_by_year("factories"), FMT_INT, False))
    metrics.append(("Avg invoices / month", avg_by_year("invoices"), FMT_INT, False))
    metrics.append(("Avg ticket (Rs Lakh)", avg_by_year("avg_ticket_lakh"), FMT_LAKH, False))
    metrics.append(("Originated volume / yr (Rs Cr)", sum_by_year("origination_lakh"), FMT_LAKH, False))
    metrics.append(("Avg live book (Rs Cr)", {y: avg([r.live_book_lakh for r in by_year[y]]) / 100.0 for y in range(1, 6)}, FMT_LAKH, False))

    metrics.append(("REVENUE", {}, "", True))
    metrics.append(("DSA origination fee", sum_by_year("rev_dsa_origination"), FMT_LAKH, False))
    metrics.append(("NIM (FLDG spread)", sum_by_year("rev_nim"), FMT_LAKH, False))
    metrics.append(("Servicing fees", sum_by_year("rev_servicing"), FMT_LAKH, False))
    metrics.append(("SaaS subscription", sum_by_year("rev_saas"), FMT_LAKH, False))
    metrics.append(("Total revenue", sum_by_year("rev_total"), FMT_LAKH, False))

    metrics.append(("COSTS", {}, "", True))
    metrics.append(("People", sum_by_year("cost_people"), FMT_LAKH, False))
    metrics.append(("Tech & infra", sum_by_year("cost_tech"), FMT_LAKH, False))
    metrics.append(("Sales & marketing", sum_by_year("cost_sm"), FMT_LAKH, False))
    metrics.append(("G&A", sum_by_year("cost_ga"), FMT_LAKH, False))
    metrics.append(("FLDG provisions", sum_by_year("cost_fldg_provisions"), FMT_LAKH, False))
    metrics.append(("Total cost", sum_by_year("cost_total"), FMT_LAKH, False))

    metrics.append(("PROFITABILITY", {}, "", True))
    metrics.append(("EBITDA", sum_by_year("ebitda"), FMT_LAKH, False))
    rev_by_year = sum_by_year("rev_total")
    ebitda_by_year = sum_by_year("ebitda")
    margin = {y: (ebitda_by_year[y] / rev_by_year[y] if rev_by_year[y] else 0.0) for y in range(1, 6)}
    metrics.append(("EBITDA margin %", margin, FMT_PCT, False))

    metrics.append(("BALANCE SHEET (end of year)", {}, "", True))
    metrics.append(("Live book (Rs Cr)", {y: end_of_year("live_book_lakh", y) / 100.0 for y in range(1, 6)}, FMT_LAKH, False))
    metrics.append(("FLDG collateral locked (Rs Cr)", {y: end_of_year("fldg_collateral_lakh", y) / 100.0 for y in range(1, 6)}, FMT_LAKH, False))
    metrics.append(("Cash balance (Rs Cr)", {y: end_of_year("cash_balance_cr", y) for y in range(1, 6)}, FMT_LAKH, False))

    row = 4
    counter = 0
    for label, values, fmt, is_section in metrics:
        if is_section:
            write_section_row(ws, row, label, 7)
            row += 1
            continue
        counter += 1
        ws.cell(row=row, column=1, value=counter).alignment = CENTER
        c = ws.cell(row=row, column=2, value=label); c.alignment = LEFT_WRAP
        for i, y in enumerate(range(1, 6), 3):
            cell = ws.cell(row=row, column=i, value=values.get(y, 0))
            cell.number_format = fmt
            cell.alignment = RIGHT
            cell.border = BORDER_ALL
            if "EBITDA" in label and "margin" not in label:
                cell.font = Font(color=GREEN if cell.value and cell.value > 0 else RED, bold=True)
            elif label in ("Total revenue", "Total cost"):
                cell.font = Font(bold=True)
        row += 1

    ws.sheet_view.showGridLines = False


def write_capital_plan(wb: Workbook, rows: list[MonthRow], a: dict) -> None:
    ws = wb.create_sheet("Capital Plan")
    set_col_widths(ws, [4, 30, 14, 14, 14, 14, 14])

    write_title_row(ws, 1, "  Capital Plan & Cash Trajectory", 7)

    write_section_row(ws, 3, "Equity raises", 7)
    headers = ["#", "Round", "Month", "Amount (Rs Cr)", "Post-money (Rs Cr)", "Implied dilution", "Cumulative raised"]
    write_header_row(ws, 4, headers)

    cumulative = 0.0
    for i, (month, amount, label, post) in enumerate(a["capital_raises"], 1):
        cumulative += amount
        dilution = amount / post if post else 0.0
        ws.cell(row=4 + i, column=1, value=i).alignment = CENTER
        ws.cell(row=4 + i, column=2, value=label).font = Font(bold=True)
        c = ws.cell(row=4 + i, column=3, value=month); c.alignment = RIGHT
        c = ws.cell(row=4 + i, column=4, value=amount); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=4 + i, column=5, value=post); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=4 + i, column=6, value=dilution); c.number_format = FMT_PCT; c.alignment = RIGHT
        c = ws.cell(row=4 + i, column=7, value=cumulative); c.number_format = FMT_LAKH; c.alignment = RIGHT

    # Cash trajectory table (quarterly snapshots)
    snapshot_row = 4 + len(a["capital_raises"]) + 3
    write_section_row(ws, snapshot_row, "Cash trajectory (quarterly snapshots)", 7)
    snapshot_row += 1
    snap_headers = ["Quarter", "Month", "Phase", "Origination/yr (Rs Cr)", "Live book (Rs Cr)",
                    "FLDG collateral (Rs Cr)", "Cash balance (Rs Cr)"]
    write_header_row(ws, snapshot_row, snap_headers)
    snapshot_row += 1

    # Annualized origination = monthly origination * 12
    for r in rows:
        if r.month == 0 or r.month % 3 != 0:
            continue
        ws.cell(row=snapshot_row, column=1, value=f"Q{r.quarter}-Y{r.year}").alignment = CENTER
        ws.cell(row=snapshot_row, column=2, value=r.month).alignment = RIGHT
        ws.cell(row=snapshot_row, column=3, value=r.phase).alignment = LEFT_WRAP
        c = ws.cell(row=snapshot_row, column=4, value=r.origination_lakh * 12 / 100.0); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=snapshot_row, column=5, value=r.live_book_lakh / 100.0); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=snapshot_row, column=6, value=r.fldg_collateral_lakh / 100.0); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=snapshot_row, column=7, value=r.cash_balance_cr); c.number_format = FMT_LAKH; c.alignment = RIGHT
        if r.cash_balance_cr < 5:
            c.font = Font(color=RED, bold=True)
        snapshot_row += 1

    # Min cash balance & runway analysis
    min_cash = min(r.cash_balance_cr for r in rows[1:])
    min_cash_month = next(r.month for r in rows[1:] if r.cash_balance_cr == min_cash)
    breakeven_month = next((r.month for r in rows[6:] if r.ebitda > 0), None)

    snapshot_row += 2
    write_section_row(ws, snapshot_row, "Key insights", 7)
    snapshot_row += 1
    insights = [
        ("Minimum cash balance (Rs Cr)", round(min_cash, 2)),
        ("Month of minimum cash", min_cash_month),
        ("EBITDA breakeven month", breakeven_month if breakeven_month else "Not reached in 60mo"),
        ("Total equity raised by Y5 (Rs Cr)", sum(amount for _, amount, _, _ in a["capital_raises"])),
        ("Max FLDG collateral locked (Rs Cr)", round(max(r.fldg_collateral_lakh for r in rows) / 100.0, 2)),
    ]
    for label, value in insights:
        ws.cell(row=snapshot_row, column=2, value=label).font = Font(bold=True)
        c = ws.cell(row=snapshot_row, column=3, value=value)
        c.alignment = RIGHT
        if isinstance(value, (int, float)):
            c.number_format = FMT_LAKH
        snapshot_row += 1

    ws.sheet_view.showGridLines = False


def write_path_to_500cr(wb: Workbook, rows: list[MonthRow]) -> None:
    ws = wb.create_sheet("Path to 500Cr")
    set_col_widths(ws, [4, 28, 14, 14, 14, 14, 14, 14])

    write_title_row(ws, 1, "  Path to Rs 500 Cr AUM (live book milestones)", 8)

    write_section_row(ws, 3, "Milestone hits — when does the live book cross each threshold?", 8)
    headers = ["Threshold (Rs Cr)", "Month", "Quarter", "Phase", "Avg Factories", "Origination/yr (Rs Cr)", "FLDG Collateral (Rs Cr)", "Cash (Rs Cr)"]
    write_header_row(ws, 4, headers)

    thresholds = [50, 100, 250, 500, 1000, 2500, 5000]
    seen = set()
    target_row = 5
    for r in rows:
        live_cr = r.live_book_lakh / 100.0
        for t in thresholds:
            if t in seen:
                continue
            if live_cr >= t:
                ws.cell(row=target_row, column=1, value=t).number_format = FMT_LAKH
                ws.cell(row=target_row, column=1).font = Font(bold=True)
                ws.cell(row=target_row, column=2, value=r.month).alignment = RIGHT
                ws.cell(row=target_row, column=3, value=f"Q{r.quarter}-Y{r.year}").alignment = CENTER
                ws.cell(row=target_row, column=4, value=r.phase).alignment = LEFT_WRAP
                c = ws.cell(row=target_row, column=5, value=round(r.factories, 0)); c.number_format = FMT_INT
                c = ws.cell(row=target_row, column=6, value=r.origination_lakh * 12 / 100.0); c.number_format = FMT_LAKH
                c = ws.cell(row=target_row, column=7, value=r.fldg_collateral_lakh / 100.0); c.number_format = FMT_LAKH
                c = ws.cell(row=target_row, column=8, value=r.cash_balance_cr); c.number_format = FMT_LAKH
                seen.add(t)
                target_row += 1

    not_hit_row = target_row + 1
    not_hit = [t for t in thresholds if t not in seen]
    if not_hit:
        ws.cell(row=not_hit_row, column=1, value="Not reached in 60 months").font = Font(italic=True, color=RED)
        ws.cell(row=not_hit_row, column=2, value=", ".join(f"Rs {t}Cr" for t in not_hit)).alignment = LEFT_WRAP

    # Quarterly book trajectory
    qrow = not_hit_row + 3
    write_section_row(ws, qrow, "Live book trajectory (quarterly)", 8)
    qrow += 1
    write_header_row(ws, qrow, ["Month", "Quarter", "Phase", "Factories", "Live Book (Rs Cr)", "Origination/yr (Rs Cr)", "Revenue/yr (Rs Cr)", "EBITDA/yr (Rs Cr)"])
    qrow += 1

    # Aggregate trailing-12-month for revenue/ebitda
    for r in rows:
        if r.month == 0 or r.month % 3 != 0:
            continue
        # Trailing 12mo
        start = max(0, r.month - 11)
        ttm_rev = sum(rr.rev_total for rr in rows[start:r.month + 1]) / 100.0
        ttm_ebitda = sum(rr.ebitda for rr in rows[start:r.month + 1]) / 100.0

        ws.cell(row=qrow, column=1, value=r.month).alignment = RIGHT
        ws.cell(row=qrow, column=2, value=f"Q{r.quarter}-Y{r.year}").alignment = CENTER
        ws.cell(row=qrow, column=3, value=r.phase).alignment = LEFT_WRAP
        c = ws.cell(row=qrow, column=4, value=round(r.factories, 0)); c.number_format = FMT_INT; c.alignment = RIGHT
        c = ws.cell(row=qrow, column=5, value=r.live_book_lakh / 100.0); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=qrow, column=6, value=r.origination_lakh * 12 / 100.0); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=qrow, column=7, value=ttm_rev); c.number_format = FMT_LAKH; c.alignment = RIGHT
        c = ws.cell(row=qrow, column=8, value=ttm_ebitda); c.number_format = FMT_LAKH; c.alignment = RIGHT
        if ttm_ebitda > 0:
            c.font = Font(color=GREEN, bold=True)
        elif ttm_ebitda < 0:
            c.font = Font(color=RED)
        qrow += 1

    ws.sheet_view.showGridLines = False


def write_scenarios(wb: Workbook, all_models: dict[str, list[MonthRow]]) -> None:
    ws = wb.create_sheet("Scenarios")
    set_col_widths(ws, [4, 36, 14, 14, 14])

    write_title_row(ws, 1, "  Scenario Analysis (Year 5 outcomes)", 5)

    headers = ["#", "Metric", "Downside", "Base", "Upside"]
    write_header_row(ws, 3, headers)

    def end_y5(rows, attr):
        target = next(r for r in rows if r.month == 60)
        return getattr(target, attr)

    def sum_y5(rows, attr):
        return sum(getattr(r, attr) for r in rows if r.year == 5 and r.month > 0) / 100.0  # Lakh -> Cr

    scenario_order = ["Downside", "Base", "Upside"]

    metrics = [
        ("OUTPUT — Year 5", None, None, True),
        ("Paying factories (end Y5)", lambda rows: end_y5(rows, "factories"), FMT_INT, False),
        ("Originated volume Y5 (Rs Cr)", lambda rows: sum_y5(rows, "origination_lakh"), FMT_LAKH, False),
        ("Live book (end Y5, Rs Cr)", lambda rows: end_y5(rows, "live_book_lakh") / 100.0, FMT_LAKH, False),
        ("Y5 Revenue (Rs Cr)", lambda rows: sum_y5(rows, "rev_total"), FMT_LAKH, False),
        ("Y5 EBITDA (Rs Cr)", lambda rows: sum_y5(rows, "ebitda"), FMT_LAKH, False),
        ("Y5 EBITDA margin", lambda rows: (sum_y5(rows, "ebitda") / sum_y5(rows, "rev_total")) if sum_y5(rows, "rev_total") else 0, FMT_PCT, False),
        ("FLDG collateral (end Y5, Rs Cr)", lambda rows: end_y5(rows, "fldg_collateral_lakh") / 100.0, FMT_LAKH, False),
        ("Cash balance (end Y5, Rs Cr)", lambda rows: end_y5(rows, "cash_balance_cr"), FMT_LAKH, False),
        ("CUMULATIVE", None, None, True),
        ("Cumulative origination (Rs Cr)", lambda rows: sum(r.origination_lakh for r in rows if r.month > 0) / 100.0, FMT_LAKH, False),
        ("Cumulative revenue (Rs Cr)", lambda rows: sum(r.rev_total for r in rows if r.month > 0) / 100.0, FMT_LAKH, False),
        ("Cumulative EBITDA (Rs Cr)", lambda rows: sum(r.ebitda for r in rows if r.month > 0) / 100.0, FMT_LAKH, False),
        ("EBITDA breakeven month", lambda rows: next((r.month for r in rows[6:] if r.ebitda > 0), 0), FMT_INT, False),
        ("Min cash (Rs Cr)", lambda rows: min(r.cash_balance_cr for r in rows[1:]), FMT_LAKH, False),
    ]

    row = 4
    counter = 0
    for label, fn, fmt, is_section in metrics:
        if is_section:
            write_section_row(ws, row, label, 5)
            row += 1
            continue
        counter += 1
        ws.cell(row=row, column=1, value=counter).alignment = CENTER
        c = ws.cell(row=row, column=2, value=label); c.alignment = LEFT_WRAP
        for col, scen in zip([3, 4, 5], scenario_order):
            val = fn(all_models[scen])
            cell = ws.cell(row=row, column=col, value=val)
            cell.number_format = fmt
            cell.alignment = RIGHT
            cell.border = BORDER_ALL
            if scen == "Base":
                cell.fill = OUTPUT_FILL
            if "EBITDA" in label and "margin" not in label and "breakeven" not in label:
                if isinstance(val, (int, float)):
                    cell.font = Font(color=GREEN if val > 0 else RED, bold=True)
            if "Min cash" in label and isinstance(val, (int, float)) and val < 5:
                cell.font = Font(color=RED, bold=True)
        row += 1

    # Scenario assumptions table
    row += 2
    write_section_row(ws, row, "Scenario assumptions (vs base)", 5)
    row += 1
    write_header_row(ws, row, ["", "Lever", "Downside", "Base", "Upside"])
    row += 1
    levers = [
        ("Factory acquisition speed", lambda s: f"{s['factory_ramp_multiplier']:.0%}"),
        ("Default rate multiplier", lambda s: f"{s['default_rate_multiplier']:.0%}"),
        ("Discount/pricing multiplier", lambda s: f"{s['discount_multiplier']:.0%}"),
    ]
    for label, fn in levers:
        ws.cell(row=row, column=2, value=label).font = Font(bold=True)
        for col, scen in zip([3, 4, 5], scenario_order):
            ws.cell(row=row, column=col, value=fn(SCENARIOS[scen])).alignment = CENTER
        row += 1

    ws.sheet_view.showGridLines = False


# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------
def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.normpath(os.path.join(here, "..", "data", "PoD_Unit_Economics_Model.xlsx"))

    # Build all three scenarios
    all_models = {name: build_model(ASSUMPTIONS, scen) for name, scen in SCENARIOS.items()}
    base_rows = all_models["Base"]

    wb = Workbook()
    write_readme(wb)
    write_assumptions(wb, ASSUMPTIONS)
    write_cohort_engine(wb, base_rows)
    write_annual_pnl(wb, base_rows)
    write_capital_plan(wb, base_rows, ASSUMPTIONS)
    write_path_to_500cr(wb, base_rows)
    write_scenarios(wb, all_models)

    # Set tab colors
    color_map = {
        "README": NAVY,
        "Assumptions": "FFC000",   # amber for inputs
        "Cohort Engine": BLUE,
        "Annual P&L": GREEN,
        "Capital Plan": "70AD47",
        "Path to 500Cr": "C00000",
        "Scenarios": "7030A0",
    }
    for sheet_name, color in color_map.items():
        if sheet_name in wb.sheetnames:
            wb[sheet_name].sheet_properties.tabColor = color

    wb.save(out_path)
    print(f"Wrote: {out_path}")
    print()

    # Print a quick console summary of the Base case
    print("=" * 70)
    print("BASE CASE — quick summary")
    print("=" * 70)
    for y in range(1, 6):
        year_rows = [r for r in base_rows if r.year == y and r.month > 0]
        rev_cr = sum(r.rev_total for r in year_rows) / 100.0
        ebitda_cr = sum(r.ebitda for r in year_rows) / 100.0
        end = next(r for r in base_rows if r.month == y * 12)
        print(f"Y{y}: factories={int(end.factories):>5}  origination={sum(r.origination_lakh for r in year_rows)/100.0:>8,.1f} Cr  "
              f"book(eoy)={end.live_book_lakh/100.0:>7,.1f} Cr  rev={rev_cr:>6,.1f} Cr  ebitda={ebitda_cr:>+7,.1f} Cr  cash={end.cash_balance_cr:>+7,.1f} Cr")

    breakeven = next((r.month for r in base_rows[6:] if r.ebitda > 0), None)
    print()
    print(f"EBITDA breakeven: Month {breakeven}" if breakeven else "EBITDA breakeven: not reached in 60 months")
    print(f"Min cash: Rs {min(r.cash_balance_cr for r in base_rows[1:]):,.2f} Cr")
    print(f"Total equity raised: Rs {sum(amt for _, amt, _, _ in ASSUMPTIONS['capital_raises']):,.0f} Cr")


if __name__ == "__main__":
    main()
