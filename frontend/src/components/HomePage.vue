<template>
  <main>
    <!-- HERO -->
    <section class="hero">
      <div class="prism-bg" aria-hidden="true">
        <div class="prism-blob prism-blob-1"></div>
        <div class="prism-blob prism-blob-2"></div>
        <div class="prism-blob prism-blob-3"></div>
      </div>
      <div class="container hero-inner">
        <div class="hero-text">
          <h1>引领创新科技<br />捍卫安全真谛</h1>
          <p class="hero-sub">
            海湾®火灾自动报警及消防联动控制系统 — 从前期预警、智能逃生到后期灭火，
            一站式消防整体解决方案提供商，守护每一寸建筑空间。
          </p>
          <div class="hero-cta">
            <button class="btn btn-solid" @click="$emit('navigate', 'products')">了解系统架构</button>
            <button class="btn btn-solid" @click="$emit('navigate', 'contact')">联系海湾工程师</button>
          </div>
        </div>
      </div>

    </section>

    <!-- 数据条 -->
    <section class="metrics">
      <div class="container metrics-grid">
        <div v-for="m in metrics" :key="m.label" class="metric" @mousemove="onMetricMove">
          <div class="metric-num">{{ m.num }}</div>
          <div class="metric-label">{{ m.label }}</div>
          <div class="metric-sub">{{ m.sub }}</div>
        </div>
      </div>
    </section>

    <!-- 系统架构简介 -->
    <section class="container section-title">
      <div class="eyebrow">SYSTEM OVERVIEW</div>
      <h2>火灾自动报警与消防联动 — 全流程系统级方案</h2>
      <p class="lede">
        海湾®火灾自动报警及消防联动控制系统由 <strong>火灾探测器及接口部件</strong>、
        <strong>现场模块及指示部件</strong>、<strong>火灾报警控制器 / 消防联动控制器</strong>、
        <strong>网络接口设备</strong>，以及消防应急广播、消防电话、电源、图形显示装置等
        配套子系统组成，可灵活适配从小型单体建筑到超高层、储能电站、大型场馆与工业场景
        的不同需求。
      </p>
      <hr class="gold-rule" />

      <!-- 系统组成图 -->
      <div class="arch">
        <div class="arch-row">
          <div class="arch-card arch-card--lead">
            <div class="arch-tag">01 · 探测层</div>
            <h3>火灾探测器及接口部件</h3>
            <p>点型感烟 / 感温 / 紫外火焰 / 线型光束感烟 / 吸气式感烟 / 图像型,以及各类接口部件,构成系统感知前端。</p>
          </div>
          <div class="arch-card arch-card--lead">
            <div class="arch-tag">02 · 现场层</div>
            <h3>现场模块及指示部件</h3>
            <p>输入 / 输出模块、手动火灾报警按钮、火灾声光警报器、火灾显示盘,完成现场联动与人员告知。</p>
          </div>
        </div>
        <div class="arch-row arch-row--center">
          <div class="arch-card arch-card--core">
            <div class="arch-tag">03 · 控制层</div>
            <h3>火灾报警 / 消防联动控制器</h3>
            <p>系统中枢,集中接收探测信号、按预设逻辑下发联动指令,典型型号如
              <code>JB-QB-GST200H/2</code>、<code>JB-QG-GST500H</code> 等。</p>
          </div>
        </div>
        <div class="arch-row">
          <div class="arch-card">
            <div class="arch-tag">04 · 传输层</div>
            <h3>网络接口设备</h3>
            <p>CAN 总线 / RS485 / 以太网多协议联网,实现多控制器组网与城市消防远程监控接入。</p>
          </div>
          <div class="arch-card">
            <div class="arch-tag">05 · 配套层</div>
            <h3>辅助配套子系统</h3>
            <p>消防应急广播、消防电话、UPS 电源、图形显示装置、CRT / TFT 显示屏、机柜等。</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 四大产品系列入口 -->
    <section class="container section-title">
      <div class="eyebrow">PRODUCT CATEGORIES</div>
      <h2>四大产品系列 · 构建完整系统</h2>
      <p class="lede">海湾围绕火灾自动报警及消防联动控制系统形成四大产品线,任意组合即可搭建项目所需的全套方案。</p>
      <div class="grid-4 series-grid" ref="seriesRef">
        <article v-for="s in series" :key="s.title" class="series-card"
                 @mouseenter="onSceneEnter"
                 @mousemove="onSceneMove"
                 @mouseleave="onSceneLeave">
          <div class="series-num">{{ s.num }}</div>
          <h3>{{ s.title }}</h3>
          <p>{{ s.desc }}</p>
          <ul>
            <li v-for="item in s.items" :key="item">{{ item }}</li>
          </ul>
        </article>
      </div>
    </section>

    <!-- 应用场景 -->
    <section class="container section-title">
      <div class="eyebrow">APPLICATIONS</div>
      <h2>覆盖全行业 · 服务全场景</h2>
      <p class="lede">海湾产品与服务覆盖商业、工业、住宅、市政、文化等各类建筑场景,典型应用领域如下。</p>
      <div class="scenes" ref="scenesRef">
        <div v-for="sc in scenes" :key="sc.name" class="scene"
             @mouseenter="onSceneEnter"
             @mousemove="onSceneMove"
             @mouseleave="onSceneLeave">
          <div class="scene-icon" aria-hidden="true">{{ sc.glyph }}</div>
          <div class="scene-name">{{ sc.name }}</div>
          <div class="scene-desc">{{ sc.desc }}</div>
        </div>
      </div>
    </section>

    <!-- 资质与认证 -->
    <section class="container section-title">
      <div class="eyebrow">CERTIFICATIONS</div>
      <h2>国内外权威认证 · 品质可追溯</h2>
      <p class="lede">海湾产品通过国内外多项权威认证,符合不同地区与行业的合规要求。</p>
      <div class="cert-loop" aria-label="海湾产品权威认证">
        <div class="cert-track">
          <div v-for="(c, i) in certsDoubled" :key="`a-${i}`" class="cert">{{ c }}</div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta-band">
      <div class="container cta-inner">
        <div>
          <div class="eyebrow" style="color: var(--gold);">NEXT STEP</div>
          <h2 style="color: #fff;">需要为您项目定制消防方案?</h2>
          <p style="color: rgba(255,255,255,0.72); max-width: 620px;">
            海湾拥有 600+ 资深技术工程师,服务网络覆盖全国 100+ 城市,可为商业综合体、
            高层建筑、储能电站、智慧社区等场景提供量身定制的系统设计与产品选型支持。
          </p>
        </div>
        <button class="btn btn-solid" @click="$emit('navigate', 'contact')">联系海湾工程师</button>
      </div>
    </section>

    <!-- 页脚 -->
    <footer class="foot">
      <div class="container foot-inner">
        <div class="foot-brand">
          <span class="brand-mark" style="font-family: var(--serif); font-size: 22px; color: var(--gold); letter-spacing: 0.08em;">GST</span>
          <span style="font-family: var(--serif); letter-spacing: 0.16em; color: rgba(255,255,255,0.7);">海湾安全技术有限公司</span>
        </div>
        <div class="foot-meta">
          <div>引领创新科技　捍卫安全真谛</div>
          <div>© 海湾安全技术有限公司　Version 202512</div>
          <div class="foot-disclaimer">
            本网站展示的产品信息仅供参考,不构成具体承诺或保证。海湾保留对相关产品配置、功能及技术信息进行更新调整的权利。
          </div>
        </div>
      </div>
    </footer>
  </main>
</template>

<script setup>



import { onMounted, onUnmounted, ref } from 'vue';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);

const scenesRef = ref(null);
const seriesRef = ref(null);
let ctxScenes = null;
let ctxSeries = null;

onMounted(() => {
  // 场景卡片入场
  ctxScenes = gsap.context(() => {
    gsap.set('.scene', { opacity: 0, y: 60 });
    gsap.set('.scene-icon', { scale: 0, rotation: 180 });
    gsap.to('.scene', {
      opacity: 1, y: 0,
      duration: 0.8,
      stagger: 0.08,
      ease: 'power3.out',
      scrollTrigger: { trigger: '.scenes', start: 'top 80%', once: true }
    });
    gsap.to('.scene-icon', {
      scale: 1, rotation: 0,
      duration: 0.9,
      stagger: 0.08,
      delay: 0.25,
      ease: 'back.out(1.7)',
      scrollTrigger: { trigger: '.scenes', start: 'top 80%', once: true }
    });
  }, scenesRef.value);

  // 四大产品系列入场
  ctxSeries = gsap.context(() => {
    gsap.set('.series-card', { opacity: 0, y: 60 });
    gsap.set('.series-num',   { scale: 0, rotation: 180 });
    gsap.to('.series-card', {
      opacity: 1, y: 0,
      duration: 0.8,
      stagger: 0.08,
      ease: 'power3.out',
      scrollTrigger: { trigger: '.series-grid', start: 'top 80%', once: true }
    });
    gsap.to('.series-num', {
      scale: 1, rotation: 0,
      duration: 0.9,
      stagger: 0.08,
      delay: 0.25,
      ease: 'back.out(1.7)',
      scrollTrigger: { trigger: '.series-grid', start: 'top 80%', once: true }
    });
  }, seriesRef.value);
});

onUnmounted(() => {
  if (ctxScenes) ctxScenes.revert();
  if (ctxSeries) ctxSeries.revert();
});

function onSceneEnter(e) {
  e.currentTarget.style.transition = 'transform 0.15s ease-out';
}
function onSceneMove(e) {
  const card = e.currentTarget;
  const rect = card.getBoundingClientRect();
  const x = ((e.clientX - rect.left) / rect.width - 0.5) * 2;
  const y = ((e.clientY - rect.top) / rect.height - 0.5) * 2;
  card.style.setProperty('--rx', (-y * 8) + 'deg');
  card.style.setProperty('--ry', (x * 8) + 'deg');
}
function onSceneLeave(e) {
  const card = e.currentTarget;
  card.style.transition = 'transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1)';
  card.style.removeProperty('--rx');
  card.style.removeProperty('--ry');
  setTimeout(() => { card.style.transition = ''; }, 600);
}

const metrics = [
  { num: '30+', label: '行业积淀',     sub: '自 1993 年深耕消防' },
  { num: '100+', label: '城市服务网络', sub: '全国销售服务网点' },
  { num: '600+', label: '资深工程师',   sub: '提供专业智能高效服务' },
  { num: '14',  label: '大产品系列',   sub: '预警—逃生—灭火全流程' },
];





function onHeroMove(e) {
  const rect = e.currentTarget.getBoundingClientRect();
  const x = ((e.clientX - rect.left) / rect.width - 0.5) * 2;  // -1..1
  const y = ((e.clientY - rect.top) / rect.height - 0.5) * 2;
  e.currentTarget.style.setProperty('--mx', x.toFixed(3));
  e.currentTarget.style.setProperty('--my', y.toFixed(3));
}

function onMetricMove(e) {
  const rect = e.currentTarget.getBoundingClientRect();
  e.currentTarget.style.setProperty('--mx', (e.clientX - rect.left) + 'px');
  e.currentTarget.style.setProperty('--my', (e.clientY - rect.top) + 'px');
}

const series = [
  {
    num: 'I',
    title: '火灾探测器及接口部件',
    desc: '构建系统感知前端,精准识别各类火情信号。',
    items: ['点型感烟 / 感温探测器', '点型紫外火焰探测器', '线型光束感烟探测器', '吸气式感烟探测系统', '图像型火灾探测系统'],
  },
  {
    num: 'II',
    title: '现场模块及指示部件',
    desc: '完成现场联动与人员告知,搭建探测与控制之间的桥梁。',
    items: ['输入 / 输出模块', '手动火灾报警按钮', '火灾声光警报器', '火灾显示盘'],
  },
  {
    num: 'III',
    title: '火灾报警 / 联动控制器',
    desc: '系统中枢,集中处理信号并下发联动指令,支持多机联网。',
    items: ['JB-QB-GST200 系列', 'JB-QG-GST500 系列', 'GST-DGNK 系列', '消防联动控制器'],
  },
  {
    num: 'IV',
    title: '消防配套系统',
    desc: '广播、电话、电源、显示、机柜等辅助子系统,确保系统稳定运行。',
    items: ['消防应急广播系统', '消防电话系统', '消防电源 / UPS', '图形显示装置', '配套机柜与软件'],
  },
]

const scenes = [
  { name: '商业综合体',  glyph: '◆', desc: '购物中心、商场、超市' },
  { name: '写字楼',     glyph: '◇', desc: '商务楼宇、办公园区' },
  { name: '酒店与餐饮', glyph: '◈', desc: '星级酒店、连锁餐饮' },
  { name: '工厂与仓储', glyph: '▣', desc: '工业厂房、物流仓储' },
  { name: '高层与超高层', glyph: '▲', desc: '高层办公、住宅塔楼' },
  { name: '文博场馆',   glyph: '◉', desc: '博物馆、图书馆、剧院' },
  { name: '储能电站',   glyph: '◐', desc: '电化学储能、新能源场站' },
  { name: '智慧社区',   glyph: '◍', desc: '住宅小区、智慧物业' },
]

const certs = ['CCC', 'UL', 'LPCB', 'CE', 'SAI', 'EAC']
const certsDoubled = [...certs, ...certs]
</script>

<style scoped>
/* HERO */
.hero {
  position: relative;
  background: linear-gradient(180deg, rgba(12, 14, 18, 0.82) 0%, rgba(12, 14, 18, 0.45) 35%, rgba(12, 14, 18, 0.35) 55%, rgba(12, 14, 18, 0.7) 100%);
  color: #fff;
  padding: 140px 0 120px;
  border-bottom: 1px solid rgba(255,255,255,0.08);
  overflow: hidden;
  --mx: 0;
  --my: 0;
}
.hero-inner { position: relative; z-index: 1; }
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
.prism-blob-1 {
  width: 560px;
  height: 560px;
  left: -80px;
  top: -60px;
  background: radial-gradient(circle, #c8a96a 0%, rgba(200, 169, 106, 0) 70%);
  animation: prism-float-1 10s ease-in-out infinite;
}
.prism-blob-2 {
  width: 520px;
  height: 520px;
  right: -100px;
  top: 18%;
  background: radial-gradient(circle, #6a8cc8 0%, rgba(106, 140, 200, 0) 70%);
  animation: prism-float-2 13s ease-in-out infinite;
}
.prism-blob-3 {
  width: 460px;
  height: 460px;
  left: 38%;
  bottom: -120px;
  background: radial-gradient(circle, #c878c8 0%, rgba(200, 120, 200, 0) 70%);
  animation: prism-float-3 16s ease-in-out infinite;
}
@keyframes prism-float-1 {
  0%   { transform: translate(0, 0) scale(1) rotate(0deg);   opacity: 0.75; }
  25%  { transform: translate(80px, 40px) scale(1.18) rotate(40deg);  opacity: 0.95; }
  50%  { transform: translate(160px, -20px) scale(1.05) rotate(80deg); opacity: 0.7; }
  75%  { transform: translate(60px, 60px) scale(1.22) rotate(120deg); opacity: 0.9; }
  100% { transform: translate(0, 0) scale(1) rotate(0deg);   opacity: 0.75; }
}
@keyframes prism-float-2 {
  0%   { transform: translate(0, 0) scale(1) rotate(0deg);     opacity: 0.7; }
  25%  { transform: translate(-100px, 50px) scale(0.92) rotate(-30deg); opacity: 0.85; }
  50%  { transform: translate(-180px, -40px) scale(1.15) rotate(-70deg); opacity: 0.65; }
  75%  { transform: translate(-60px, 80px) scale(0.88) rotate(-110deg); opacity: 0.95; }
  100% { transform: translate(0, 0) scale(1) rotate(0deg);     opacity: 0.7; }
}
@keyframes prism-float-3 {
  0%   { transform: translate(0, 0) scale(1) rotate(0deg);    opacity: 0.8; }
  25%  { transform: translate(50px, -60px) scale(1.1) rotate(50deg);  opacity: 0.95; }
  50%  { transform: translate(-40px, -120px) scale(0.95) rotate(100deg); opacity: 0.7; }
  75%  { transform: translate(60px, -40px) scale(1.2) rotate(160deg);  opacity: 0.9; }
  100% { transform: translate(0, 0) scale(1) rotate(0deg);    opacity: 0.8; }
}
.hero-inner { text-align: center; }
.hero-inner { text-align: center; }
.hero-eyebrow {
  font-size: 12px;
  letter-spacing: 0.4em;
  color: var(--gold);
  margin-bottom: 28px;
  text-transform: uppercase;
}
.hero h1 {
  color: #fff;
  font-size: 56px;
  line-height: 1.18;
  margin-bottom: 24px;
}
.hero-sub {
  color: rgba(255,255,255,0.78);
  font-size: 17px;
  max-width: 720px;
  margin: 0 auto 40px;
  line-height: 1.85;
}
.hero-cta { display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }



.hero-card {
  padding: 24px 26px;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  z-index: 1;
}
.hero-card-num {
  font-family: var(--serif);
  font-size: 12px;
  letter-spacing: 0.32em;
  color: var(--gold);
  margin-bottom: 8px;
}
.hero-card h3 {
  font-family: var(--serif);
  font-size: 22px;
  color: var(--gold);
  margin: 0 0 12px;
  letter-spacing: 0.04em;
}
.hero-card p {
  font-size: 13px;
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.78);
  margin: 0;
}
@media (max-width: 960px) { .hero h1 { font-size: 38px; } }
/* METRICS */
.metrics {
  background: var(--ink);
  color: #fff;
  border-bottom: 1px solid var(--ink-3);
  position: relative;
}
.metrics-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 0;
}
.metric {
  --mx: 50%;
  --my: 50%;
  position: relative;
  padding: 72px 24px;
  text-align: center;
  border-right: 1px solid rgba(255, 255, 255, 0.08);
  overflow: hidden;
  cursor: default;
  isolation: isolate;
}
.metric:last-child { border-right: 0; }
.metric::before {
  content: "";
  position: absolute;
  inset: 0;
  background: radial-gradient(circle 260px at var(--mx) var(--my), rgba(200, 169, 106, 0.22), rgba(200, 169, 106, 0) 70%);
  opacity: 0;
  transition: opacity 0.5s ease;
  pointer-events: none;
  z-index: -1;
}
.metric:hover::before { opacity: 1; }
.metric-num {
  font-family: var(--serif);
  font-size: 64px;
  line-height: 1;
  color: var(--gold);
  letter-spacing: 0.04em;
  margin-bottom: 18px;
  font-weight: 500;
}
.metric-label {
  font-family: var(--serif);
  font-size: 17px;
  color: #fff;
  letter-spacing: 0.12em;
  margin-bottom: 8px;
  font-weight: 500;
}
.metric-sub {
  font-size: 13px;
  color: rgba(255, 255, 255, 0.55);
  letter-spacing: 0.04em;
}
@media (max-width: 960px) {
  .metrics-grid { grid-template-columns: repeat(2, 1fr); }
  .metric { border-right: 0; border-bottom: 1px solid rgba(255, 255, 255, 0.08); }
  .metric:nth-child(odd) { border-right: 1px solid rgba(255, 255, 255, 0.08); }
  .metric:nth-last-child(-n+2) { border-bottom: 0; }
  .metric-num { font-size: 48px; }
  .metric { padding: 48px 16px; }
}

/* 架构图 */
.arch { margin-top: 32px; }
.arch-row { display: grid; gap: 24px; margin-bottom: 24px; }
.arch-row--center { grid-template-columns: 1fr; }
.arch-card {
  background: #fff;
  border: 1px solid var(--line);
  border-top: 2px solid var(--gold);
  padding: 32px;
}
.arch-card--lead { background: var(--paper-2); }
.arch-card--core {
  background: var(--ink);
  color: #fff;
  border-top-color: var(--gold);
  padding: 40px 32px;
}
.arch-card--core h3, .arch-card--core p { color: #fff; }
.arch-card--core p { color: rgba(255,255,255,0.78); }
.arch-card--core code { color: var(--gold); }
.arch-tag {
  font-size: 11px;
  letter-spacing: 0.32em;
  color: var(--gold-2);
  margin-bottom: 12px;
}
.arch-card h3 { margin-bottom: 10px; }
.arch-card p { color: var(--text-soft); font-size: 15px; line-height: 1.75; }
.arch-card code {
  font-family: var(--sans);
  font-size: 13px;
  color: var(--ink);
  background: var(--paper-2);
  padding: 2px 6px;
}
.arch-row:not(.arch-row--center) { grid-template-columns: 1fr 1fr; }
@media (max-width: 760px) {
  .arch-row:not(.arch-row--center) { grid-template-columns: 1fr; }
}

/* 四大系列 */
.series-grid {
  margin-top: 40px;
  perspective: 1200px;
}
.series-card {
  background: #fff;
  border: 1px solid var(--line);
  padding: 32px 28px;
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
/* 顶部金色 underline,hover 时从中心向两边展开 */
.series-card::before {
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
.series-card:hover {
  --ty: -6px;
  border-color: var(--gold);
  background: var(--paper-2);
  box-shadow: 0 16px 40px rgba(12, 14, 18, 0.10);
}
.series-card:hover::before {
  width: 100%;
}
.series-num {
  font-family: var(--serif);
  font-size: 36px;
  color: var(--gold);
  margin-bottom: 16px;
  letter-spacing: 0.06em;
  display: inline-block;
  line-height: 1;
  transform: translateZ(20px);
}
.series-card h3 {
  font-size: 18px;
  margin-bottom: 12px;
  transform: translateZ(10px);
}
.series-card p {
  color: var(--text-soft);
  font-size: 14px;
  line-height: 1.7;
  margin-bottom: 16px;
  transform: translateZ(5px);
}
.series-card ul {
  list-style: none;
  padding: 0;
  margin: 0;
  border-top: 1px solid var(--line);
  padding-top: 14px;
  transform: translateZ(5px);
}
.series-card li {
  font-size: 13px;
  color: var(--text);
  padding: 6px 0;
  border-bottom: 1px dashed var(--line);
}
.series-card li:last-child { border-bottom: 0; }
/* 触屏设备关掉 3D 和上浮 */
@media (hover: none) {
  .series-card, .series-card:hover { transform: none; }
  .series-card::before, .series-card:hover::before { display: none; }
}
/* 场景 */
.scenes {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  perspective: 1200px;
}
.scene {
  position: relative;
  background: #fff;
  border: 1px solid var(--line);
  padding: 32px 24px 28px;
  text-align: center;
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
/* 顶部金色 underline,hover 时从中心向两边展开 */
.scene::before {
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
.scene:hover {
  --ty: -6px;
  border-color: var(--gold);
  background: var(--paper-2);
  box-shadow: 0 16px 40px rgba(12, 14, 18, 0.10);
}
.scene:hover::before {
  width: 100%;
}
.scene-icon {
  display: inline-block;
  font-family: var(--serif);
  font-size: 36px;
  color: var(--gold);
  margin-bottom: 10px;
  line-height: 1;
  /* GSAP 会设置 transform,但 fallback 给一个 */
  transform: translateZ(20px);
}
.scene-name {
  font-family: var(--serif);
  font-size: 17px;
  color: var(--ink);
  margin-bottom: 4px;
  font-weight: 500;
  transform: translateZ(10px);
}
.scene-desc { font-size: 12px; color: var(--text-soft); letter-spacing: 0.04em; transform: translateZ(5px); }
@media (max-width: 960px) {
  .scenes { grid-template-columns: repeat(2, 1fr); }
  /* 移动端关掉 3D 倾斜,保留基础 hover */
  .scene { transform: translateY(var(--ty, 0px)); }
  .scene:hover { --ty: -4px; }
}
@media (max-width: 480px) {
  .scenes { grid-template-columns: 1fr; }
}
/* 触屏设备(没有 hover)关掉所有 3D 和上浮 */
@media (hover: none) {
  .scene, .scene:hover { transform: none; }
  .scene::before, .scene:hover::before { display: none; }
}

/* 认证 */
.cert-loop {
  position: relative;
  margin-top: 32px;
  overflow: hidden;
  /* fade 蒙层颜色随 section 背景,默认纸色 */
  --fade-color: var(--paper);
}
.cert-loop::before,
.cert-loop::after {
  content: "";
  position: absolute;
  top: 0; bottom: 0;
  width: 80px;
  pointer-events: none;
  z-index: 2;
}
.cert-loop::before {
  left: 0;
  background: linear-gradient(to right, var(--fade-color), transparent);
}
.cert-loop::after {
  right: 0;
  background: linear-gradient(to left, var(--fade-color), transparent);
}
.cert-track {
  display: flex;
  gap: 16px;
  width: max-content;
  animation: cert-scroll 30s linear infinite;
  will-change: transform;
}
.cert-loop:hover .cert-track {
  animation-play-state: paused;
}
@keyframes cert-scroll {
  0%   { transform: translate3d(0, 0, 0); }
  100% { transform: translate3d(-50%, 0, 0); }
}
.cert {
  flex: 0 0 180px;
  background: var(--ink);
  color: var(--gold);
  text-align: center;
  padding: 28px 12px;
  font-family: var(--serif);
  font-size: 22px;
  letter-spacing: 0.16em;
  border: 1px solid var(--ink-3);
  border-top: 2px solid var(--gold);
}
@media (max-width: 960px) {
  /* 移动端:不滚动,改成 3 列 grid */
  .cert-loop::before, .cert-loop::after { display: none; }
  .cert-track {
    animation: none;
    width: auto;
    flex-wrap: wrap;
    justify-content: center;
  }
  .cert { flex: 0 0 calc((100% - 32px) / 3); }
}
@media (max-width: 480px) {
  .cert { flex: 0 0 calc((100% - 16px) / 2); }
}
/* CTA Band */
.cta-band {
  background: var(--ink);
  color: #fff;
  border-top: 1px solid var(--gold);
  margin-top: 96px;
  padding: 72px 0;
}
.cta-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 32px;
}
@media (max-width: 760px) {
  .cta-inner { flex-direction: column; align-items: flex-start; }
}

/* 页脚 */
.foot {
  background: #06070a;
  color: rgba(255,255,255,0.6);
  padding: 56px 0 36px;
  border-top: 1px solid var(--ink-3);
}
.foot-inner { display: flex; flex-direction: column; gap: 18px; }
.foot-brand { display: flex; align-items: baseline; gap: 14px; }
.foot-meta { font-size: 13px; line-height: 1.9; }
.foot-disclaimer {
  margin-top: 14px;
  padding-top: 14px;
  border-top: 1px solid var(--ink-3);
  font-size: 12px;
  color: rgba(255,255,255,0.42);
  max-width: 760px;
}

@media (max-width: 640px) {
  .hero { padding: 96px 0 72px; }
  .hero h1 { font-size: 36px; }
  .hero-sub { font-size: 15px; }
  .metric-num { font-size: 40px; }
  .metric { padding: 36px 16px; }
}
</style>
