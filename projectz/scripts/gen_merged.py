import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Merged Problems"

headers = [
    "S. No",
    "Problem",
    "WTP\n(Problems to Solve)",
    "WTP\n(Sheet1)",
    "Detailed Description\n(Tab 1: Problems to Solve)",
    "Detailed Description\n(Tab 2: Sheet1 - Core Pain & Why Cash Comes Out)",
]

header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
header_font = Font(bold=True, size=11, color="FFFFFF")
wrap = Alignment(wrap_text=True, vertical="top")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)

for col, h in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = wrap
    cell.border = thin_border

data = [
    [
        1,
        "Working Capital Trap & Delayed Payments (Cash stuck in receivables)",
        "High",
        "High (Rank 1)",
        (
            "By April 2026, ~\u20b98.1 lakh crore remained locked in delayed payments to MSMEs. "
            "Although MSMED Act mandates 45-day payment, actual cycles stretch 90\u2013120 days, "
            "especially for suppliers to large corporates. This forces smaller manufacturers into "
            "informal credit at 3\u20135% per month, liquidating profit margins."
        ),
        (
            "Core Pain: Delayed payments from large buyers, tight credit, dues piling up.\n\n"
            "Why Pay: Survival problem. Owners pay for invoice discounting, faster collections, "
            "credit access and cash-flow visibility because it directly decides if they can run "
            "payroll and buy material."
        ),
    ],
    [
        2,
        "High Scrap, Rework & Rejections (Quality Failures)",
        "\u2013",
        "High (Rank 2)",
        "(Not covered as a standalone problem in Tab 1)",
        (
            "Core Pain: Frequent quality failures, returns from OEM/export customers, weak "
            "process control.\n\nWhy Pay: Every rejection is visible loss. Owners pay for QC "
            "systems, inline inspection, traceability and basic process discipline if it cuts "
            "rejections and protects key customers."
        ),
    ],
    [
        3,
        "Shop-Floor Chaos & Lack of Real-Time Visibility",
        "\u2013",
        "High (Rank 3)",
        "(Not covered as a standalone problem in Tab 1)",
        (
            "Core Pain: ERP only in accounts; floor runs on paper/Excel/WhatsApp; constant "
            "fire-fighting.\n\nWhy Pay: Chaos hits on-time delivery and credibility. Owners pay "
            "for simple, floor-first tools that show order/material/machine status in real time "
            "and reduce expediting and overtime."
        ),
    ],
    [
        4,
        "Labour/Machine Productivity & Skills Mismatch",
        "High",
        "Medium (Rank 4)",
        (
            "Despite India's demographic dividend, 82% of employers report significant difficulty "
            "filling critical roles in 2026\u201410% above global average. This is a fundamental "
            "skills mismatch. Automotive sector: 94% scarcity rate. India produces 1.25M "
            "engineering graduates/year but employability is skewed to CS (80%) while Mechanical "
            "(62%) and Civil (55%) lag. Rise of \"Agentic AI\" widens the gap, demanding "
            "\"Hybrid Professionals\" with technical depth + digital literacy."
        ),
        (
            "Core Pain: Skill gaps, downtime, poor methods, weak maintenance, migrant churn.\n\n"
            "Why Pay: Productivity gains translate directly into cost per unit. Owners pay for "
            "targeted training, basic automation and OEE/maintenance tools when ROI is visible "
            "in output numbers."
        ),
    ],
    [
        5,
        "Logistics Inefficiency, Supply Chain Disruption & Modal Imbalance",
        "High",
        "Medium (Rank 5)",
        (
            "Tab 1 covers TWO related problems:\n\n"
            "(a) Geopolitical Supply Chain Fragmentation: West Asia conflict turned JIT into a "
            "liability. Shipping costs rose several-fold, lead times +15\u201320 days as vessels "
            "avoid Strait of Hormuz. Damaging for drones, defense, electronics needing small-batch "
            "global components.\n\n"
            "(b) Logistics Inefficiency: Costs at 13\u201314% of GDP vs 8\u201310% benchmark. India is "
            "over-reliant on road (65% of freight). 25\u201330% empty return trips and toll "
            "congestion add 1\u20132 days per transit."
        ),
        (
            "Core Pain: High local logistics cost, unpredictable transit, supply disruptions.\n\n"
            "Why Pay: Pain felt in missed delivery dates and margin erosion. They pay for better "
            "freight, routing, consolidation and planning tools if it improves on-time delivery "
            "and reduces extra freight."
        ),
    ],
    [
        6,
        "Energy Security & High/Unstable Power Cost",
        "High",
        "Medium (Rank 6)",
        (
            "The most immediate physical constraint. India's solar capacity expanded but cannot "
            "be stored/dispatched after sunset. Peak demand hit 256 GW (Apr 2026), with 5.4 GW "
            "shortfalls at night. IEX spot prices hit \u20b910/kWh at night vs \u20b91.5/kWh during "
            "daytime. This \"solar surplus / night scarcity\" cycle destabilizes 3-shift "
            "production schedules."
        ),
        (
            "Core Pain: High tariffs, outages, genset dependence increasing cost per unit.\n\n"
            "Why Pay: Energy is a big line item. Owners invest in solar/efficient equipment/energy "
            "audits if payback is clear and relatively short."
        ),
    ],
    [
        7,
        "Input Cost Inflation & Currency Volatility",
        "High",
        "\u2013",
        (
            "Steepest input cost intensification since Aug 2022. Rupee hit record low "
            "\u20b995.21/USD (Mar 2026), increasing cost of imported aluminum, steel, petrochemical "
            "feedstocks. For ceramics (Morbi), textiles (Surat), industrial gas price spike "
            "(>$110/barrel crude equivalent) has rendered many units unviable, causing "
            "widespread temporary shutdowns."
        ),
        "(Not covered as a standalone problem in Tab 2; partially embedded in logistics/supply "
        "and power cost items)",
    ],
    [
        8,
        "Regulatory Hyper-Compliance & New Labor Codes",
        "Medium-High",
        "Low (Rank 7)",
        (
            "2026 marks definitive implementation of four new Labor Codes consolidating 29 laws. "
            "Most disruptive: \"50% basic pay rule\" requiring basic + DA >= 50% of remuneration, "
            "causing projected 64% spike in total employment costs via PF/gratuity recalculation. "
            "ESG mandates (BRSR Core) moved from voluntary to mandatory assurance, adding "
            "admin burden."
        ),
        (
            "Core Pain: Multiple GST, labour, environment, safety filings; changing rules.\n\n"
            "Why Pay: Painful but indirect. They pay modest amounts for tools/services that "
            "centralise compliance and coordinate with CAs to avoid penalties, but price "
            "sensitivity is high."
        ),
    ],
    [
        9,
        "Technology Modernization Gap & Automation Fear",
        "Medium",
        "Low (Rank 8)",
        (
            "India has 200 legacy industrial clusters generating 35% of exports, still on "
            "outdated machinery. Modernization cost: \u20b915\u201320 lakh/job (vs \u20b950+ lakh for "
            "greenfield). 60% of manufacturers lack the basic \"data foundation\" for Industry "
            "4.0, making digital twins etc. premature. This \"modernization lag\" reduces "
            "global competitiveness."
        ),
        (
            "Core Pain: High capex, complexity, lack of skills and trust; many failed "
            "ERP/automation stories.\n\nWhy Pay: They only pay when automation is modular, "
            "low-capex and directly tied to quality/productivity problems, not for generic "
            "\"smart factory\" pitches."
        ),
    ],
    [
        10,
        "Cybersecurity & Connected Factory Vulnerability",
        "Medium",
        "\u2013",
        (
            "Manufacturing accounted for 34.7% of all recorded cyber incidents globally in "
            "early 2026. Autonomous \"Agentic AI\" in attackers' hands exploits vulnerabilities "
            "at machine speed. Indian factories using legacy OT alongside modern IT face high "
            "risk of ransomware and IP theft."
        ),
        "(Not covered in Tab 2)",
    ],
    [
        11,
        "SME Credit Gap & Financing Friction",
        "Medium-High",
        "\u2013",
        (
            "~\u20b930 trillion credit gap persists in MSME sector. Traditional lenders prioritize "
            "collateral over cash-flow underwriting, blocking equipment upgrades and large export "
            "orders. Union Budget 2026-27 introduced \u20b910,000 crore SME Growth Fund, but scale "
            "of need far exceeds available \"Patient Capital.\""
        ),
        "(Partially covered under #1 Cash/Receivables in Tab 2; not a standalone item)",
    ],
    [
        12,
        "Breaking into Higher-Value OEM/Export Work",
        "\u2013",
        "Very Low (Rank 9)",
        "(Not covered as a standalone problem in Tab 1)",
        (
            "Core Pain: Gaps in certifications, documentation, quality consistency and logistics "
            "readiness.\n\nWhy Pay: Only a subset of ambitious owners spend here (certifications, "
            "export advisory, buyer access). For most, this is \"future upside,\" not immediate "
            "survival."
        ),
    ],
    [
        13,
        "Weak Industrial Clusters & Policy Environment",
        "\u2013",
        "Very Low (Rank 10)",
        "(Not covered as a standalone problem in Tab 1; partially referenced in #7 Technology "
        "Modernization)",
        (
            "Core Pain: Fragmented clusters, missing shared infra, policy/regulatory uncertainty."
            "\n\nWhy Pay: Owners see this as government/association responsibility. Rarely pay "
            "individually except via industry bodies; per-factory willingness to pay is lowest."
        ),
    ],
]

for row_data in data:
    row_num = ws.max_row + 1
    for col, val in enumerate(row_data, 1):
        cell = ws.cell(row=row_num, column=col, value=val)
        cell.alignment = wrap
        cell.border = thin_border

# Column widths
ws.column_dimensions["A"].width = 7
ws.column_dimensions["B"].width = 38
ws.column_dimensions["C"].width = 18
ws.column_dimensions["D"].width = 18
ws.column_dimensions["E"].width = 65
ws.column_dimensions["F"].width = 65

# Color-code WTP columns
high_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
med_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
low_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
none_fill = PatternFill(start_color="D9D9D9", end_color="D9D9D9", fill_type="solid")

for row in range(2, ws.max_row + 1):
    for col in [3, 4]:
        cell = ws.cell(row=row, column=col)
        val = str(cell.value).lower() if cell.value else ""
        if "high" in val and "medium" not in val:
            cell.fill = high_fill
        elif "medium" in val:
            cell.fill = med_fill
        elif "low" in val:
            cell.fill = low_fill
        elif val == "\u2013" or val == "-":
            cell.fill = none_fill

import os
_script_dir = os.path.dirname(os.path.abspath(__file__))
_out_path = os.path.join(_script_dir, "..", "data", "Problems-Projectz-Merged.xlsx")
wb.save(_out_path)
print(f"Saved: {_out_path}")
print(f"Total: {len(data)} deduplicated problems")
