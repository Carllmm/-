import fitz
from pathlib import Path
import json
from collections import Counter

pdf_path = r"C:/Users/Administrator/Desktop/产品手册/产品手册/海湾火灾自动报警及消防联动控制系统产品手册 Version202512.pdf"
out_dir = Path(r"C:/Users/Administrator/Desktop/产品手册/extracted_images")
out_dir.mkdir(parents=True, exist_ok=True)

doc = fitz.open(pdf_path)
print(f"PDF 页数: {len(doc)}")
print(f"PDF 大小: {Path(pdf_path).stat().st_size/1024/1024:.2f} MB")

extracted = []
seen_xrefs = set()
for page_idx, page in enumerate(doc):
    img_list = page.get_images(full=True)
    for img in img_list:
        xref = img[0]
        if xref in seen_xrefs:
            continue
        seen_xrefs.add(xref)
        try:
            base_image = doc.extract_image(xref)
            ext = base_image["ext"]
            w, h = base_image["width"], base_image["height"]
            if w < 80 or h < 80:
                continue
            data = base_image["image"]
            fname = f"p{page_idx+1:03d}_x{xref}_{w}x{h}.{ext}"
            (out_dir / fname).write_bytes(data)
            extracted.append({
                "file": fname,
                "page": page_idx+1,
                "xref": xref,
                "width": w,
                "height": h,
                "ext": ext,
                "bytes": len(data),
            })
        except Exception as e:
            print(f"  skip page {page_idx+1} xref {xref}: {e}")

print(f"\nExtracted: {len(extracted)}")
page_counter = Counter([e["page"] for e in extracted])
for p, n in sorted(page_counter.items()):
    print(f"  page {p}: {n} images")

meta_path = out_dir / "_metadata.json"
meta_path.write_text(json.dumps(extracted, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Metadata saved to {meta_path}")
