from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()

# --- Landscape orientation ---
for section in doc.sections:
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Cm(29.7)
    section.page_height = Cm(21.0)
    section.top_margin = Cm(1.2)
    section.bottom_margin = Cm(1.2)
    section.left_margin = Cm(1.5)
    section.right_margin = Cm(1.5)

# --- Styles ---
style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(9.5)

def add_heading_styled(text, level=1, color=RGBColor(0x1B, 0x5E, 0x20)):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = color
        run.font.name = 'Calibri'
    return h

def set_cell_shading(cell, color_hex):
    shading = cell._element.get_or_add_tcPr()
    shading_elm = shading.makeelement(qn('w:shd'), {
        qn('w:fill'): color_hex,
        qn('w:val'): 'clear'
    })
    shading.append(shading_elm)

def make_table(headers, rows, col_widths=None, header_color="1B5E20"):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = 'Calibri'
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_shading(cell, header_color)

    # Data rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            run.font.size = Pt(9)
            run.font.name = 'Calibri'
            if r_idx % 2 == 1:
                set_cell_shading(cell, "E8F5E9")

    # Column widths
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Cm(w)

    return table

# ========== TITLE ==========
title = doc.add_heading('Diabetic Diet Plan', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.color.rgb = RGBColor(0x1B, 0x5E, 0x20)
    run.font.size = Pt(22)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run('Indian Vegetarian  •  65F  •  Type 2 Diabetes Management')
run.font.size = Pt(11)
run.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
run.font.name = 'Calibri'

# ========== DAILY STRUCTURE ==========
add_heading_styled('Daily Meal Structure (6 Small Meals)', level=1)
make_table(
    ['Time', 'Meal', 'Purpose'],
    [
        ['6:30 AM', 'Early Morning', 'Kickstart metabolism'],
        ['8:00 AM', 'Breakfast', 'Protein-heavy, sustained energy'],
        ['10:30 AM', 'Mid-Morning Snack', 'Prevent sugar dip'],
        ['1:00 PM', 'Lunch', 'Balanced plate'],
        ['4:00 PM', 'Evening Snack', 'Prevent evening cravings'],
        ['7:30 PM', 'Dinner', 'Light, early, low carb'],
    ],
    col_widths=[3, 5, 8]
)

# ========== EARLY MORNING ==========
add_heading_styled('Early Morning (6:30 AM) — Pick One Daily', level=2)
p = doc.add_paragraph()
for item in [
    'Methi (fenugreek) seeds soaked overnight (1 tsp) + warm water',
    'Cinnamon water (½ tsp dalchini boiled in water)',
    'Jeera water (cumin seeds boiled)',
]:
    p.add_run('• ' + item + '\n').font.size = Pt(9.5)

# ========== BREAKFAST ==========
add_heading_styled('Breakfast (8:00 AM)', level=1)
make_table(
    ['Day', 'Meal', 'Why It Works'],
    [
        ['Mon', 'Moong dal chilla (2) + mint chutney + ½ cup curd', 'Protein-rich, low GI'],
        ['Tue', 'Besan cheela (2) + green chutney + 5 almonds', 'High protein'],
        ['Wed', 'Vegetable oats upma + 1 glass buttermilk', 'Fiber + protein'],
        ['Thu', 'Paneer bhurji + 1 multigrain/ragi roti + curd', 'Millet-based, good protein'],
        ['Fri', 'Sprouts salad (moong) + 1 multigrain toast + peanut butter', 'Protein + good fat'],
        ['Sat', 'Ragi dosa (2) + sambar + coconut chutney (small)', 'Millet-based, excellent GI'],
        ['Sun', 'Sattu paratha (1) + curd + few walnuts', 'High protein superfood'],
    ],
    col_widths=[2, 11, 6]
)

# ========== MID-MORNING SNACK ==========
add_heading_styled('Mid-Morning Snack (10:30 AM) — Pick One', level=2)
p = doc.add_paragraph()
for item in [
    '10-12 almonds + 2 walnuts',
    '1 small guava or ½ apple',
    '½ cup roasted chana (bhuna chana)',
    '1 cup chaas/buttermilk (no sugar)',
    'Cucumber + carrot sticks with hummus (2 tbsp)',
]:
    p.add_run('• ' + item + '\n').font.size = Pt(9.5)

# ========== LUNCH ==========
doc.add_page_break()
add_heading_styled('Lunch (1:00 PM) — Plate Rule: ½ Vegetables, ¼ Protein, ¼ Grain', level=1)
make_table(
    ['Day', 'Dal / Protein', 'Sabzi', 'Roti / Rice', 'Extra'],
    [
        ['Mon', 'Masoor dal (1 katori)', 'Lauki sabzi', '1 multigrain roti', 'Salad + curd'],
        ['Tue', 'Rajma (½ katori)', 'Bhindi (less oil)', '1 ragi roti', 'Salad + raita'],
        ['Wed', 'Chana dal (1 katori)', 'Palak paneer', '½ cup brown rice', 'Salad'],
        ['Thu', 'Sambar (1 katori)', 'Cabbage poriyal', '1 jowar roti', 'Buttermilk'],
        ['Fri', 'Tofu curry', 'Tinda sabzi', '1 bajra roti', 'Salad + curd'],
        ['Sat', 'Moong dal (1 katori)', 'Karela sabzi', '½ cup brown rice', 'Salad'],
        ['Sun', 'Chole (½ katori)', 'Mixed veg', '1 multigrain roti', 'Raita'],
    ],
    col_widths=[2, 5, 4.5, 5, 4]
)

p = doc.add_paragraph()
p.add_run('\nKey Rules: ').bold = True
p.add_run('Max 1 roti OR ½ cup rice per meal — never both. Always start with salad/sabzi, eat roti/rice last. '
          'Use mustard/olive/groundnut oil — max 2 tsp per meal.').font.size = Pt(9.5)

# ========== EVENING SNACK ==========
add_heading_styled('Evening Snack (4:00 PM) — Pick One', level=2)
p = doc.add_paragraph()
for item in [
    '1 cup green tea (no sugar) + 2 multigrain khakhra',
    'Roasted makhana (fox nuts) — 1 small bowl',
    'Paneer cubes (4-5) + black pepper',
    '1 small bowl sprout chaat (lemon, no sev/chutney)',
    'Handful of mixed seeds (pumpkin, sunflower, flax)',
]:
    p.add_run('• ' + item + '\n').font.size = Pt(9.5)

# ========== DINNER ==========
add_heading_styled('Dinner (7:30 PM) — Lightest Meal of the Day', level=1)
make_table(
    ['Day', 'Meal'],
    [
        ['Mon', 'Lauki soup + paneer tikka (4-5 pcs, grilled)'],
        ['Tue', 'Palak dal (1 katori) + 1 ragi roti'],
        ['Wed', 'Vegetable khichdi (moong dal + brown rice, ½ katori) + curd'],
        ['Thu', 'Stuffed capsicum/tomato (paneer filling) + 1 multigrain roti'],
        ['Fri', 'Mixed veg soup + 2 besan cheela (small)'],
        ['Sat', 'Dalia upma (broken wheat) with vegetables'],
        ['Sun', 'Tofu stir fry + 1 jowar roti + salad'],
    ],
    col_widths=[2, 18]
)

p = doc.add_paragraph()
run = p.add_run('⚠ Dinner must finish by 8 PM. Nothing after dinner except warm water.')
run.bold = True
run.font.size = Pt(10)
run.font.color.rgb = RGBColor(0xC6, 0x28, 0x28)

# ========== DAILY RULES ==========
doc.add_page_break()
add_heading_styled('Daily Non-Negotiable Rules', level=1)
make_table(
    ['Rule', 'Details'],
    [
        ['Water', '8-10 glasses/day; warm preferred'],
        ['Oil', 'Max 3-4 tsp total/day (no reused oil)'],
        ['Sugar', 'Zero added sugar — no chai sugar, no mithai, no fruit juice'],
        ['Tea/Coffee', 'Max 2 cups, without sugar, 2-3 tbsp toned milk only (stevia if needed)'],
        ['Curd/Buttermilk', 'Daily — good for gut + protein'],
        ['Post-meal walk', '10-15 min walk after every meal'],
        ['Dinner gap', 'Minimum 2-3 hours before sleep'],
    ],
    col_widths=[5, 18]
)

# ========== STRICT AVOID ==========
add_heading_styled('🚫 Strict Avoid List', level=1, color=RGBColor(0xC6, 0x28, 0x28))
p = doc.add_paragraph()
avoid_items = [
    'White rice, maida (white flour), white bread, naan',
    'Potatoes (aloo), arbi (colocasia), sweet potato in large amounts',
    'Mango, banana, grapes, chikoo, watermelon (high sugar fruits)',
    'Packaged juice, cold drinks, chai with sugar',
    'Fried snacks — samosa, pakora, poori, bhature',
    'Ghee in excess (max ½ tsp/day if at all)',
    'Pickles with oil (high sodium)',
]
for item in avoid_items:
    run = p.add_run('✗ ' + item + '\n')
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0xC6, 0x28, 0x28)

# ========== SUPERFOODS ==========
add_heading_styled('✅ Diabetic Superfoods — Use Daily', level=1)
make_table(
    ['Superfood', 'How to Use'],
    [
        ['Karela (bitter gourd)', 'Sabzi or juice — proven blood sugar reducer'],
        ['Methi (fenugreek)', 'Seeds soaked overnight or methi leaves in paratha'],
        ['Jamun', 'Best diabetic fruit when in season'],
        ['Ragi, Jowar, Bajra', 'Use millets over wheat for roti/dosa'],
        ['Flaxseeds (alsi)', '1 tbsp ground daily on curd or salad'],
        ['Cinnamon (dalchini)', '½ tsp daily in water or food'],
        ['Guava', 'Best everyday fruit — low GI, high fiber'],
    ],
    col_widths=[6, 16]
)

# ========== FOOTER ==========
doc.add_paragraph('')
footer = doc.add_paragraph()
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = footer.add_run('⚠ IMPORTANT: This diet plan must accompany proper medication prescribed by a doctor.\n'
                      'At fasting sugar 291, diet alone is not enough. Once medication + diet stabilize sugar\n'
                      'below 150 fasting, the doctor may reduce medicine over time.')
run.bold = True
run.font.size = Pt(11)
run.font.color.rgb = RGBColor(0xC6, 0x28, 0x28)
run.font.name = 'Calibri'

# Save
import os
_script_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(_script_dir, '..', 'docs', 'Diabetic_Diet_Plan.docx')
doc.save(output_path)
print(f'Saved to {output_path}')
