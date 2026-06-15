<template>
  <div ref="container" class="liquidchrome-container"></div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from 'vue'
import { Renderer, Program, Mesh, Triangle } from 'ogl'

const props = defineProps({
  baseColor: { type: Array, default: () => [0.05, 0.05, 0.08] },
  speed: { type: Number, default: 0.2 },
  amplitude: { type: Number, default: 0.3 },
  frequencyX: { type: Number, default: 3 },
  frequencyY: { type: Number, default: 3 },
  interactive: { type: Boolean, default: true }
})

const container = ref(null)
let renderer, gl, program, mesh, animationId, cleanup

const vertexShader = `
  attribute vec2 position;
  attribute vec2 uv;
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = vec4(position, 0.0, 1.0);
  }
`

const fragmentShader = `
  precision highp float;
  uniform float uTime;
  uniform vec3 uResolution;
  uniform vec3 uBaseColor;
  uniform float uAmplitude;
  uniform float uFrequencyX;
  uniform float uFrequencyY;
  uniform vec2 uMouse;
  varying vec2 vUv;
  vec4 renderImage(vec2 uvCoord) {
    vec2 fragCoord = uvCoord * uResolution.xy;
    vec2 uv = (2.0 * fragCoord - uResolution.xy) / min(uResolution.x, uResolution.y);
    for (float i = 1.0; i < 10.0; i++){
      uv.x += uAmplitude / i * cos(i * uFrequencyX * uv.y + uTime + uMouse.x * 3.14159);
      uv.y += uAmplitude / i * cos(i * uFrequencyY * uv.x + uTime + uMouse.y * 3.14159);
    }
    vec2 diff = (uvCoord - uMouse);
    float dist = length(diff);
    float falloff = exp(-dist * 20.0);
    float ripple = sin(10.0 * dist - uTime * 2.0) * 0.03;
    uv += (diff / (dist + 0.0001)) * ripple * falloff;
    vec3 color = uBaseColor / abs(sin(uTime - uv.y - uv.x));
    return vec4(color, 1.0);
  }
  void main() {
    vec4 col = vec4(0.0);
    int samples = 0;
    for (int i = -1; i <= 1; i++){
      for (int j = -1; j <= 1; j++){
        vec2 offset = vec2(float(i), float(j)) * (1.0 / min(uResolution.x, uResolution.y));
        col += renderImage(vUv + offset);
        samples++;
      }
    }
    gl_FragColor = col / float(samples);
  }
`

function init() {
  if (!container.value) return
  const el = container.value
  renderer = new Renderer({ antialias: true })
  gl = renderer.gl
  gl.clearColor(1, 1, 1, 1)
  const geometry = new Triangle(gl)
  program = new Program(gl, {
    vertex: vertexShader,
    fragment: fragmentShader,
    uniforms: {
      uTime: { value: 0 },
      uResolution: { value: new Float32Array([gl.canvas.width, gl.canvas.height, gl.canvas.width / gl.canvas.height]) },
      uBaseColor: { value: new Float32Array(props.baseColor) },
      uAmplitude: { value: props.amplitude },
      uFrequencyX: { value: props.frequencyX },
      uFrequencyY: { value: props.frequencyY },
      uMouse: { value: new Float32Array([0, 0]) }
    }
  })
  mesh = new Mesh(gl, { geometry, program })

  function resize() {
    const w = el.clientWidth || window.innerWidth
    const h = el.clientHeight || window.innerHeight
    renderer.setSize(w, h)
    const res = program.uniforms.uResolution.value
    res[0] = gl.canvas.width
    res[1] = gl.canvas.height
    res[2] = gl.canvas.width / gl.canvas.height
  }
  window.addEventListener('resize', resize)
  resize()

  function onMouseMove(e) {
    const rect = el.getBoundingClientRect()
    const x = (e.clientX - rect.left) / rect.width
    const y = 1 - (e.clientY - rect.top) / rect.height
    const m = program.uniforms.uMouse.value
    m[0] = x; m[1] = y
  }
  function onTouchMove(e) {
    if (e.touches.length > 0) {
      const t = e.touches[0]
      const rect = el.getBoundingClientRect()
      const x = (t.clientX - rect.left) / rect.width
      const y = 1 - (t.clientY - rect.top) / rect.height
      const m = program.uniforms.uMouse.value
      m[0] = x; m[1] = y
    }
  }
  if (props.interactive) {
    el.addEventListener('mousemove', onMouseMove)
    el.addEventListener('touchmove', onTouchMove)
  }

  function update(t) {
    animationId = requestAnimationFrame(update)
    program.uniforms.uTime.value = t * 0.001 * props.speed
    renderer.render({ scene: mesh })
  }
  animationId = requestAnimationFrame(update)
  el.appendChild(gl.canvas)

  cleanup = () => {
    cancelAnimationFrame(animationId)
    window.removeEventListener('resize', resize)
    if (props.interactive) {
      el.removeEventListener('mousemove', onMouseMove)
      el.removeEventListener('touchmove', onTouchMove)
    }
    if (gl.canvas.parentElement) gl.canvas.parentElement.removeChild(gl.canvas)
    gl.getExtension('WEBGL_lose_context')?.loseContext()
  }
}

onMounted(() => { init() })
onBeforeUnmount(() => { if (cleanup) cleanup() })
</script>

<style scoped>
.liquidchrome-container {
  width: 100%;
  height: 100%;
  position: relative;
  overflow: hidden;
  pointer-events: auto;
}
.liquidchrome-container :deep(canvas) { display: block; width: 100%; height: 100%; }
</style>
