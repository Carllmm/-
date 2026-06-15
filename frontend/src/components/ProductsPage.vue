<template>
  <main class="products">
    <!-- 顶部 HERO -->
    <section class="prod-hero">
      <div class="prism-bg" aria-hidden="true">
        <div class="prism-blob prism-blob-1"></div>
        <div class="prism-blob prism-blob-2"></div>
        <div class="prism-blob prism-blob-3"></div>
      </div>
      <div class="container prod-hero-inner">
        <div class="eyebrow">PRODUCTS</div>
        <h1>产品介绍</h1>
        <p class="lede">
          海湾?火灾自动报警及消防联动控制系统由五大层级构成 — 探测层、现场层、控制层、
          传输层与配套层。以下按产品系列展开,具体技术参数以最新产品手册为准。
        </p>
      </div>
    </section>

    <!-- 系列总览 -->
    <section class="container section-title">
      <div class="eyebrow">CATEGORIES</div>
      <h2>四大产品系列 · 任意组合构建完整方案</h2>
      <p class="lede">从一颗探测器,到整套消防联动系统,海湾均提供经过认证、可追溯的产品线。</p>

      <div class="cat-grid">
        <article v-for="cat in categories" :key="cat.id" class="cat-card">
          <div class="cat-num">{{ cat.num }}</div>
          <h3>{{ cat.title }}</h3>
          <p class="cat-desc">{{ cat.desc }}</p>
          <div class="cat-line"></div>
          <ul>
            <li v-for="item in cat.items" :key="item">{{ item }}</li>
          </ul>
        </article>
      </div>
    </section>

    <!-- 单品详情 -->
    <section class="container section-title">
      <div class="eyebrow">FEATURED PRODUCTS</div>
      <h2>代表产品 · 节选自海湾产品手册</h2>
      <p class="lede">
        以下精选 6 款海湾火灾自动报警与消防联动控制系统中的代表型号,详细参数请
        <a href="#" @click.prevent="$emit('navigate', 'contact')">联系海湾工程师</a>
        或下载完整产品手册。
      </p>

      <div v-for="(p, idx) in featured" :key="p.model" class="prod-detail" :class="{ flip: idx % 2 === 1, 'is-highlight': highlightModel === p.model }" :data-model="p.model">
        <div class="prod-visual">
          <div class="prod-tag">MODEL</div>
          <div class="prod-model">{{ p.model }}</div>
          <div class="prod-cat">{{ p.cat }}</div>
          <img v-if="p.image" :src="p.image" :alt="p.model" class="prod-photo" />
          <div class="prod-pattern" aria-hidden="true">
            <span></span><span></span><span></span>
            <span></span><span></span><span></span>
            <span></span><span></span><span></span>
          </div>
        </div>
        <div class="prod-info">
          <h3>{{ p.title }}</h3>
          <p class="prod-summary">{{ p.summary }}</p>
          <dl class="prod-spec">
            <template v-for="s in p.specs" :key="s.k">
              <dt>{{ s.k }}</dt>
              <dd>{{ s.v }}</dd>
            </template>
          </dl>
          <p class="prod-value"><strong>价值:</strong>{{ p.value }}</p>
        </div>
      </div>
    </section>

    <!-- 选型矩阵 -->
    <section class="container section-title">
      <div class="eyebrow">SELECTION GUIDE</div>
      <h2>选型矩阵 · 按场景找产品</h2>
      <p class="lede">下表为常见建筑类型与推荐产品系列的对应关系,具体配置以项目设计为准。</p>
      <div class="matrix-wrap">
        <table class="matrix">
          <thead>
            <tr>
              <th>应用场景</th>
              <th>探测器</th>
              <th>现场模块</th>
              <th>控制器</th>
              <th>配套系统</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in matrix" :key="row.scene">
              <td class="scene-cell">{{ row.scene }}</td>
              <td>{{ row.detectors }}</td>
              <td>{{ row.modules }}</td>
              <td>{{ row.controllers }}</td>
              <td>{{ row.support }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <!-- CTA -->
    <section class="container section-title">
      <div class="eyebrow">FURTHER READING</div>
      <h2>下载完整产品手册 · 获取详细参数</h2>
      <p class="lede">
        所有具体技术参数、容量、距离、点数等指标,请以《海湾火灾自动报警及消防联动控制系统
        产品手册 Version 202512》为准。可通过下方按钮联系海湾获取手册与项目方案设计支持。
      </p>
      <div style="display: flex; gap: 16px; flex-wrap: wrap; margin-top: 16px;">
        <button class="btn btn-solid" @click="$emit('navigate', 'contact')">联系海湾工程师</button>
        <button class="btn btn-dark" @click="$emit('navigate', 'home')">返回首页</button>
      </div>
    </section>

    <footer class="foot">
      <div class="container foot-inner">
        <div class="foot-meta">? 海湾安全技术有限公司　Version 202512</div>
        <div class="foot-disclaimer">
          本网站展示的产品信息仅供参考,不构成具体承诺或保证。海湾保留对相关产品配置、功能及技术信息进行更新调整的权利。
        </div>
      </div>
    </footer>
  </main>
</template>

<script setup>
import { ref, watch, onMounted, onUnmounted, nextTick } from 'vue'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

const props = defineProps({ highlightModel: { type: String, default: '' } })
const emit = defineEmits(['navigate', 'clearTarget'])

const categoriesRef = ref(null)
let ctxCategories = null
onMounted(() => {
  ctxCategories = gsap.context(() => {
    gsap.set(".cat-card", { opacity: 0, y: 60 })
    gsap.set(".cat-num", { scale: 0, rotation: 180 })
    gsap.to(".cat-card", {
      opacity: 1, y: 0,
      duration: 0.8,
      stagger: 0.08,
      ease: "power3.out",
      scrollTrigger: { trigger: ".cat-grid", start: "top 80%", once: true }
    })
    gsap.to(".cat-num", {
      scale: 1, rotation: 0,
      duration: 0.9,
      stagger: 0.08,
      delay: 0.25,
      ease: "back.out(1.7)",
      scrollTrigger: { trigger: ".cat-grid", start: "top 80%", once: true }
    })
  }, categoriesRef.value)

})

onUnmounted(() => { if (ctxCategories) ctxCategories.revert() })

function onCardEnter(e) { e.currentTarget.style.transition = "transform 0.15s ease-out" }
function onCardMove(e) {
  const card = e.currentTarget
  const rect = card.getBoundingClientRect()
  const x = ((e.clientX - rect.left) / rect.width - 0.5) * 2
  const y = ((e.clientY - rect.top) / rect.height - 0.5) * 2
  card.style.setProperty("--rx", (-y * 8) + "deg")
  card.style.setProperty("--ry", (x * 8) + "deg")
}
function onCardLeave(e) {
  const card = e.currentTarget
  card.style.transition = "transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1)"
  card.style.removeProperty("--rx")
  card.style.removeProperty("--ry")
  setTimeout(() => { card.style.transition = "" }, 600)
}


import imgJB200H from '../assets/products/alarm_controllers/JB-QB-GST200H-2_01.jpeg'
import imgGST500H from '../assets/products/alarm_controllers/JB-QG-GST500H_01.jpeg'
import imgGSTDYN9201 from '../assets/products/detectors/GST-DYN-9201_01.jpeg'
import imgGSTLD8301 from '../assets/products/field_modules/GST-LD-8301_01.jpeg'
import imgGSTLD8302 from '../assets/products/field_modules/GST-LD-8302_01.jpeg'
import imgGSTFX90xx from '../assets/products/detectors/GST-FX-90xx_01.jpeg'

const categories = [
  { id: 'detectors', num: 'I', title: '火灾探测器及接口部件',
    desc: '构建系统感知前端,在火灾早期识别烟、温、光、火焰、气体等异常信号。',
    items: [
      '点型感烟火灾探测器 GST-DGNK 系列',
      '点型感温火灾探测器',
      '点型紫外火焰探测器',
      '线型光束感烟火灾探测器',
      '吸气式感烟火灾探测系统',
      '图像型火灾探测系统',
      '可燃气体探测器',
      '各类接口部件',
    ],
  },
  { id: 'modules', num: 'II', title: '现场模块及指示部件',
    desc: '搭建探测与控制之间的桥梁,完成现场联动与人员告知。',
    items: [
      'GST-LD-8301 输入模块',
      'GST-LD-8302 输出模块',
      'GST-LD-8303 输入 / 输出模块',
      '手动火灾报警按钮',
      '火灾声光警报器',
      '火灾显示盘',
    ],
  },
  { id: 'controllers', num: 'III', title: '火灾报警 / 消防联动控制器',
    desc: '系统中枢,集中接收探测信号、按预设逻辑下发联动指令。',
    items: [
      'JB-QB-GST200 系列火灾报警控制器',
      'JB-QG-GST500 系列火灾报警控制器',
      'GST-DGNK 系列控制器',
      '消防联动控制器',
      '多机联网控制器',
      '图形显示与远程监控',
    ],
  },
  { id: 'support', num: 'IV', title: '消防配套系统',
    desc: '广播、电话、电源、显示、机柜、配套软件等辅助子系统。',
    items: [
      '消防应急广播系统',
      '消防电话系统',
      '消防电源 / UPS',
      '图形显示装置 / CRT / TFT',
      '配套机柜',
      '配套调试与维护软件',
    ],
  },
]

const featured = [
  {
    model: 'JB-QB-GST200H/2',
    cat: '火灾报警控制器',
    title: 'JB-QB-GST200H/2 火灾报警控制器',
    summary: '海湾经典壁挂式火灾报警控制器,适用于中小型单体建筑及连锁商业网点。',
    specs: [
      { k: '类型',  v: '壁挂式火灾报警控制器' },
      { k: '容量',  v: '详见产品手册' },
      { k: '总线',  v: '海湾两总线 / CAN 总线' },
      { k: '显示',  v: 'LCD 中文液晶显示屏' },
      { k: '认证',  v: 'CCC / CE' },
    ],
    value: '结构紧凑、安装便捷、稳定可靠,适合多层住宅、小型商业、综合体楼层等场景的统一报警管理。',
    image: imgJB200H,
  },
  {
    model: 'JB-QG-GST500H',
    cat: '火灾报警控制器(联动型)',
    title: 'JB-QG-GST500H 火灾报警控制器(联动型)',
    summary: '适用于中大型项目的联动型控制器,可扩展性强,支持多机联网与图形显示。',
    specs: [
      { k: '类型',  v: '联动型火灾报警控制器' },
      { k: '容量',  v: '详见产品手册' },
      { k: '联网',  v: '支持 CAN 总线 / RS485 / 以太网' },
      { k: '联动',  v: '可编程逻辑,联动控制输出' },
      { k: '认证',  v: 'CCC / UL / CE' },
    ],
    value: '为大中型建筑、超高层、储能电站等复杂场景提供集中报警 + 联动控制的一体化方案。',
    image: imgGST500H,
  },
  {
    model: 'GST-DYN-9201',
    cat: '点型感烟火灾探测器',
    title: '点型感烟火灾探测器',
    summary: '基于光电感烟原理,适用于一般工业与民用建筑的火灾早期探测。',
    specs: [
      { k: '原理',  v: '光电感烟' },
      { k: '工作电压', v: '总线供电 24V' },
      { k: '指示',  v: '正常 / 火警状态指示灯' },
      { k: '兼容',  v: '海湾全系列控制器' },
      { k: '认证',  v: 'CCC' },
    ],
    value: '为办公、酒店、住宅、商场等场景提供稳定可靠的前端感知,误报率低。',
    image: imgGSTDYN9201,
  },
  {
    model: 'GST-LD-8301',
    cat: '输入模块',
    title: 'GST-LD-8301 输入模块',
    summary: '用于接收现场主动型设备(如水流指示器、压力开关)的开关量信号。',
    specs: [
      { k: '类型',  v: '总线输入模块' },
      { k: '信号',  v: '无源开关量输入' },
      { k: '接线',  v: '两总线无极性' },
      { k: '安装',  v: '导轨 / 底座安装' },
      { k: '认证',  v: 'CCC' },
    ],
    value: '完成现场设备状态接入,是消防联动系统可靠运行的关键环节。',
    image: imgGSTLD8301,
  },
  {
    model: 'GST-LD-8302',
    cat: '输出模块',
    title: 'GST-LD-8302 输出模块',
    summary: '用于控制器向现场设备(如警铃、广播、卷帘)下发联动控制信号。',
    specs: [
      { k: '类型',  v: '总线输出模块' },
      { k: '输出',  v: '无源常开 / 常闭触点' },
      { k: '接线',  v: '两总线无极性' },
      { k: '反馈',  v: '支持动作反馈输入' },
      { k: '认证',  v: 'CCC' },
    ],
    value: '通过统一的联动总线,实现从控制器到末端设备的高效驱动与状态反馈。',
    image: imgGSTLD8302,
  },
  {
    model: 'GST-FX-90xx',
    cat: '吸气式感烟火灾探测系统',
    title: '吸气式感烟火灾探测系统',
    summary: '通过主动吸气采样实现极早期烟雾探测,适用于数据中心、洁净厂房、储能场景。',
    specs: [
      { k: '原理',  v: '主动吸气 + 激光散射' },
      { k: '灵敏度', v: '四级可调,极早期预警' },
      { k: '采样管', v: '毛细管 / 主管路可选' },
      { k: '应用',  v: '数据中心、储能、博物馆' },
      { k: '认证',  v: 'CCC / LPCB' },
    ],
    value: '在火灾萌发阶段即可识别烟雾,为关键设施提供宝贵的处置时间与极早期预警能力。',
    image: imgGSTFX90xx,
  },
]

const matrix = [
  { scene: '高层写字楼',     detectors: '点型感烟 + 感温',  modules: '输入 / 输出模块', controllers: 'JB-QG-GST500 系列', support: '广播 / 电话 / 电源' },
  { scene: '商业综合体',     detectors: '点型感烟 + 声光',  modules: '输入 / 输出 / 按钮', controllers: 'GST500 + 联网',     support: '图形显示 + 广播' },
  { scene: '酒店与餐饮',     detectors: '点型感烟 + 感温',  modules: '输入 / 输出',       controllers: 'JB-QB-GST200 系列', support: '电话 / 电源' },
  { scene: '工厂与仓储',     detectors: '紫外火焰 + 感温',  modules: '输入 / 输出',       controllers: 'GST500 联动型',     support: '广播 + 图形显示' },
  { scene: '储能电站',       detectors: '吸气式 + 感烟 + 气体', modules: '输入 / 输出',  controllers: 'JB-QG-GST500 联网', support: '广播 + UPS 电源' },
  { scene: '文博场馆',       detectors: '吸气式 + 图像型',  modules: '输入 / 输出',       controllers: 'GST500 + 图形显示', support: '广播 + 远程监控' },
  { scene: '智慧社区',       detectors: '点型感烟 + 感温',  modules: '输入 / 输出 + 按钮', controllers: 'JB-QB-GST200 联网', support: '物联网 + 远程监控' },
  { scene: '超高层建筑',     detectors: '点型感烟 + 感温 + 线型光束', modules: '全系列',   controllers: 'GST500 多机联网',   support: '广播 + 电话 + 电源' },
]

function scrollToHighlight() {
  if (!props.highlightModel) return
  nextTick(() => {
    const sel = '.prod-detail[data-model="' + props.highlightModel + '"]'
    const el = document.querySelector(sel)
    if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' })
    setTimeout(() => emit('clearTarget'), 2500)
  })
}

watch(() => props.highlightModel, scrollToHighlight)
onMounted(() => { if (props.highlightModel) scrollToHighlight() })
</script>

<style scoped>
.prod-detail.is-highlight { outline: 2px solid #c8a96a; outline-offset: 6px; background: rgba(200,169,106,0.08); animation: prod-pulse 2.4s ease-out 1; }
@keyframes prod-pulse { 0% { box-shadow: 0 0 0 0 rgba(200,169,106,0.55); } 60% { box-shadow: 0 0 0 22px rgba(200,169,106,0); } 100% { box-shadow: 0 0 0 0 rgba(200,169,106,0); } }
.products { background: var(--paper); }

.prod-hero {
  position: relative;
  background: linear-gradient(180deg, rgba(12, 14, 18, 0.82) 0%, rgba(12, 14, 18, 0.45) 35%, rgba(12, 14, 18, 0.35) 55%, rgba(12, 14, 18, 0.7) 100%);
  color: #fff;
  padding: 110px 0 80px;
  border-bottom: 1px solid var(--ink-3);
  overflow: hidden;
  --mx: 0;
  --my: 0;
}
.prod-hero-inner { position: relative; z-index: 1; }
.prod-hero .eyebrow {
  font-size: 12px;
  letter-spacing: 0.4em;
  color: var(--gold);
  margin-bottom: 18px;
  text-transform: uppercase;
}
.prod-hero h1 {
  color: #fff;
  font-size: 52px;
  margin-bottom: 18px;
}
.prod-hero .lede {
  color: rgba(255,255,255,0.78);
  font-size: 16px;
  max-width: 760px;
  line-height: 1.85;
}

/* 分类卡 */
.cat-grid {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 28px;
  perspective: 1200px;
}
.cat-card {
  background: #fff;
  border: 1px solid var(--line);
  padding: 36px 32px;
  border-top: 2px solid var(--gold);
  position: relative;
  cursor: default;
  transform-style: preserve-3d;
  transform: perspective(800px) rotateX(var(--rx, 0deg)) rotateY(var(--ry, 0deg)) translateY(var(--ty, 0px));
  transition: transform 0.4s cubic-bezier(0.2, 0.8, 0.2, 1),
              border-color 0.4s ease,
              background 0.4s ease,
              box-shadow 0.4s ease;
  will-change: transform;
  overflow: hidden;
}
.cat-card::before {
  content: "";
  position: absolute;
  top: 0; left: 50%;
  transform: translateX(-50%);
  width: 0;
  height: 2px;
  background: var(--gold);
  transition: width 0.5s cubic-bezier(0.2, 0.8, 0.2, 1);
  pointer-events: none;
  z-index: 1;
}
.cat-card:hover {
  --ty: -6px;
  border-color: var(--gold);
  background: var(--paper-2);
  box-shadow: 0 16px 40px rgba(12, 14, 18, 0.10);
}
.cat-card:hover::before {
  width: 100%;
}
.cat-num {
  font-family: var(--serif);
  font-size: 32px;
  color: var(--gold);
  letter-spacing: 0.08em;
  margin-bottom: 10px;
  display: inline-block;
  line-height: 1;
  transform: translateZ(20px);
}
.cat-card h3 {
  margin-bottom: 10px;
  transform: translateZ(10px);
}
.cat-desc {
  color: var(--text-soft);
  font-size: 15px;
  margin-bottom: 18px;
  line-height: 1.75;
  transform: translateZ(5px);
}
.cat-line { height: 1px; background: var(--line); margin-bottom: 16px; }
.cat-card ul { list-style: none; padding: 0; margin: 0; transform: translateZ(5px); }
@media (hover: none) {
  .cat-card, .cat-card:hover { transform: none; }
  .cat-card::before, .cat-card:hover::before { display: none; }
}
.cat-line { height: 1px; background: var(--line); margin-bottom: 16px; }
.cat-card ul { list-style: none; padding: 0; margin: 0; }
.cat-card li {
  font-size: 14px;
  padding: 7px 0;
  border-bottom: 1px dashed var(--line);
  color: var(--text);
}
.cat-card li:last-child { border-bottom: 0; }
@media (max-width: 760px) { .cat-grid { grid-template-columns: 1fr; } }

/* 单品详情 */
.prod-detail {
  display: grid;
  grid-template-columns: 1fr 1.4fr;
  gap: 48px;
  margin-top: 40px;
  background: #fff;
  border: 1px solid var(--line);
  padding: 48px;
}
.prod-detail.flip { grid-template-columns: 1.4fr 1fr; }
.prod-detail.flip .prod-visual { order: 2; }
.prod-detail.flip .prod-info   { order: 1; }
.prod-visual {
  background: var(--ink);
  color: #fff;
  padding: 36px;
  border-top: 2px solid var(--gold);
  position: relative;
  min-height: 320px;
}
.prod-tag {
  font-size: 11px;
  letter-spacing: 0.4em;
  color: var(--gold);
  margin-bottom: 18px;
}
.prod-model {
  font-family: var(--serif);
  font-size: 28px;
  color: #fff;
  letter-spacing: 0.04em;
  margin-bottom: 6px;
}
.prod-cat { font-size: 13px; color: rgba(255,255,255,0.6); letter-spacing: 0.12em; }
.prod-pattern {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 6px;
  margin-top: 28px;
}
.prod-pattern span {
  height: 6px;
  background: rgba(200,169,106,0.25);
  display: block;
}
.prod-pattern span:nth-child(2n) { background: rgba(200,169,106,0.55); }
.prod-pattern span:nth-child(3n) { background: rgba(200,169,106,0.85); }

.prod-info h3 { font-size: 22px; margin-bottom: 12px; }
.prod-summary {
  color: var(--text-soft);
  font-size: 15px;
  line-height: 1.8;
  margin-bottom: 22px;
}
.prod-spec {
  display: grid;
  grid-template-columns: 130px 1fr;
  gap: 8px 16px;
  margin: 0 0 22px;
  padding: 18px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}
.prod-spec dt {
  font-size: 12px;
  letter-spacing: 0.16em;
  color: var(--text-soft);
  padding: 6px 0;
}
.prod-spec dd {
  font-size: 14px;
  color: var(--text);
  padding: 6px 0;
  margin: 0;
  border-bottom: 1px dashed var(--line);
}
.prod-spec dt:nth-last-of-type(1) + dd,
.prod-spec dt:last-of-type           { border-bottom: 0; }
.prod-value {
  font-size: 14px;
  color: var(--text);
  line-height: 1.8;
}
.prod-value strong { color: var(--ink); font-weight: 600; }

@media (max-width: 760px) {
  .prod-detail, .prod-detail.flip { grid-template-columns: 1fr; padding: 28px; }
  .prod-detail.flip .prod-visual { order: 0; }
  .prod-detail.flip .prod-info   { order: 1; }
}

/* 选型矩阵 */
.matrix-wrap { overflow-x: auto; margin-top: 32px; }
.matrix {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border: 1px solid var(--line);
}
.matrix th, .matrix td {
  text-align: center;
  padding: 20px 24px;
  font-size: 14px;
  border-bottom: 1px solid var(--line);
  vertical-align: middle;
}
.matrix th:first-child, .matrix td:first-child { padding-left: 30px; padding-right: 40px; }
.matrix th:nth-child(2), .matrix td:nth-child(2) { padding-left: 40px; }
.matrix th:last-child, .matrix td:last-child { padding-right: 30px; }
.matrix th {
  background: var(--ink);
  color: var(--gold);
  font-family: var(--serif);
  font-weight: 500;
  letter-spacing: 0.12em;
}
.matrix tr:nth-child(even) td { background: var(--paper-2); }
.matrix td.scene-cell { font-family: var(--serif); color: var(--ink); font-weight: 500; }

.foot {
  background: #06070a;
  color: rgba(255,255,255,0.6);
  padding: 48px 0 32px;
  border-top: 1px solid var(--ink-3);
  margin-top: 80px;
}
.foot-inner { display: flex; flex-direction: column; gap: 14px; }
.foot-meta { font-size: 13px; }
.foot-disclaimer {
  font-size: 12px;
  color: rgba(255,255,255,0.42);
  max-width: 760px;
  padding-top: 12px;
  border-top: 1px solid var(--ink-3);
}

@media (max-width: 640px) {
  .prod-hero { padding: 80px 0 56px; }
  .prod-hero h1 { font-size: 34px; }
  .prod-detail { padding: 24px; }
  .prod-visual { padding: 24px; min-height: 220px; }
}
.prod-photo { display: block; max-width: 100%; height: auto; margin: 22px auto 0; }

.prism-bg {
  position: absolute;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
  background: radial-gradient(ellipse at 30% 40%, rgba(120, 70, 20, 0.35) 0%, transparent 60%), radial-gradient(ellipse at 70% 60%, rgba(40, 60, 110, 0.30) 0%, transparent 60%);
  transform: translate(calc(var(--mx) * 30px), calc(var(--my) * 20px));
  transition: transform 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}
.prism-blob {
  position: absolute;
  border-radius: 50%;
  filter: blur(50px);
  opacity: 0.75;
  mix-blend-mode: screen;
  will-change: transform, opacity;
}
.prism-blob-1 { width: 560px; height: 560px; left: -80px; top: -60px;  background: radial-gradient(circle, #c8a96a 0%, rgba(200,169,106,0) 70%); animation: prism-float-1 10s ease-in-out infinite; }
.prism-blob-2 { width: 520px; height: 520px; right: -100px; top: 18%;    background: radial-gradient(circle, #6a8cc8 0%, rgba(106,140,200,0) 70%); animation: prism-float-2 13s ease-in-out infinite; }
.prism-blob-3 { width: 460px; height: 460px; left: 38%;    bottom: -120px; background: radial-gradient(circle, #c878c8 0%, rgba(200,120,200,0) 70%); animation: prism-float-3 16s ease-in-out infinite; }
@keyframes prism-float-1 { 0% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.75; } 25% { transform: translate(80px,40px) scale(1.18) rotate(40deg); opacity: 0.95; } 50% { transform: translate(160px,-20px) scale(1.05) rotate(80deg); opacity: 0.7; } 75% { transform: translate(60px,60px) scale(1.22) rotate(120deg); opacity: 0.9; } 100% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.75; } }
@keyframes prism-float-2 { 0% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.7; } 25% { transform: translate(-100px,50px) scale(0.92) rotate(-30deg); opacity: 0.85; } 50% { transform: translate(-180px,-40px) scale(1.15) rotate(-70deg); opacity: 0.65; } 75% { transform: translate(-60px,80px) scale(0.88) rotate(-110deg); opacity: 0.95; } 100% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.7; } }
@keyframes prism-float-3 { 0% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.8; } 25% { transform: translate(50px,-60px) scale(1.1) rotate(50deg); opacity: 0.95; } 50% { transform: translate(-40px,-120px) scale(0.95) rotate(100deg); opacity: 0.7; } 75% { transform: translate(60px,-40px) scale(1.2) rotate(160deg); opacity: 0.9; } 100% { transform: translate(0,0) scale(1) rotate(0deg); opacity: 0.8; } }
</style>
