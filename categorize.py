import shutil
import json
from pathlib import Path
from collections import defaultdict

src_dir = Path(r"C:/Users/Administrator/Desktop/产品手册/extracted_images")
dst_root = Path(r"C:/Users/Administrator/Desktop/产品手册/products_by_category")
dst_root.mkdir(parents=True, exist_ok=True)

# 分类规则(基于每页识别出的型号和内容)
# 同一型号可能跨多页
page_category = {
    1: ("company_promo", "封面"),
    2: ("company_promo", "公司简介"),
    3: ("company_promo", "目录"),
    4: ("detectors", "火灾探测器及接口部件"),
    5: ("detectors", "火灾探测器及接口部件"),
    6: ("detectors", "火灾探测器及接口部件"),
    7: ("field_modules", "现场模块"),
    8: ("field_modules", "现场模块及指示部件"),
    9: ("display_panels", "火灾显示盘"),
    10: ("alarm_controllers", "新国标系列小点位火灾报警联动控制器"),
    11: ("alarm_controllers", "火灾报警控制器"),
    12: ("alarm_controllers", "火灾报警控制器"),
    13: ("alarm_controllers", "机柜"),
    14: ("emergency_broadcast", "消防应急广播系统"),
    15: ("fire_telephone", "消防电话系统"),
    16: ("fire_telephone", "消防应急广播设备/消防电话"),
    17: ("dc_ups", "直流不间断电源"),
    18: ("graphic_display", "消防控制室图形显示装置"),
    19: ("gas_extinguishing", "气体灭火控制设备"),
    20: ("waterproof", "防水防尘系列产品"),
    21: ("waterproof", "防水防尘系列产品"),
    22: ("waterproof", "防水防尘系列产品"),
    23: ("explosion_proof", "防爆系列产品(本安型)"),
    24: ("hydrant_buttons", "消火栓按钮"),
    25: ("flame_detectors", "紫外/红外火焰探测器"),
    26: ("explosion_proof", "防爆系列产品(本安型)"),
    27: ("explosion_proof", "防爆系列产品(隔爆型)"),
    28: ("explosion_proof", "增安/隔爆接线箱"),
    29: ("industrial_modules", "工业模块"),
    30: ("fiber_heat_detectors", "分布式光纤线型感温火灾探测器"),
    31: ("accessories", "安装附件"),
}

# 加载元数据
meta = json.loads((src_dir / "_metadata.json").read_text(encoding="utf-8"))

# 按类目分组
by_cat = defaultdict(list)
for m in meta:
    p = m["page"]
    if p in page_category:
        cat, sub = page_category[p]
        by_cat[cat].append({**m, "subcategory": sub})

# 复制+重命名
manifest = {"categories": {}, "total_images": 0}
for cat, items in by_cat.items():
    cat_dir = dst_root / cat
    cat_dir.mkdir(exist_ok=True)
    # 在类目内按原页码+序号排序
    items.sort(key=lambda x: (x["page"], x["xref"]))
    cat_manifest = {
        "name_zh": items[0]["subcategory"],
        "image_count": len(items),
        "images": []
    }
    for seq, m in enumerate(items, 1):
        src = src_dir / m["file"]
        ext = Path(m["file"]).suffix
        new_name = f"p{m['page']:02d}_{seq:02d}_{m['width']}x{m['height']}{ext}"
        dst = cat_dir / new_name
        shutil.copy2(src, dst)
        rel_path = f"products_by_category/{cat}/{new_name}"
        cat_manifest["images"].append({
            "file": new_name,
            "path": rel_path,
            "page": m["page"],
            "size": f"{m['width']}x{m['height']}",
            "bytes": m["bytes"],
        })
    manifest["categories"][cat] = cat_manifest
    manifest["total_images"] += len(items)
    print(f"  {cat}: {len(items)} 张 -> {cat_dir}")

# 写入 manifest
( dst_root / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
print(f"\nTotal: {manifest['total_images']} 张")
print(f"Manifest: {dst_root / 'manifest.json'}")
