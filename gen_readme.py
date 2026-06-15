import json
from pathlib import Path

dst_root = Path(r"C:/Users/Administrator/Desktop/产品手册/products_by_category")
manifest = json.loads((dst_root / "manifest.json").read_text(encoding="utf-8"))

# 中英对照表
cat_labels = {
    "company_promo": ("公司宣传", "封面/简介/目录图"),
    "detectors": ("火灾探测器", "点型感烟/感温/复合/紫外/光束"),
    "field_modules": ("现场模块", "输入输出模块/中继模块/隔离器/编码器"),
    "display_panels": ("火灾显示盘", "ZF-101Z/500Z/120Z/520Z"),
    "alarm_controllers": ("火灾报警控制器", "JB-QB/QG/QT 系列 + 机柜"),
    "emergency_broadcast": ("消防应急广播", "GST-BG/XDA/XDM 系列"),
    "fire_telephone": ("消防电话", "GST-TS 系列 / 应急广播电话"),
    "dc_ups": ("直流不间断电源", "GST-DY 系列"),
    "graphic_display": ("图形显示装置", "GST-QT/QG/GM-911 系列"),
    "gas_extinguishing": ("气体灭火控制", "GST-LD/QKP 系列"),
    "waterproof": ("防水防尘系列", "室外用防水电源箱/按钮/探测器"),
    "explosion_proof": ("防爆系列", "本安型/隔爆型/增安型接线箱"),
    "hydrant_buttons": ("消火栓按钮", "GST-HX-MN 系列"),
    "flame_detectors": ("火焰探测器", "JTG-UM 紫外/红外"),
    "industrial_modules": ("工业模块", "GST-LD-IE 工业级输入输出"),
    "fiber_heat_detectors": ("光纤/缆式感温", "GST-DTS 系列"),
    "accessories": ("安装附件", "模块后备盒/底座等"),
}

readme = []
readme.append("# 海湾产品手册 - 图片资源(按类目)\n")
readme.append("源文件: `海湾火灾自动报警及消防联动控制系统产品手册 Version202512.pdf`\n")
readme.append(f"图片总数: **{manifest['total_images']}** 张 (31 页 PDF 全量嵌入图)\n")
readme.append("所有图均为 PDF 中直接抽取的位图对象(非整页扫描),可直接用于网站/产品页配图。\n\n")

readme.append("## 目录结构\n")
readme.append("```\nproducts_by_category/\n")
readme.append("├── manifest.json          # 完整元数据(供程序读取)\n")
readme.append("├── README.md              # 本文件\n")
for cat in manifest["categories"].keys():
    readme.append(f"|-- {cat}/\n")
readme.append("```\n\n")

readme.append("## 类目速查\n\n")
readme.append("| 目录名 | 中文名 | 说明 | 张数 |\n")
readme.append("|---|---|---|---|\n")
for cat, info in manifest["categories"].items():
    zh, desc = cat_labels.get(cat, (cat, ""))
    readme.append(f"| `{cat}` | {zh} | {desc} | {info['image_count']} |\n")

readme.append("\n## 命名规范\n")
readme.append("文件统一格式: `p<页码>_<类目内序号>_<宽>x<高>.<扩展名>`\n\n")
readme.append("例: `detectors/p04_01_272x346.jpeg` = 第 4 页第 1 张提取图,272×346 px,JPEG 格式\n\n")

readme.append("## 在 Vue 组件里怎么用\n")
readme.append("```vue\n")
readme.append("<template>\n")
readme.append("  <img\n")
readme.append("    :src=\"img\"\n")
readme.append("    :alt=\"product.name\"\n")
readme.append("    loading=\"lazy\"\n")
readme.append("    class=\"product-image\"\n")
readme.append("  />\n")
readme.append("</template>\n\n")
readme.append("<script setup>\n")
readme.append("import img from '@/assets/products/detectors/p04_01_272x346.jpeg'\n")
readme.append("</script>\n")
readme.append("```\n\n")

readme.append("## 配合 Django 后端使用\n")
readme.append("把整个 `products_by_category/` 目录拷贝到 `staticfiles/products/` 下,\n")
readme.append("这样可由 `http://127.0.0.1:8000/static/products/detectors/...` 直接访问(参见 AGENTS.md 第 1 节)。\n\n")
readme.append("```python\n")
readme.append("# 在 product 模型里加 image 字段\n")
readme.append("image = models.CharField(max_length=200, blank=True)  # 存相对路径\n\n")
readme.append("# 序列化给前端\n")
readme.append("return Response({\n")
readme.append("    'image': f'/static/products/{product.image}',\n")
readme.append("})\n")
readme.append("```\n\n")

readme.append("## 全部类目详细列表\n\n")
for cat, info in manifest["categories"].items():
    zh, desc = cat_labels.get(cat, (cat, ""))
    readme.append(f"### `{cat}` — {zh} ({info['image_count']} 张)\n")
    for img in info["images"]:
        readme.append(f"- `{img['file']}` — 第 {img['page']} 页 · {img['size']} · {img['bytes']/1024:.0f} KB\n")
    readme.append("\n")

(dst_root / "README.md").write_text("".join(readme), encoding="utf-8")
print("README saved to:", dst_root / "README.md")
print("File size:", (dst_root / "README.md").stat().st_size, "bytes")
