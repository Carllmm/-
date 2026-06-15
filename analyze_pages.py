import fitz
import re
from pathlib import Path
import json

pdf_path = r"C:/Users/Administrator/Desktop/产品手册/产品手册/海湾火灾自动报警及消防联动控制系统产品手册 Version202512.pdf"
doc = fitz.open(pdf_path)

# Extract text with different methods to find product model numbers
# Models we expect: JTY-*, JTW-*, JTG-*, JTF-*, JB-*, GST-*, ZF-*, DZ-*, GST-TRIO-*
model_patterns = [
    r"JTY-[\w\-/]+",
    r"JTW-[\w\-/]+",
    r"JTG-[\w\-/]+",
    r"JTF-[\w\-/]+",
    r"JB-[\w\-/]+",
    r"GST-[\w\-/]+",
    r"ZF-[\w\-/]+",
    r"DZ-[\w\-]+",
    r"GM-911[\w\-/]*",
]

results = []
for i, page in enumerate(doc):
    text = page.get_text("text")
    models_found = set()
    for pat in model_patterns:
        for m in re.findall(pat, text):
            models_found.add(m)
    # Also pick the first non-empty line and some keywords
    first_lines = [l.strip() for l in text.split("\n") if l.strip()][:5]
    results.append({
        "page": i+1,
        "models": sorted(models_found),
        "first_lines": first_lines,
    })

# Show compact summary
for r in results:
    if r["models"] or len(r["first_lines"]) > 0:
        print(f"p{r['page']:02d} models={r['models']}")
        print(f"     first={r['first_lines'][:3]}")
