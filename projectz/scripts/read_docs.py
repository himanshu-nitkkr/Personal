import docx
import os

# Resolve paths relative to this script's location
_script_dir = os.path.dirname(os.path.abspath(__file__))
_docs_dir = os.path.join(_script_dir, "..", "docs")

files = [os.path.join(_docs_dir, "indian_manufacturing_problems.docx"), os.path.join(_docs_dir, "Top 10 Manufacturing Problems in India (2026).docx")]
for fname in files:
    print("\n" + "=" * 80)
    print("FILE: " + fname)
    print("=" * 80)
    doc = docx.Document(fname)

    for i, p in enumerate(doc.paragraphs):
        if p.text.strip():
            sname = p.style.name if p.style else "NoStyle"
            print("[P{}] ({}) {}".format(i, sname, p.text))

    for ti, table in enumerate(doc.tables):
        print("\n--- Table {} ---".format(ti + 1))
        for ri, row in enumerate(table.rows):
            vals = [cell.text.strip() for cell in row.cells]
            print("  Row {}: {}".format(ri, " | ".join(vals)))
