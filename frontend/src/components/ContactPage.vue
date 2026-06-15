<template>
  <main class="contact">
    <!-- HERO -->
    <section class="contact-hero">
      <div class="prism-bg" aria-hidden="true">
        <div class="prism-blob prism-blob-1"></div>
        <div class="prism-blob prism-blob-2"></div>
        <div class="prism-blob prism-blob-3"></div>
      </div>
      <div class="container contact-hero-inner">
        <div class="eyebrow">CONTACT</div>
        <h1>联系海湾</h1>
        <p class="lede">
          海湾服务网络覆盖全国 100+ 城市,拥有 600+ 资深技术工程师。
          无论您处于方案设计、产品选型、项目调试还是运维阶段,均可通过以下方式与我们建立联系。
        </p>
      </div>
    </section>

    <!-- 联系信息 -->
    <section class="container section-title">
      <div class="eyebrow">GET IN TOUCH</div>
      <h2>海湾安全技术有限公司</h2>
      <p class="lede">成立于 1993 年,总部位于河北秦皇岛,以下为我们常用的对外联系方式。</p>

      <div class="info-grid" ref="infoRef">
        <article class="info-card" @mouseenter="onCardEnter" @mousemove="onCardMove" @mouseleave="onCardLeave">
          <div class="info-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92Z"/></svg></div>
          <div class="info-label">服务热线</div>
          <div class="info-value">400-xxx-xxxx</div>
          <div class="info-sub">7×24 小时技术支持</div>
        </article>
        <article class="info-card" @mouseenter="onCardEnter" @mousemove="onCardMove" @mouseleave="onCardLeave">
          <div class="info-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></div>
          <div class="info-label">商务邮箱</div>
          <div class="info-value">contact@gst.com.cn</div>
          <div class="info-sub">方案咨询 · 项目报价</div>
        </article>
        <article class="info-card" @mouseenter="onCardEnter" @mousemove="onCardMove" @mouseleave="onCardLeave">
          <div class="info-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg></div>
          <div class="info-label">总部地址</div>
          <div class="info-value">河北省秦皇岛开发区长江东道</div>
          <div class="info-sub">海湾工业园</div>
        </article>
        <article class="info-card" @mouseenter="onCardEnter" @mousemove="onCardMove" @mouseleave="onCardLeave">
          <div class="info-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="M3 12h18M12 2.5c2.5 3 4 6.2 4 9.5s-1.5 6.5-4 9.5c-2.5-3-4-6.2-4-9.5s1.5-6.5 4-9.5Z"/></svg></div>
          <div class="info-label">官方网站</div>
          <div class="info-value">www.gst.com.cn</div>
          <div class="info-sub">海湾商城:mall.gst.com.cn</div>
        </article>
      </div>
    </section>

    <!-- 表单 -->
    <section class="container section-title">
      <div class="eyebrow">REQUEST A QUOTE</div>
      <h2>提交需求 · 获取定制方案</h2>
      <p class="lede">填写下方表单,海湾工程师将在 1 个工作日内与您取得联系,提供产品选型与方案设计建议。</p>

      <form class="form" @submit.prevent="onSubmit">
        <div class="form-row">
          <label>
            <span>姓名 <em>*</em></span>
            <input v-model="form.name" type="text" placeholder="请输入您的姓名" required />
          </label>
          <label>
            <span>公司 / 单位</span>
            <input v-model="form.company" type="text" placeholder="所在公司或单位名称" />
          </label>
        </div>
        <div class="form-row">
          <label>
            <span>联系电话 <em>*</em></span>
            <input v-model="form.phone" type="tel" placeholder="例如:13800000000" required />
          </label>
          <label>
            <span>电子邮箱</span>
            <input v-model="form.email" type="email" placeholder="name@company.com" />
          </label>
        </div>
        <div class="form-row">
          <label>
            <span>项目类型 <em>*</em></span>
            <select v-model="form.scene" required>
              <option value="" disabled>请选择项目类型</option>
              <option v-for="s in scenes" :key="s" :value="s">{{ s }}</option>
            </select>
          </label>
          <label>
            <span>项目所在地</span>
            <input v-model="form.city" type="text" placeholder="如:北京市朝阳区" />
          </label>
        </div>
        <label class="form-row-full">
          <span>需求描述 <em>*</em></span>
          <textarea v-model="form.message" rows="6"
            placeholder="请简要描述项目背景、建筑规模、所需产品系列或解决方案等信息。"
            required></textarea>
        </label>

        <div class="form-actions">
          <button type="submit" class="btn btn-solid" :disabled="submitting">
            {{ submitting ? '提交中…' : '提交需求' }}
          </button>
          <span v-if="errorMsg" class="form-error"><span class="form-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0Z"/><path d="M12 9v4M12 17h.01"/></svg></span>{{ errorMsg }}</span>
          <span v-if="submitted" class="form-success"><span class="form-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></span>            已提交。海湾工程师将尽快与您联系。
          </span>
        </div>
      </form>
    </section>

    <!-- 服务承诺 -->
    <section class="container section-title">
      <div class="eyebrow">SERVICE PROMISE</div>
      <h2>服务承诺 · 建筑消防全生命周期伙伴</h2>
      <p class="lede">海湾以遍布全国的服务网络与数字化服务平台,为客户提供建筑消防设施的全生命周期服务。</p>
      <div class="promise-grid" ref="promiseRef">
        <div v-for="p in promises" :key="p.title" class="promise" @mouseenter="onCardEnter" @mousemove="onCardMove" @mouseleave="onCardLeave">
          <div class="promise-title">{{ p.title }}</div>
          <div class="promise-desc">{{ p.desc }}</div>
        </div>
      </div>
    </section>

    <!-- 关注海湾 -->
    <section class="follow">
      <div class="container follow-inner">
        <div>
          <div class="eyebrow" style="color: var(--gold);">FOLLOW US</div>
          <h2 style="color: #fff;">关注海湾 · 第一时间获取行业资讯</h2>
          <p style="color: rgba(255,255,255,0.72); max-width: 620px;">
            关注海湾官方微信或进入"海湾服务"小程序,获取产品手册下载、技术资料、
            培训课程与项目案例。
          </p>
        </div>
        <div class="follow-card">
          <div class="follow-line"><span>官方微信</span><b>海湾安全技术</b></div>
          <div class="follow-line"><span>小程序</span><b>海湾服务</b></div>
          <div class="follow-line"><span>天猫 / 京东</span><b>海湾消防旗舰店</b></div>
        </div>
      </div>
    </section>

    <footer class="foot">
      <div class="container foot-inner">
        <div class="foot-meta">© 海湾安全技术有限公司　Version 202512</div>
        <div class="foot-disclaimer">
          本网站展示的产品信息仅供参考,不构成具体承诺或保证。海湾保留对相关产品配置、功能及技术信息进行更新调整的权利。
        </div>
      </div>
    </footer>
  </main>
</template>

<script setup>
import { reactive, ref, onMounted, onUnmounted } from 'vue'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

const form = reactive({
  name: '', company: '', phone: '', email: '',
  scene: '', city: '', message: ''
})
const submitting = ref(false)
const submitted = ref(false)
const errorMsg = ref('')

const infoRef = ref(null)
const promiseRef = ref(null)
let ctxInfo = null
let ctxPromise = null

onMounted(() => {
  // info-card 入场
  ctxInfo = gsap.context(() => {
    gsap.set(".info-card", { opacity: 0, y: 60 })
    gsap.set(".info-icon", { scale: 0, rotation: 180 })
    gsap.to(".info-card", {
      opacity: 1, y: 0, duration: 0.8, stagger: 0.08, ease: "power3.out",
      scrollTrigger: { trigger: ".info-grid", start: "top 80%", once: true }
    })
    gsap.to(".info-icon", {
      scale: 1, rotation: 0, duration: 0.9, stagger: 0.08, delay: 0.25, ease: "back.out(1.7)",
      scrollTrigger: { trigger: ".info-grid", start: "top 80%", once: true }
    })
  }, infoRef.value)

  // promise 入场
  ctxPromise = gsap.context(() => {
    gsap.set(".promise", { opacity: 0, y: 60 })
    gsap.to(".promise", {
      opacity: 1, y: 0, duration: 0.8, stagger: 0.08, ease: "power3.out",
      scrollTrigger: { trigger: ".promise-grid", start: "top 80%", once: true }
    })
    gsap.set(".promise-title", { scale: 0, rotation: 180 })
    gsap.to(".promise-title", {
      scale: 1, rotation: 0, duration: 0.9, stagger: 0.08, delay: 0.25, ease: "back.out(1.7)",
      scrollTrigger: { trigger: ".promise-grid", start: "top 80%", once: true }
    })
  }, promiseRef.value)
})

onUnmounted(() => {
  if (ctxInfo) ctxInfo.revert()
  if (ctxPromise) ctxPromise.revert()
})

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


const scenes = [
  '商业综合体', '写字楼', '酒店与餐饮',
  '工厂与仓储', '高层与超高层', '文博场馆',
  '储能电站', '智慧社区', '其他',
]

const promises = [
  { title: '专业团队',  desc: '600+ 资深技术工程师,提供专业、智能、高效的服务支持。' },
  { title: '全国网络',  desc: '销售服务网络覆盖全国 100+ 城市,响应及时。' },
  { title: '方案定制',  desc: '根据项目类型、建筑规模与合规要求,量身定制系统方案。' },
  { title: '全生命周期', desc: '从前期设计、产品供货、安装调试到运维升级,一站式陪伴。' },
  { title: '认证保障',  desc: '产品通过 CCC、UL、LPCB、CE、SAI、EAC 等多项认证。' },
  { title: '数字平台',  desc: '依托海湾数字化服务平台,实现设备档案、巡检与远程诊断。' },
]

// 真实提交到 Django 后端 /api/contracts/
// 前端字段 scene/city/message 自动映射到后端 project_type/location/description
const API_URL = '/api/contracts/'

async function onSubmit() {
  submitting.value = true
  errorMsg.value = ''
  try {
    const res = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    })
    const data = await res.json().catch(() => ({}))
    if (!res.ok) {
      let detail = ''
      if (data && data.errors) {
        detail = Object.entries(data.errors)
          .map(function (kv) {
            const k = kv[0], v = kv[1]
            const arr = Array.isArray(v) ? v : [v]
            const msgs = arr.map(function (x) { return (x && x.message) ? x.message : String(x) }).join('; ')
            return k + ': ' + msgs
          })
          .join('；')
      }
      errorMsg.value = (data && (data.error || detail)) || ('提交失败 (HTTP ' + res.status + ')')
      submitting.value = false
      return
    }
    submitted.value = true
    submitting.value = false
    form.name = ''; form.company = ''; form.phone = ''
    form.email = ''; form.scene = ''; form.city = ''; form.message = ''
    setTimeout(function () { submitted.value = false }, 6000)
  } catch (e) {
    errorMsg.value = '网络错误,请稍后重试'
    submitting.value = false
  }
}
</script>

<style scoped>
.contact { background: var(--paper); }

.contact-hero {
  position: relative;
  background: linear-gradient(180deg, rgba(12, 14, 18, 0.82) 0%, rgba(12, 14, 18, 0.45) 35%, rgba(12, 14, 18, 0.35) 55%, rgba(12, 14, 18, 0.7) 100%);
  color: #fff;
  padding: 110px 0 80px;
  border-bottom: 1px solid var(--ink-3);
  overflow: hidden;
  --mx: 0;
  --my: 0;
}
.contact-hero-inner { position: relative; z-index: 1; }
.contact-hero .eyebrow {
  font-size: 12px;
  letter-spacing: 0.4em;
  color: var(--gold);
  margin-bottom: 18px;
  text-transform: uppercase;
}
.contact-hero h1 { color: #fff; font-size: 52px; margin-bottom: 18px; }
.contact-hero .lede {
  color: #fff;
  font-size: 16px;
  max-width: 760px;
  line-height: 1.85;
}

/* 信息卡 */
.info-grid {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 24px;
  perspective: 1200px;
}
.info-card {
  background: #fff;
  border: 1px solid var(--line);
  border-top: 2px solid var(--gold);
  padding: 32px 26px;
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
.info-card::before {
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
.info-card:hover {
  --ty: -6px;
  border-color: var(--gold);
  background: var(--paper-2);
  box-shadow: 0 16px 40px rgba(12, 14, 18, 0.10);
}
.info-card:hover::before { width: 100%; }
.info-icon {
  font-family: var(--serif);
  font-size: 32px;
  color: var(--gold);
  margin-bottom: 10px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  line-height: 1;
  transform: translateZ(20px);
}
.info-icon svg { width: 32px; height: 32px; display: block; }
.form-icon { display: inline-flex; width: 16px; height: 16px; vertical-align: -3px; margin-right: 6px; }
.form-icon svg { width: 100%; height: 100%; display: block; }
.form-error .form-icon, .form-success .form-icon { color: var(--gold-2); }
.info-label {
  font-size: 11px;
  letter-spacing: 0.28em;
  color: var(--text-soft);
  margin-bottom: 8px;
  text-transform: uppercase;
  transform: translateZ(10px);
}
.info-value {
  font-family: var(--serif);
  font-size: 18px;
  color: var(--ink);
  margin-bottom: 6px;
  word-break: break-all;
  transform: translateZ(5px);
}
.info-sub { font-size: 12px; color: var(--text-soft); transform: translateZ(5px); }
@media (max-width: 960px) { .info-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 480px) { .info-grid { grid-template-columns: 1fr; } }
@media (hover: none) {
  .info-card, .info-card:hover { transform: none; }
  .info-card::before, .info-card:hover::before { display: none; }
}

/* 表单 */
.form {
  margin-top: 40px;
  background: #fff;
  border: 1px solid var(--line);
  padding: 40px;
}
.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin-bottom: 22px;
}
.form-row-full { display: block; margin-bottom: 22px; }
.form label > span {
  display: block;
  font-size: 12px;
  letter-spacing: 0.18em;
  color: var(--text-soft);
  text-transform: uppercase;
  margin-bottom: 8px;
}
.form label > span em {
  color: var(--danger);
  font-style: normal;
  margin-left: 4px;
}
.form input, .form select, .form textarea {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid var(--line);
  background: var(--paper);
  font-family: var(--sans);
  font-size: 14px;
  color: var(--text);
  outline: none;
}
.form input:focus, .form select:focus, .form textarea:focus {
  border-color: var(--gold);
  background: #fff;
}
.form textarea { resize: vertical; min-height: 120px; line-height: 1.7; }
.form-actions {
  display: flex;
  align-items: center;
  gap: 20px;
  margin-top: 8px;
}
.form-actions .btn:disabled { opacity: 0.6; cursor: not-allowed; }
.form-success { color: var(--gold-2); font-size: 14px; }
@media (max-width: 640px) {
  .form-row { grid-template-columns: 1fr; }
  .form { padding: 24px; }
}

/* 服务承诺 */
.promise-grid {
  margin-top: 40px;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  perspective: 1200px;
}
.promise {
  background: #fff;
  border-left: 2px solid var(--gold);
  border-top: 1px solid var(--line);
  border-right: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
  padding: 26px 28px;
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
.promise::before {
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
.promise:hover {
  --ty: -6px;
  border-color: var(--gold);
  background: var(--paper-2);
  box-shadow: 0 16px 40px rgba(12, 14, 18, 0.10);
}
.promise:hover::before { width: 100%; }
.promise-title {
  font-family: var(--serif);
  font-size: 18px;
  color: var(--ink);
  margin-bottom: 8px;
  display: inline-block;
  transform: translateZ(20px);
}
.promise-desc {
  font-size: 14px;
  color: var(--text-soft);
  line-height: 1.75;
  transform: translateZ(5px);
}
@media (max-width: 760px) { .promise-grid { grid-template-columns: 1fr; } }
@media (hover: none) {
  .promise, .promise:hover { transform: none; }
  .promise::before, .promise:hover::before { display: none; }
}

/* 关注海湾 */
.follow {
  background: var(--ink);
  color: #fff;
  border-top: 1px solid var(--gold);
  padding: 72px 0;
  margin-top: 96px;
}
.follow-inner {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 48px;
  align-items: center;
}
.follow-card {
  background: var(--ink-2);
  border: 1px solid var(--ink-3);
  border-top: 2px solid var(--gold);
  padding: 28px;
}
.follow-line {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  padding: 14px 0;
  border-bottom: 1px dashed var(--ink-3);
  font-size: 14px;
}
.follow-line:last-child { border-bottom: 0; }
.follow-line span { color: rgba(255,255,255,0.6); letter-spacing: 0.12em; }
.follow-line b { font-family: var(--serif); font-weight: 500; color: var(--gold); }
@media (max-width: 760px) {
  .follow-inner { grid-template-columns: 1fr; }
}

.foot {
  background: #06070a;
  color: rgba(255,255,255,0.6);
  padding: 48px 0 32px;
  border-top: 1px solid var(--ink-3);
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
  .contact-hero { padding: 80px 0 56px; }
  .contact-hero h1 { font-size: 34px; }
}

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
