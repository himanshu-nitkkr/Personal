"""
Generate a consolidated Word document merging problems from 4 sources:
  A = Excel Tab 1: "Problems to Solve" (macro-level essays)
  B = Excel Tab 2: "Sheet1" (owner-ranked WTP table)
  C = indian_manufacturing_problems.docx (WTP-ranked with strategic commentary)
  D = Top 10 Manufacturing Problems in India (2026).docx (research-heavy, WTP-ranked)

Deduplicates across all four, produces a single table ordered by combined WTP.
"""

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# -- Page setup: landscape for wide table --
for section in doc.sections:
    section.orientation = 1  # landscape
    section.page_width = Cm(42)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(1.5)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)

# -- Title --
title = doc.add_heading("Consolidated Factory Problems in India (2026)", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "Merged & deduplicated across 4 research sources. "
    "Ranked by combined Willingness to Pay (WTP) — highest first."
)
doc.add_paragraph(
    "Sources:\n"
    "  A = Problems-Projectz.xlsx → Tab 1 (\"Problems to Solve\")\n"
    "  B = Problems-Projectz.xlsx → Tab 2 (\"Sheet1\" — owner-ranked)\n"
    "  C = indian_manufacturing_problems.docx\n"
    "  D = Top 10 Manufacturing Problems in India (2026).docx"
)

# -- Legend --
doc.add_heading("WTP Legend", level=2)
legend = doc.add_table(rows=2, cols=5)
legend.style = "Light Grid Accent 1"
for i, h in enumerate(["Very High", "High", "Medium", "Low", "— (Not covered)"]):
    legend.rows[0].cells[i].text = h
for i, d in enumerate([
    "Survival issue; owners actively seek solutions",
    "Direct revenue impact; owners pay when shown solution",
    "Real pain but needs clear ROI proof",
    "Owners wait for govt or treat as overhead",
    "Source did not list this problem",
]):
    legend.rows[1].cells[i].text = d

doc.add_paragraph("")

# ────────────────────────────────────────────
# DATA: 15 deduplicated problems
# ────────────────────────────────────────────
# Columns: S.No, Problem, WTP-A, WTP-B, WTP-C, WTP-D, Description from each source

EM = "\u2013"  # em-dash for "not covered"

rows_data = [
    # 1
    [
        "Working Capital Squeeze & Delayed Payments",
        "High",        # A
        "High (Rank 1)",  # B
        "High (Rank 1)",  # C
        "Medium (Rank 9)", # D (Access to Finance)
        # Descriptions
        (
            "By Apr 2026, ~\u20b98.1 lakh crore locked in delayed MSME payments. "
            "MSMED Act mandates 45-day payment but actual cycles stretch 90\u2013120 days. "
            "Smaller manufacturers forced into informal credit at 3\u20135%/month."
        ),
        (
            "Delayed payments from large buyers, tight credit, dues piling up. "
            "Survival problem\u2014owners pay for invoice discounting, faster collections, "
            "credit access and cash-flow visibility."
        ),
        (
            "Over \u20b910 lakh crore locked in unpaid MSME invoices. Factories borrow "
            "at 18\u201324% to run ops. Single biggest survival issue\u2014owners feel it "
            "in their bank account every week."
        ),
        (
            "\u20b930\u201340% of small firms report inadequate credit. SMEs badly need cheap "
            "credit but slim margins limit WTP. Digital lending & TReDS growing. "
            "Ranked lower here as it focuses on credit access vs delayed payments."
        ),
    ],
    # 2
    [
        "Unplanned Downtime & Reactive Maintenance",
        EM,
        EM,
        "High (Rank 2)",
        EM,
        "(Not a standalone item in Source A)",
        "(Not a standalone item in Source B)",
        (
            "Most factories run maintenance by gut feel. Downtime in process industries "
            "costs \u20b95\u201350 lakh/shift. Direct revenue loss, visible and immediate. "
            "Owners understand prevention vs. repair ROI intuitively."
        ),
        "(Not a standalone item in Source D)",
    ],
    # 3
    [
        "Quality Rejections, Scrap & Rework",
        EM,
        "High (Rank 2)",
        "High (Rank 3)",
        EM,
        "(Not a standalone item in Source A)",
        (
            "Frequent quality failures, returns from OEM/export customers, weak process "
            "control. Every rejection is visible loss. Owners pay for QC systems, inline "
            "inspection, traceability."
        ),
        (
            "Rejection rates 3\u20138% common in mid-tier factories. Beyond waste, "
            "rejections trigger penalty clauses, damage buyer relationships, block "
            "export/OEM qualification. Double loss: material + lost order."
        ),
        "(Not a standalone item in Source D)",
    ],
    # 4
    [
        "Skilled Labor Shortage, Attrition & Skills Mismatch",
        "High",
        "Medium (Rank 4)",
        "High (Rank 4)",
        "Very High (Rank 1)",
        (
            "82% of employers report difficulty filling roles\u201410% above global avg. "
            "Automotive: 94% scarcity. 1.25M engineering grads/year but employability "
            "skewed to CS (80%); Mechanical 62%, Civil 55%. \"Agentic AI\" widens gap."
        ),
        (
            "Skill gaps, downtime, poor methods, weak maintenance, migrant churn. "
            "Productivity gains = cost per unit. Owners pay for training, basic "
            "automation, OEE tools when ROI visible."
        ),
        (
            "25\u201347% of MSMEs can't find trained workers\u2014CNC operators, welders, "
            "QC inspectors. Training costs high, attrition higher. Workers leave for "
            "govt jobs. Owners feel it viscerally."
        ),
        (
            "~80\u201390% of factories affected; 35% rate it severe drag on profitability. "
            "Only ~12% of jobs regular; formal vocational training <5% of workers. "
            "~28% of plants see bi-weekly line stoppages. Top WTP priority."
        ),
    ],
    # 5
    [
        "Shop-Floor Chaos & Lack of Real-Time Visibility / Digitisation Gap",
        EM,
        "High (Rank 3)",
        "Medium (Rank 8)",
        "Medium-Low (Rank 8)",
        "(Not a standalone item in Source A)",
        (
            "ERP only in accounts; floor runs on paper/Excel/WhatsApp; constant "
            "fire-fighting. Chaos hits on-time delivery. Owners pay for simple, "
            "floor-first tools showing real-time status."
        ),
        (
            "Only 6\u20138% of MSMEs have meaningful ERP. Zero real-time data on OEE, "
            "yield, energy, shift productivity. SAP too expensive. Factory runs on "
            "instinct and tribal knowledge. Govt subsidies increasing intent."
        ),
        (
            "Most manufacturers spend <10% of budget on tech. High capex, unclear ROI, "
            "skill gap. Lost efficiency vs global peers. WTP mixed\u2014big industry "
            "invests if subsidized; small players delay."
        ),
    ],
    # 6
    [
        "Energy Security, Power Cost & Reliability",
        "High",
        "Medium (Rank 6)",
        "Low (Rank 10)",
        "Very High (Rank 2)",
        (
            "Peak demand hit 256 GW (Apr 2026), 5.4 GW night shortfall. IEX spot: "
            "\u20b910/kWh at night vs \u20b91.5/kWh daytime. Solar surplus / night scarcity "
            "cycle destabilizes 3-shift production."
        ),
        (
            "High tariffs, outages, genset dependence increasing cost per unit. "
            "Energy is big line item. Owners invest in solar/efficiency if payback "
            "is clear and short."
        ),
        (
            "Tier-2/3 clusters: 4\u20138 hrs of power cuts in peak summer. Diesel gensets "
            "\u20b912\u201318/unit vs grid \u20b97\u20139/unit. Energy = 15\u201325% of operating cost. "
            "Owners invest in captive solar when ticket size fits. Mostly wait & adapt."
        ),
        (
            "Many states charge above-cost tariffs (NITI Aayog). Outages force diesel "
            "genset use. Energy = 10\u201320% of ops cost. Firms invest \u20b91\u20135 Cr in "
            "captive solar/battery to save \u20b910\u201320 lakh/month. Strong WTP."
        ),
    ],
    # 7
    [
        "Input Cost Inflation, Raw Material Volatility & Currency Risk",
        "High",
        EM,
        "Medium (Rank 5)",
        "High (Rank 3)",
        (
            "Steepest cost intensification since Aug 2022. Rupee hit \u20b995.21/USD "
            "(Mar 2026). Aluminum, steel, petrochemical costs up. Ceramics (Morbi), "
            "textiles (Surat) hit by gas price spike >$110/barrel equivalent."
        ),
        "(Partially embedded in logistics/supply items in Source B)",
        (
            "Steel, copper, chemicals, polymers: input costs swing 20\u201340%/year. "
            "MSMEs lack scale for long-term contracts or bulk buying. Buy at spot "
            "vs. large players with hedged positions. Systematic tools underutilized."
        ),
        (
            "50%+ firms saw rising costs. 1\u20133% of revenue lost to cost jumps. "
            "Global shocks, rupee fluctuation, import reliance on China. "
            "Firms invest in supply-chain intelligence if ROI clear."
        ),
    ],
    # 8
    [
        "Logistics Inefficiency, Supply Chain Disruption & Modal Imbalance",
        "High",
        "Medium (Rank 5)",
        "Medium (Rank 7)",
        "Medium (Rank 4 + 6)",
        (
            "Two sub-problems: (a) West Asia conflict\u2014shipping costs up several-fold, "
            "+15\u201320 day lead times. (b) Logistics costs 13\u201314% of GDP vs 8\u201310% "
            "benchmark. 65% road-reliant. 25\u201330% empty return trips."
        ),
        (
            "High local logistics cost, unpredictable transit, supply disruptions. "
            "Pain in missed delivery dates & margin erosion. Pay for freight/routing "
            "tools if it improves OTIF."
        ),
        (
            "Even with Gati Shakti, Tier-2/3 factories pay high freight premiums, "
            "unreliable transit, poor OTIF. Owners outsource & shift blame to "
            "transporters. Pay for aggregation if plug-and-play."
        ),
        (
            "Source D covers both: (Rank 4) Import dependence\u201440% electronic "
            "components from China. (Rank 6) Logistics ~10\u201312% of sales. "
            "Improving via expressways/freight corridors but gaps remain."
        ),
    ],
    # 9
    [
        "Regulatory Hyper-Compliance & New Labor Codes",
        "Medium-High",
        "Low (Rank 7)",
        "Low (Rank 9)",
        "Medium (Rank 5)",
        (
            "Four new Labor Codes consolidating 29 laws. \"50% basic pay rule\" causing "
            "projected 64% spike in employment costs via PF/gratuity. ESG (BRSR Core) "
            "moved from voluntary to mandatory assurance."
        ),
        (
            "Multiple GST, labour, environment, safety filings. Painful but indirect. "
            "Pay modest amounts for compliance tools/CA coordination. "
            "Price sensitivity is high."
        ),
        (
            "GST, labour codes, factory inspections, PCB clearances, BIS certs\u2014each "
            "requires time, money, consultant. Compliance is background tax on "
            "attention. Owners pay a CA, not SaaS subscription."
        ),
        (
            "Compliance tasks still complex despite new codes. 1\u20133% of turnover. "
            "Firms hire experts (\u20b95\u201315 lakh/yr) but prefer free govt portals over "
            "paid services. Moderate-to-high WTP."
        ),
    ],
    # 10
    [
        "Technology Modernization Gap in Legacy Clusters / Automation Fear",
        "Medium",
        "Low (Rank 8)",
        "Medium (Rank 8)",
        "Medium-Low (Rank 8)",
        (
            "200 legacy clusters generating 35% of exports, on outdated machinery. "
            "Modernization: \u20b915\u201320 lakh/job. 60% lack basic \"data foundation\" for "
            "Industry 4.0. Digital twins etc. premature."
        ),
        (
            "High capex, complexity, lack of skills and trust; many failed ERP/"
            "automation stories. Only pay when modular, low-capex, and tied to "
            "quality/productivity\u2014not generic \"smart factory\" pitches."
        ),
        (
            "Same as Shop-Floor/Digitisation row above (Source C Rank 8). "
            "Owners want digitisation but don't trust implementation. Govt subsidies "
            "increasing intent."
        ),
        (
            "Most manufacturers spend <10% of budget on tech. Interest rising but "
            "ROI unclear. Large firms budget 5\u201310% capex for robotics/AI; "
            "SMEs delay. WTP rising but mid-tier."
        ),
    ],
    # 11
    [
        "Cybersecurity & Connected Factory Vulnerability",
        "Medium",
        EM,
        EM,
        EM,
        (
            "Manufacturing = 34.7% of all cyber incidents globally (early 2026). "
            "\"Agentic AI\" in attackers' hands exploits vulnerabilities at machine speed. "
            "Legacy OT + modern IT = high ransomware/IP theft risk."
        ),
        "(Not covered in Source B)",
        "(Not covered in Source C)",
        "(Not covered in Source D)",
    ],
    # 12
    [
        "Production Planning, Inventory Blindness & Poor Forecasting",
        EM,
        EM,
        "Medium (Rank 6)",
        EM,
        "(Not a standalone item in Source A)",
        "(Partially covered under Shop-Floor Chaos in Source B)",
        (
            "Most factories run on whiteboards, Excel, verbal instructions. "
            "Overproduction in some SKUs, stockouts in others, excess WIP tying up "
            "working capital, missed delivery timelines. Demand forecasting absent. "
            "Owners don't connect it to lost revenue\u2014\"the way things work.\""
        ),
        "(Not a standalone item in Source D; covered under Tech Adoption Gap)",
    ],
    # 13
    [
        "Breaking into Higher-Value OEM / Export Work",
        EM,
        "Very Low (Rank 9)",
        EM,
        EM,
        "(Not covered in Source A)",
        (
            "Gaps in certifications, documentation, quality consistency, logistics "
            "readiness. Only ambitious owners spend (certifications, export advisory, "
            "buyer access). For most: \"future upside,\" not survival."
        ),
        "(Not covered in Source C)",
        "(Not covered in Source D)",
    ],
    # 14
    [
        "Land Acquisition & Real Estate Costs",
        EM,
        EM,
        EM,
        "Low (Rank 9)",
        "(Not covered in Source A)",
        "(Not covered in Source B)",
        "(Not covered in Source C)",
        (
            "Complex zoning, high prices force projects to periphery. \u20b910\u201350 Cr "
            "one-time cost. Affects new/expanding plants. Slowly easing via industrial "
            "parks. Once facility exists, land is sunk cost. Lowest WTP."
        ),
    ],
    # 15
    [
        "Environmental Compliance & Green Manufacturing Costs",
        EM,
        "Very Low (Rank 10)",
        EM,
        "Low (Rank 10)",
        "(Not covered as standalone in Source A; referenced under regulatory burden)",
        (
            "Fragmented clusters, missing shared infra, policy uncertainty. "
            "Owners see as govt/association responsibility. Per-factory WTP lowest."
        ),
        "(Not covered in Source C)",
        (
            "Tighter pollution controls, climate commitments. 1\u20132% of revenue "
            "for heavy polluters. Compliance mandatory\u2014investment about avoiding "
            "risk, not improving profit. Firms seek govt subsidies. WTP moderate."
        ),
    ],
]

# ────────────────────────────────────────────
# BUILD TABLE
# ────────────────────────────────────────────
doc.add_heading("Consolidated Problem List", level=1)

headers = [
    "S.No",
    "Problem",
    "WTP\nSource A",
    "WTP\nSource B",
    "WTP\nSource C",
    "WTP\nSource D",
    "Description\n(Source A: Excel Tab 1)",
    "Description\n(Source B: Excel Tab 2)",
    "Description\n(Source C: indian_mfg)",
    "Description\n(Source D: Top 10 Mfg)",
]

num_rows = len(rows_data) + 1
num_cols = len(headers)
table = doc.add_table(rows=num_rows, cols=num_cols)
table.style = "Light Grid Accent 1"
table.alignment = WD_TABLE_ALIGNMENT.CENTER

# Helper to set cell shading
def set_cell_shading(cell, color_hex):
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)

# WTP color map
def wtp_color(val):
    v = val.lower().strip() if val else ""
    if v == EM.lower() or v == "-" or "not covered" in v:
        return "D9D9D9"  # grey
    if "very high" in v:
        return "92D050"  # bright green
    if "high" in v and "medium" not in v:
        return "C6EFCE"  # green
    if "medium" in v:
        return "FFEB9C"  # yellow
    if "low" in v:
        return "FFC7CE"  # red
    return None

# Header row
for ci, h in enumerate(headers):
    cell = table.rows[0].cells[ci]
    cell.text = h
    for p in cell.paragraphs:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.bold = True
            run.font.size = Pt(8)
    set_cell_shading(cell, "2E75B6")
    for p in cell.paragraphs:
        for run in p.runs:
            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

# Data rows
for ri, row in enumerate(rows_data):
    # row = [problem_name, wtp_a, wtp_b, wtp_c, wtp_d, desc_a, desc_b, desc_c, desc_d]
    sno = ri + 1
    all_vals = [str(sno)] + row  # 10 columns total
    for ci in range(num_cols):
        cell = table.rows[ri + 1].cells[ci]
        cell.text = all_vals[ci]
        for p in cell.paragraphs:
            for run in p.runs:
                run.font.size = Pt(7.5)
        # Color WTP columns (indices 2-5)
        if 2 <= ci <= 5:
            c = wtp_color(all_vals[ci])
            if c:
                set_cell_shading(cell, c)

# Column widths (approximate)
widths = [Cm(1), Cm(4.5), Cm(2.2), Cm(2.2), Cm(2.2), Cm(2.2), Cm(6), Cm(6), Cm(6), Cm(6)]
for ri_idx in range(num_rows):
    for ci_idx, w in enumerate(widths):
        table.rows[ri_idx].cells[ci_idx].width = w

# ────────────────────────────────────────────
# SUMMARY SECTION
# ────────────────────────────────────────────
doc.add_page_break()
doc.add_heading("Cross-Source Agreement Summary", level=1)

summary_text = """
Problems with STRONGEST consensus (High WTP across most sources):
1. Working Capital / Delayed Payments — High in 3/4 sources (survival issue)
2. Skilled Labor Shortage & Skills Mismatch — High/Very High in all 4 sources
3. Quality Rejections & Rework — High in 2 sources (direct, visible loss)
4. Energy Cost & Reliability — High in 2 sources, varies in others (capex-dependent)

Problems with DIVERGENT signals across sources:
- Shop-Floor Visibility: High in Source B (owner pain), but Medium-Low in C & D (hard to monetize)
- Regulatory Compliance: Medium-High in A, Low in B & C, Medium in D — real pain but owners resist paying
- Downtime/Maintenance: Only Source C ranks it (High, Rank 2) — may be underrepresented elsewhere
- Input Cost Volatility: High in A & D, Medium in C — universal pain but few vendor solutions

Problems UNIQUE to one source:
- Cybersecurity (Source A only)
- Land Acquisition (Source D only)
- Breaking into OEM/Export (Source B only)
- Production Planning/Inventory (Source C only)
"""
doc.add_paragraph(summary_text.strip())

doc.add_heading("Strategic Takeaway", level=2)
doc.add_paragraph(
    "The gold zone for any solution builder is Ranks 1\u20134 (working capital, "
    "downtime, quality, labor) where the cost of the problem is felt daily in rupees "
    "and the owner can quantify pain before you walk in. "
    "For Ranks 5\u20138, you need a rock-solid ROI story. "
    "For Ranks 9+, go-to-market must route through trusted intermediaries (CAs, "
    "industry associations, OEMs) or margins will be thin."
)

import os
_script_dir = os.path.dirname(os.path.abspath(__file__))
_out_path = os.path.join(_script_dir, "..", "docs", "Consolidated_Factory_Problems_India_2026.docx")
doc.save(_out_path)
print(f"Saved: {_out_path}")
print("15 deduplicated problems across 4 sources")
