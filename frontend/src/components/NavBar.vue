<template>
  <header class="nav">
    <div class="container nav-inner">
      <a href="#/" class="brand" @click.prevent="$emit('navigate', 'home')">
        <span class="brand-mark">GST</span>
        <span class="brand-name">海湾安全技术</span>
      </a>
      <nav class="nav-links">
        <a
          v-for="item in items"
          :key="item.key"
          href="#"
          :class="{ active: current === item.key }"
          @click.prevent="$emit('navigate', item.key)"
        >{{ item.label }}</a>
      </nav>
    </div>
  </header>
</template>

<script setup>
defineProps({
  current: { type: String, default: 'home' },
})
defineEmits(['navigate'])

const items = [
  { key: 'home',     label: '首页' },
  { key: 'products', label: '产品介绍' },
  { key: 'contact',  label: '联系' },
]
</script>

<style scoped>
.nav {
  background: var(--ink);
  color: #fff;
  border-bottom: 1px solid var(--ink-3);
  position: sticky;
  top: 0;
  z-index: 100;
}
.nav-inner {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 76px;
}
.brand {
  display: flex;
  align-items: baseline;
  gap: 14px;
  color: #fff;
  border-bottom: 0;
}
.brand:hover { border-bottom: 0; }
.brand-mark {
  font-family: var(--serif);
  font-size: 24px;
  font-weight: 600;
  color: var(--gold);
  letter-spacing: 0.08em;
}
.brand-name {
  font-family: var(--serif);
  font-size: 14px;
  letter-spacing: 0.18em;
  color: rgba(255,255,255,0.72);
}
.nav-links { display: flex; gap: 8px; }
.nav-links a {
  display: inline-block;
  padding: 12px 22px;
  font-size: 14px;
  letter-spacing: 0.2em;
  color: rgba(255,255,255,0.82);
  border-bottom: 0;
  border-top: 2px solid transparent;
}
.nav-links a:hover {
  color: var(--gold);
  border-bottom: 0;
}
.nav-links a.active {
  color: var(--gold);
  border-top-color: var(--gold);
}
@media (max-width: 640px) {
  .nav-inner { height: 64px; }
  .brand-name { display: none; }
  .nav-links a { padding: 10px 14px; font-size: 13px; letter-spacing: 0.12em; }
}
</style>
