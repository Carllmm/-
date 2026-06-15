<template>
  <NavBar :current="route" @navigate="go" />
  <component :is="currentPage" :highlight-model="routeTarget" @navigate="go" @clear-target="routeTarget = ''" />

</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import NavBar from './components/NavBar.vue'
import HomePage from './components/HomePage.vue'
import ProductsPage from './components/ProductsPage.vue'
import ContactPage from './components/ContactPage.vue'
import LiquidChrome from './components/LiquidChrome.vue'

const pages = { home: HomePage, products: ProductsPage, contact: ContactPage }
const route = ref('home')
const routeTarget = ref('')




function readHash() {
  const h = (typeof window !== 'undefined' ? window.location.hash : ' ') || '#/'
  const parts = h.replace(/^#\/?/, '').split('/')
  const key = parts[0] || 'home'
  route.value = pages[key] ? key : 'home'
  routeTarget.value = (key === 'products' && parts[1]) ? decodeURIComponent(parts[1]) : ''
  if (typeof window !== 'undefined') window.scrollTo(0, 0)
}

function go(key, target) {
  route.value = key
  routeTarget.value = (key === 'products' && target) ? target : ''
  if (typeof window !== 'undefined') {
    let hash = '#/' + (key === 'home' ? '' : key)
    if (key === 'products' && target) hash += '/' + encodeURIComponent(target)
    window.location.hash = hash
    window.scrollTo(0, 0)
  }
}

const currentPage = computed(() => pages[route.value] || HomePage)

onMounted(() => {
  readHash()
  window.addEventListener('hashchange', readHash)
})
</script>

<style>
@media (max-width: 1100px) {
  }
</style>
