# 2026-06-13 改动日志

## 1. Hero CTA 按钮统一 (tn-dark → tn-solid)
- **文件**:rontend/src/components\HomePage.vue、ContactPage.vue
- **改动**:把"联系海湾工程师"按钮的 class 从 tn-dark 改为 tn-solid,让两个 CTA 颜色一致(都是金色背景 + 深色文字)
- **位置**:HomePage.vue hero 区(line 19-20)和介绍 section(line 140)
- **结果**:Hero 区的"了解系统架构"和"联系海湾工程师"现在都是金色填充样式

## 2. 4 块数据指标加 Spotlight 鼠标光晕效果
- **文件**:rontend/src/components\HomePage.vue
- **参考**:React Bits 的 SpotlightCard 组件(附件里的 React 源码)
- **改动**:
  - 模板(line 30):每个 .metric 加 @mousemove="onMetricMove"
  - script(line 179-182):新增 onMetricMove(e) 函数,把鼠标位置写到元素的 CSS 变量 --mx / --my
  - 样式(line 299-347):重写 .metrics / .metric 段
    - 背景 ar(--ink-2) → ar(--ink)(更黑)
    - padding 56px 24px → 72px 24px
    - 数字字号 52px → 64px、加 ont-weight: 500
    - label 字号 15px 默认字体 → 17px 衬线字体 + ont-weight: 500
    - 分隔线 ar(--ink-3) → gba(255,255,255,0.08)(更细更淡)
    - 新增 ::before 径向渐变光晕,hover 时 opacity: 1,光圈 260px,金色 gba(200,169,106,0.22)

## 3. Build & 部署
- 新 hash:index-CF2EnHq6.js + index-Ds5Fj9BE.css
- 同步:rontend\dist\* → staticfiles\*
- 验证:curl http://127.0.0.1:8000/ 返回 200