<template>
  <div ref="container" class="card-swap-container" :style="containerStyle">
    <div
      v-for="(card, i) in cards"
      :key="i"
      ref="cardRefs"
      class="card"
      @click="onCardClick(card, i)"
    >
      <slot :name="'card-' + i" :card="card" :index="i">
        <div class="card-default">
          <h3>{{ card.title }}</h3>
          <p>{{ card.desc }}</p>
        </div>
      </slot>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
import gsap from 'gsap'

const props = defineProps({
  width: { type: Number, default: 500 },
  height: { type: Number, default: 400 },
  cardDistance: { type: Number, default: 60 },
  verticalDistance: { type: Number, default: 70 },
  delay: { type: Number, default: 5000 },
  pauseOnHover: { type: Boolean, default: false },
  skewAmount: { type: Number, default: 6 },
  easing: { type: String, default: 'elastic' },
  cards: { type: Array, default: () => [] }
})

const emit = defineEmits(['cardClick'])

const container = ref(null)
const cardRefs = ref([])

const containerStyle = computed(() => ({
  width: props.width + 'px',
  height: props.height + 'px'
}))

const makeSlot = (i, distX, distY, total) => ({
  x: i * distX,
  y: -i * distY,
  z: -i * distX * 1.5,
  zIndex: total - i
})

const placeNow = (el, slot, skew) => {
  gsap.set(el, {
    x: slot.x,
    y: slot.y,
    z: slot.z,
    xPercent: -50,
    yPercent: -50,
    skewY: skew,
    transformOrigin: 'center center',
    zIndex: slot.zIndex,
    force3D: true
  })
}

const cfg = props.easing === 'elastic'
  ? { ease: 'elastic.out(0.6,0.9)', durDrop: 2, durMove: 2, durReturn: 2, promoteOverlap: 0.9, returnDelay: 0.05 }
  : { ease: 'power1.inOut', durDrop: 0.8, durMove: 0.8, durReturn: 0.8, promoteOverlap: 0.45, returnDelay: 0.2 }

let tl = null
let intervalId = null
let order = []

const init = async () => {
  await nextTick()
  const total = cardRefs.value.length
  if (total === 0) return
  order = Array.from({ length: total }, (_, i) => i)
  cardRefs.value.forEach((el, i) => {
    placeNow(el, makeSlot(i, props.cardDistance, props.verticalDistance, total), props.skewAmount)
  })
  swap()
  intervalId = window.setInterval(swap, props.delay)
  if (props.pauseOnHover && container.value) {
    const pause = () => {
      tl?.pause()
      clearInterval(intervalId)
    }
    const resume = () => {
      tl?.play()
      intervalId = window.setInterval(swap, props.delay)
    }
    container.value.addEventListener('mouseenter', pause)
    container.value.addEventListener('mouseleave', resume)
  }
}

const swap = () => {
  const total = cardRefs.value.length
  if (total < 2) return
  const [front, ...rest] = order
  const elFront = cardRefs.value[front]
  const tlLocal = gsap.timeline()
  tl = tlLocal

  tlLocal.to(elFront, { y: '+=500', duration: cfg.durDrop, ease: cfg.ease })
  tlLocal.addLabel('promote', '-=' + (cfg.durDrop * cfg.promoteOverlap))

  rest.forEach((idx, i) => {
    const el = cardRefs.value[idx]
    const slot = makeSlot(i, props.cardDistance, props.verticalDistance, total)
    tlLocal.set(el, { zIndex: slot.zIndex }, 'promote')
    tlLocal.to(el, { x: slot.x, y: slot.y, z: slot.z, duration: cfg.durMove, ease: cfg.ease }, 'promote+=' + (i * 0.15))
  })

  const backSlot = makeSlot(total - 1, props.cardDistance, props.verticalDistance, total)
  tlLocal.addLabel('return', 'promote+=' + (cfg.durMove * cfg.returnDelay))
  tlLocal.call(() => { gsap.set(elFront, { zIndex: backSlot.zIndex }) }, undefined, 'return')
  tlLocal.to(elFront, { x: backSlot.x, y: backSlot.y, z: backSlot.z, duration: cfg.durReturn, ease: cfg.ease }, 'return')
  tlLocal.call(() => { order = [...rest, front] })
}

const onCardClick = (card, i) => { emit('cardClick', card, i) }

onMounted(() => { init() })
onBeforeUnmount(() => { if (intervalId) clearInterval(intervalId) })
watch(() => props.cards.length, () => { if (intervalId) clearInterval(intervalId); init() })
</script>

<style scoped>
.card-swap-container {
  position: absolute;
  bottom: 0;
  right: 0;
  transform: translate(5%, 20%);
  transform-origin: bottom right;
  perspective: 900px;
  overflow: visible;
}
.card {
  position: absolute;
  top: 50%;
  left: 50%;
  border-radius: 12px;
  border: 1px solid rgba(255,255,255,0.18);
  background: linear-gradient(140deg, #1a1d24 0%, #0e1014 100%);
  color: #fff;
  transform-style: preserve-3d;
  will-change: transform;
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden;
  box-shadow: 0 24px 60px rgba(0,0,0,0.5);
  cursor: pointer;
  overflow: hidden;
}
.card-default {
  padding: 28px;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.card-default h3 { font-size: 22px; color: #c8a96a; margin: 0 0 12px; font-family: var(--serif, serif); }
.card-default p { font-size: 14px; line-height: 1.6; color: rgba(255,255,255,0.8); margin: 0; }
@media (max-width: 768px) { .card-swap-container { transform: scale(0.75) translate(25%, 25%); } }
@media (max-width: 480px) { .card-swap-container { transform: scale(0.55) translate(25%, 25%); } }
</style>
