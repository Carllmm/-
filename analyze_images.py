import json
from pathlib import Path
from collections import Counter

meta = json.loads(Path(r"C:/Users/Administrator/Desktop/产品手册/extracted_images/_metadata.json").read_text(encoding="utf-8"))

# 分类: 大图(产品照)、中图(可能产品)、小图(可能是图标/装饰)
big, mid, small = [], [], []
for m in meta:
    area = m["width"] * m["height"]
    if area >= 200*200:
        big.append(m)
    elif area >= 80*80:
        mid.append(m)
    else:
        small.append(m)

print(f"大图(>=40000像素²,可能产品照): {len(big)}")
print(f"中图(>=6400,可能小图): {len(mid)}")
print(f"小图(<6400,可能是图标): {len(small)}")

print("\n前 15 张大图:")
for m in big[:15]:
    print(f"  p{m['page']:02d} {m['width']}x{m['height']} {m['bytes']/1024:.0f}KB {m['file']}")

print("\n所有图的尺寸统计:")
sizes = [(m["width"], m["height"]) for m in meta]
size_counter = Counter(sizes)
for s, n in size_counter.most_common(20):
    print(f"  {s[0]}x{s[1]}: {n} 张")
