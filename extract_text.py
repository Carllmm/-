import fitz
from pathlib import Path
import json

pdf_path = r"C:/Users/Administrator/Desktop/产品手册/产品手册/海湾火灾自动报警及消防联动控制系统产品手册 Version202512.pdf"
out_dir = Path(r"C:/Users/Administrator/Desktop/产品手册/extracted_images")
out_dir.mkdir(parents=True, exist_ok=True)

doc = fitz.open(pdf_path)
print(f"PDF total pages: {len(doc)}")

# Extract text per page for matching with images
page_text = {}
for i, page in enumerate(doc):
    page_text[i+1] = page.get_text()

# Save page text
text_path = out_dir / "_page_text.json"
text_path.write_text(json.dumps(page_text, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Page text saved to {text_path}")

# Show first 3 pages text
for i in [0,1,2]:
    print(f"\n===== Page {i+1} (first 800 chars) =====")
    print(page_text[i+1][:800])
