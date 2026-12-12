---
name: threejs-3d-web
description: Build 3D graphics for the web with Three.js, covering the core setup (scene, camera, WebGLRenderer, animation loop with setAnimationLoop), geometries, materials (MeshStandardMaterial, PBR) and lighting, loading glTF/GLB models with GLTFLoader and Draco/KTX2 compression, OrbitControls and interaction with Raycaster, responsive canvas and device pixel ratio, shadows, textures and color management (sRGB), animation with AnimationMixer, React Three Fiber and drei, performance (draw calls, instancing, geometry/texture disposal, LOD), post-processing, WebGPU renderer notes, and common errors (black screen, import paths, CORS on assets). Use when someone is building a 3D scene, product viewer, landing page hero, game prototype or data visualization in the browser, or debugging a Three.js or React Three Fiber app.
---

# Three.js 3D for the Web

## 1. Context

Three.js version (`three` package, e.g. r18x; APIs change between releases), plain JS vs. React Three Fiber, bundler (Vite recommended), what they're building, target devices (mobile performance matters), asset formats, and the console error.

## 2. Minimal setup (ES modules, Vite)

```js
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, innerWidth / innerHeight, 0.1, 100);
camera.position.set(3, 2, 5);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);

scene.add(new THREE.HemisphereLight(0xffffff, 0x444444, 1.5));
const sun = new THREE.DirectionalLight(0xffffff, 2);
sun.position.set(5, 10, 5);
scene.add(sun);

const box = new THREE.Mesh(
  new THREE.BoxGeometry(1, 1, 1),
  new THREE.MeshStandardMaterial({ color: 0x4f8cff, roughness: 0.4, metalness: 0.1 })
);
scene.add(box);

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;

addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

const timer = new THREE.Timer();   // THREE.Clock is deprecated in recent releases
renderer.setAnimationLoop(() => {
  timer.update();
  const dt = timer.getDelta();
  box.rotation.y += dt;
  controls.update();
  renderer.render(scene, camera);
});
```
Addons import from `three/addons/...` (maps to `three/examples/jsm/...`).

## 3. Models (glTF/GLB)

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';

const draco = new DRACOLoader().setDecoderPath('/draco/');   // copy decoder files to public/
const loader = new GLTFLoader().setDRACOLoader(draco);
loader.load('/models/chair.glb', (gltf) => {
  scene.add(gltf.scene);
}, undefined, (err) => console.error(err));
```
Prefer glTF/GLB; compress with gltf-transform or gltfpack (Draco or Meshopt geometry, KTX2 textures via KTX2Loader); keep textures power-of-two-ish and sized for the screen (1–2K, not 8K). Environment lighting: `RoomEnvironment` with `PMREMGenerator`, or an HDR via `HDRLoader` (`three/addons/loaders/HDRLoader.js`; formerly RGBELoader) set as `scene.environment` for realistic PBR.

## 4. Color and textures

Color textures (albedo/baseColor) need `texture.colorSpace = THREE.SRGBColorSpace`; data textures (normal, roughness) stay linear. GLTFLoader handles this for glTF. Renderer output defaults to sRGB in modern versions. Tone mapping (`renderer.toneMapping = THREE.ACESFilmicToneMapping` or `AgXToneMapping`) for HDR scenes.

## 5. Interaction

```js
const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();
renderer.domElement.addEventListener('pointerdown', (e) => {
  const rect = renderer.domElement.getBoundingClientRect();
  pointer.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
  pointer.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
  raycaster.setFromCamera(pointer, camera);
  const hit = raycaster.intersectObjects(scene.children, true)[0];
  if (hit) console.log(hit.object.name);
});
```

## 6. Shadows and animation

Shadows: `renderer.shadowMap.enabled = true`, `light.castShadow = true`, `mesh.castShadow/receiveShadow = true`, tune `light.shadow.camera` bounds and `mapSize`; shadows are expensive: bake them for static scenes. Animations in glTF: `const mixer = new THREE.AnimationMixer(gltf.scene); mixer.clipAction(gltf.animations[0]).play();` and `mixer.update(dt)` each frame.

## 7. React Three Fiber

```jsx
import { Canvas } from '@react-three/fiber';
import { OrbitControls, useGLTF, Environment } from '@react-three/drei';

function Model() {
  const { scene } = useGLTF('/models/chair.glb');
  return <primitive object={scene} />;
}

export default function App() {
  return (
    <Canvas camera={{ position: [3, 2, 5], fov: 50 }} dpr={[1, 2]}>
      <Environment preset="city" />
      <Model />
      <OrbitControls enableDamping />
    </Canvas>
  );
}
```
Use `useFrame` for per-frame updates (mutate refs, don't set React state every frame); wrap loaders in `<Suspense>`; drei provides many helpers (Html, Text, Bounds, ContactShadows).

## 8. Performance

Measure with stats.js or r3f-perf and `renderer.info` (draw calls, triangles). Reduce draw calls (merge static geometry, `InstancedMesh` for many copies), reuse materials/geometries, limit lights and shadow-casting objects, cap pixel ratio at 2, use LOD for distant objects, render on demand for static viewers (only render when controls change), and **dispose** geometries, materials and textures when removing objects (`geometry.dispose()`, `material.dispose()`, `texture.dispose()`). Test on a mid-range phone.

## 9. Post-processing and WebGPU

EffectComposer with RenderPass and passes (bloom via UnrealBloomPass, SMAA/FXAA, OutputPass last), or the `postprocessing` library / `@react-three/postprocessing`. Three.js also ships a `WebGPURenderer` (import from `three/webgpu`; call `await renderer.init()` before rendering, or use `setAnimationLoop`; WebGL 2 fallback) and the TSL node material system; check current docs before mixing WebGPU with classic `ShaderMaterial` code.

## 10. Common problems

- Black screen: no lights with lit materials, camera inside an object or looking away, object too large/small for near/far planes, missing `render` call.
- Model is black: missing environment/lights, or metallic materials without an environment map.
- Washed-out or too-dark colors: color space mistakes (see section 4).
- `Failed to resolve module specifier "three"`: use a bundler or an import map.
- Assets 404/CORS: serve from `public/` with a dev server; don't open `index.html` via `file://`.
- Z-fighting flicker: overlapping faces or tiny near plane: increase `near`, offset geometry.

## Output

Working scene code (vanilla or R3F), model loading and compression steps, lighting and color setup, interaction code, animation handling, performance checklist with measurements, and fixes for rendering problems.
