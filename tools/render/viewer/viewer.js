// Visualizador 3D do COMEL (three.js)
//
// Placa COMEL (placa única): STEP exportado pelo KiCad com os modelos
// 3D dos componentes, tesselado em GLB pelo OpenCascade; as faces recebem texturas
// geradas dos Gerbers (cobre, máscara, serigrafia, furos).
// Caixa e joystick impressos em 3D: docs/3d/impressao-3d.glb, gerado dos mesmos STLs que vão para a impressora.
// Mesa: a caixa da COMEL PTH ao lado de um monitor VGA de 11,6", com o cabo VGA e a fonte de 12 V.
//
// Coordenadas glTF das placas: x = x_KiCad, z = y_KiCad, y = altura (topo em 1,6 mm).
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";

const T = 1.6;

function b64buf(s) {
  const bin = atob(s.slice(s.indexOf(",") + 1));
  const buf = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
  return buf.buffer;
}

async function loadGLB(loader, src) {
  const gltf = src.startsWith("data:") ? await loader.parseAsync(b64buf(src), "") : await loader.loadAsync(src);
  gltf.scene.traverse((o) => {
    if (o.isMesh) {
      o.castShadow = true; o.receiveShadow = true;
      const m = o.material;
      if (m && m.isMeshStandardMaterial) { m.roughness = Math.min(0.75, Math.max(0.35, m.roughness)); m.envMapIntensity = 0.55; }
    }
  });
  return gltf.scene;
}

async function loadBoard(b, loader, texLoader) {
  const g = new THREE.Group();
  g.add(await loadGLB(loader, b.glb));
  const face = (url, top) => {
    const tex = texLoader.load(url);
    tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    if (!top) { tex.center.set(0.5, 0.5); tex.rotation = Math.PI; }
    const mat = new THREE.MeshStandardMaterial({
      map: tex, transparent: true, alphaTest: 0.5, roughness: 0.5, metalness: 0.0, envMapIntensity: 0.5,
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(b.w, b.h), mat);
    mesh.rotation.x = top ? -Math.PI / 2 : Math.PI / 2;
    mesh.position.set(b.w / 2, top ? T + 0.015 : -0.015, b.h / 2);
    mesh.receiveShadow = true;
    return mesh;
  };
  g.add(face(b.top, true));
  g.add(face(b.bottom, false));
  return g;
}

// ---------------------------------------------------------------- mesa: monitor de 11,6" + caixa da COMEL PTH
// Tela do C64 em 16:9: a imagem 4:3 (640 × 480 do VGA) fica no meio, com faixas pretas dos lados.
function c64Canvas() {
  const c = document.createElement("canvas"); c.width = 1280; c.height = 720;
  const g = c.getContext("2d");
  const draw = (cursor) => {
    g.fillStyle = "#000"; g.fillRect(0, 0, 1280, 720);
    g.fillStyle = "#6c5eb5"; g.fillRect(160, 0, 960, 720);                    // borda
    const cw = 20, ch = 21, x0 = 240, y0 = 96;                              // 40 × 25 caracteres
    g.fillStyle = "#352879"; g.fillRect(x0, y0, 40 * cw, 25 * ch);
    g.fillStyle = "#8b7fd6"; g.font = "bold 22px 'DejaVu Sans Mono', 'Courier New', monospace"; g.textBaseline = "top";
    const linhas = ["", "    **** COMEL 64  BASIC V2 ****", "", " 64K RAM SYSTEM  38911 BASIC BYTES FREE", "",
      "READY.", '10 PRINT "COMEL ";', "20 GOTO 10", "RUN"];
    const fluxo = "COMEL ".repeat(100);                                    // a saída do RUN, quebrando em 40 colunas
    for (let i = 0; i < 14; i++) linhas.push(fluxo.slice(i * 40, i * 40 + 40));
    linhas.forEach((l, r) => { for (let k = 0; k < l.length; k++) g.fillText(l[k], x0 + k * cw + 3, y0 + r * ch); });
    if (cursor) g.fillRect(x0, y0 + linhas.length * ch, cw, ch);
  };
  draw(true);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  t.cursor = (on) => { draw(on); t.needsUpdate = true; };
  return t;
}

function retArred(w, h, r) {
  const s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  return s;
}

function caixaArred(w, h, d, r, mat) {
  const geo = new THREE.ExtrudeGeometry(retArred(w - 2, h - 2, r), { depth: d - 2, bevelEnabled: true, bevelThickness: 1,
    bevelSize: 1, bevelSegments: 3, curveSegments: 8 });
  geo.translate(0, 0, -(d - 2) / 2);
  const m = new THREE.Mesh(geo, mat); m.castShadow = true; m.receiveShadow = true;
  return m;
}

function rotulo(txt, w, h, cor, px) {
  const c = document.createElement("canvas"); c.width = 512; c.height = Math.round(512 * h / w);
  const g = c.getContext("2d"); g.fillStyle = cor; g.textAlign = "center"; g.textBaseline = "middle";
  g.font = `600 ${px}px 'DejaVu Sans', sans-serif`; g.fillText(txt, 256, c.height / 2 + 2);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true }));
}

// Monitor portátil de 11,6" (área ativa 256 × 144 mm) com entrada VGA, de frente para −z.
// Devolve o grupo, o material da tela e onde fica a entrada VGA (no sistema do grupo).
function buildMonitor() {
  const g = new THREE.Group();
  const plast = new THREE.MeshStandardMaterial({ color: 0x1c1d21, roughness: 0.55, metalness: 0.1 });
  const plastEsc = new THREE.MeshStandardMaterial({ color: 0x141518, roughness: 0.7 });
  const PW = 274, PH = 174, PD = 11, A = 0.13;                // painel e inclinação (≈ 7,5° para trás)
  const painel = new THREE.Group(); painel.position.set(0, 52 + PH / 2, 0); painel.rotation.x = A; g.add(painel);
  painel.add(caixaArred(PW, PH, PD, 7, plast));
  const corcova = caixaArred(190, 112, 12, 10, plastEsc); corcova.position.set(0, -6, PD / 2 + 5); painel.add(corcova);
  const tex = c64Canvas();
  const telaMat = new THREE.MeshBasicMaterial({ map: tex, color: 0xffffff });
  const tela = new THREE.Mesh(new THREE.PlaneGeometry(256, 144), telaMat);
  tela.rotation.y = Math.PI; tela.position.set(0, 6, -PD / 2 - 0.15); painel.add(tela);
  const vidro = new THREE.Mesh(new THREE.PlaneGeometry(258, 146), new THREE.MeshStandardMaterial({ color: 0x000000,
    roughness: 0.05, metalness: 0.0, transparent: true, opacity: 0.12, envMapIntensity: 1.2 }));
  vidro.rotation.y = Math.PI; vidro.position.set(0, 6, -PD / 2 - 0.3); painel.add(vidro);
  const logo = rotulo("COMEL", 40, 8, "#9aa0a6", 92); logo.rotation.y = Math.PI; logo.position.set(0, -PH / 2 + 8.5, -PD / 2 - 0.2); painel.add(logo);
  const led = new THREE.Mesh(new THREE.CircleGeometry(1.4, 20), new THREE.MeshBasicMaterial({ color: 0x35d07f }));
  led.rotation.y = Math.PI; led.position.set(-PW / 2 + 16, -PH / 2 + 8.5, -PD / 2 - 0.2); painel.add(led);
  // pé: haste atrás do painel e base oval
  const haste = new THREE.Mesh(new THREE.BoxGeometry(46, 104, 9), plast);
  haste.position.set(0, 50, 30); haste.rotation.x = -0.22; haste.castShadow = true; g.add(haste);
  const base = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 7, 64), plast);
  base.scale.set(88, 1, 62); base.position.set(0, 3.5, 22); base.castShadow = true; base.receiveShadow = true; g.add(base);
  // entrada VGA atrás, na corcova (a normal sai para +z do painel)
  const vga = new THREE.Vector3(-55, -36, PD / 2 + 11);
  const normal = new THREE.Vector3(0, 0, 1);
  painel.updateMatrix();
  return { group: g, telaMat, tex, vga: vga.applyMatrix4(painel.matrix), normal: normal.applyQuaternion(painel.quaternion), led };
}

// Plug VGA (DB15) azul com os 2 parafusos; o cabo sai pela traseira (+z do plug)
function plugVGA() {
  const g = new THREE.Group();
  const azul = new THREE.MeshStandardMaterial({ color: 0x2f56b0, roughness: 0.5 });
  const corpo = new THREE.Mesh(new THREE.BoxGeometry(31, 15, 15), azul); corpo.position.z = 9; g.add(corpo);
  const capa = new THREE.Mesh(new THREE.CylinderGeometry(4.5, 6.5, 12, 24), azul); capa.rotation.x = Math.PI / 2; capa.position.z = 22; g.add(capa);
  const met = new THREE.MeshStandardMaterial({ color: 0xc8ccd0, metalness: 0.85, roughness: 0.3 });
  for (const x of [-12.5, 12.5]) {
    const p = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.4, 8, 16), met); p.rotation.x = Math.PI / 2; p.position.set(x, 0, 3); g.add(p);
  }
  g.traverse((o) => { if (o.isMesh) o.castShadow = true; });
  return g;
}

function plugP4() {
  const g = new THREE.Group();
  const preto = new THREE.MeshStandardMaterial({ color: 0x18181a, roughness: 0.6 });
  const corpo = new THREE.Mesh(new THREE.CylinderGeometry(5, 4, 20, 24), preto); corpo.rotation.x = Math.PI / 2; corpo.position.z = 12; g.add(corpo);
  g.traverse((o) => { if (o.isMesh) o.castShadow = true; });
  return g;
}

function cabo(pontos, r) {
  const curva = new THREE.CatmullRomCurve3(pontos.map((p) => new THREE.Vector3(...p)), false, "centripetal");
  const m = new THREE.Mesh(new THREE.TubeGeometry(curva, 160, r, 12, false),
    new THREE.MeshStandardMaterial({ color: 0x17171a, roughness: 0.55 }));
  m.castShadow = true; m.receiveShadow = true;
  return m;
}

// Caixa (base, tampa, pino) + placa + monitor + cabos. Peças separadas para a animação da montagem.
function buildMesa(scene3d, meta, placa) {
  const g = new THREE.Group();
  const pega = (n) => { const o = scene3d.getObjectByName(n); return o ? o.clone() : new THREE.Group(); };
  const partes = { base: pega("caixa-base"), tampa: pega("caixa-tampa"), pino: pega("pino-reset") };
  const p = placa.clone(); p.rotation.y = Math.PI * meta.placa.girar / 180;
  p.position.set(meta.placa.x, meta.placa.y, meta.placa.z); partes.placa = p;
  for (const k of ["base", "placa", "tampa", "pino"]) g.add(partes[k]);
  // monitor ao lado da caixa (de frente, à esquerda dela), um pouco recuado
  const mon = buildMonitor();
  mon.group.position.set(meta.caixa.W + 175, 0, -40); g.add(mon.group);
  partes.monitor = mon.group;
  // conectores na parede de trás da caixa (z = 0): VGA em X = 55,4 e 12 V em X = 23,4, 16 mm acima do piso
  const vgaC = new THREE.Vector3(meta.vga ? meta.vga.x : 55.4, meta.vga ? meta.vga.y : 16.2, 0);
  const p4C = new THREE.Vector3(meta.p4 ? meta.p4.x : 23.4, meta.p4 ? meta.p4.y : 16.1, 0);
  const vgaM = mon.vga.clone().add(mon.group.position);
  const plugC = plugVGA(); plugC.position.copy(vgaC); g.add(plugC);
  const plugM = plugVGA(); plugM.position.copy(vgaM); plugM.lookAt(vgaM.clone().add(mon.normal)); plugM.rotateY(0); g.add(plugM);
  const fimM = vgaM.clone().addScaledVector(mon.normal, 28);
  const caboVGA = cabo([[vgaC.x, vgaC.y, 28], [vgaC.x + 5, 6, 70], [vgaC.x + 80, 4.5, 105], [fimM.x - 70, 4.5, fimM.z + 70],
    [fimM.x - 10, fimM.y * 0.45, fimM.z + 25], [fimM.x, fimM.y, fimM.z]], 2.8);
  g.add(caboVGA);
  const plugF = plugP4(); plugF.position.copy(p4C); g.add(plugF);
  const caboF = cabo([[p4C.x, p4C.y, 30], [p4C.x - 2, 5, 62], [p4C.x - 18, 2.2, 110], [p4C.x - 40, 2.2, 150]], 1.8);
  g.add(caboF);
  const fonte = caixaArred(52, 30, 80, 6, new THREE.MeshStandardMaterial({ color: 0x1a1a1c, roughness: 0.5 }));
  fonte.position.set(p4C.x - 52, 15, 185); g.add(fonte);
  partes.cabos = [plugC, plugM, caboVGA, plugF, caboF, fonte];
  partes.telaMat = mon.telaMat; partes.tex = mon.tex; partes.led = mon.led;
  partes.home = {};
  for (const k of ["base", "placa", "tampa", "pino"]) partes.home[k] = partes[k].position.clone();
  g.userData.partes = partes;
  return g;
}

// Linha do tempo da montagem (t de 0 a 1): placa desce na base, tampa fecha, pino do reset, cabos, monitor liga.
function montagem(partes, t) {
  const ease = (a, b) => { const u = Math.min(1, Math.max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u); };
  const H = partes.home;
  partes.placa.position.y = H.placa.y + 95 * (1 - ease(0.06, 0.30));
  partes.tampa.position.y = H.tampa.y + 150 * (1 - ease(0.34, 0.56));
  partes.pino.position.y = H.pino.y + 210 * (1 - ease(0.40, 0.62));
  const c = ease(0.64, 0.74);
  partes.cabos.forEach((o) => { o.visible = c > 0; });
  partes.cabos[0].position.z = 30 * (1 - c); partes.cabos[3].position.z = 30 * (1 - c);
  const tela = ease(0.78, 0.86);
  partes.telaMat.color.setScalar(tela);
  partes.led.material.color.set(tela > 0 ? 0x35d07f : 0x202020);
}

// Peças para impressora 3D (case/impressao-3d): caixa compacta da COMEL PTH e joystick arcade.
// O GLB já vem no sistema do visualizador (y para cima); a placa entra girada 180° no lugar dela.
function buildPrint(scene3d, meta, placa, aberta) {
  const g = new THREE.Group();
  const pega = (n) => { const o = scene3d.getObjectByName(n); return o ? o.clone() : null; };
  const base = pega("caixa-base"); if (base) g.add(base);
  const lift = aberta ? 48 : 0;
  for (const n of ["caixa-tampa", "pino-reset"]) { const o = pega(n); if (o) { o.position.y += lift; g.add(o); } }
  if (placa) {
    const p = placa.clone(); p.rotation.y = Math.PI * meta.placa.girar / 180;
    p.position.set(meta.placa.x, meta.placa.y, meta.placa.z); g.add(p);
  }
  return g;
}

// aberto: tampo, alavanca e botões levantados para mostrar a placa COMEL JOY presa na base
function buildJoystick(scene3d, meta, placa, aberta) {
  const g = new THREE.Group();
  const nomes = [];
  scene3d.traverse((o) => { if (o.name && o.name.startsWith("joystick") && !nomes.includes(o.name)) nomes.push(o.name); });
  for (const n of nomes) {
    const o = scene3d.getObjectByName(n); if (!o || (!o.isMesh && !o.children.length)) continue;
    const c = o.clone(); if (aberta && n !== "joystick-base") c.position.y += 70; g.add(c);
  }
  if (placa && meta && meta.placaJoy) {
    const p = placa.clone(); p.position.set(meta.placaJoy.x, meta.placaJoy.y, meta.placaJoy.z); g.add(p);
  }
  return g;
}

export async function createViewer(container, boards, opts = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(opts.pixelRatio || Math.min(2, window.devicePixelRatio || 1));
  renderer.setSize(container.clientWidth, container.clientHeight);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NoToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(renderer), 0.04).texture;

  const camera = new THREE.PerspectiveCamera(30, container.clientWidth / container.clientHeight, 1, 4000);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.dampingFactor = 0.08;

  const sun = new THREE.DirectionalLight(0xffffff, 1.25);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 6; sun.shadow.bias = -0.0004;
  scene.add(sun);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x445566, 0.25));
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(1200, 1200), new THREE.ShadowMaterial({ opacity: 0.22 }));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

  const loader = new GLTFLoader();
  const texLoader = new THREE.TextureLoader();
  const groups = {};
  for (const b of boards.pcbs) groups[b.id] = await loadBoard(b, loader, texLoader);
  if (boards.print) {
    const ps = await loadGLB(loader, boards.print.glb);
    groups["print-open"] = buildPrint(ps, boards.print.meta, groups["comel-pth"], true);
    groups["print-closed"] = buildPrint(ps, boards.print.meta, groups["comel-pth"], false);
    groups.joystick = buildJoystick(ps, boards.print.meta, groups["comel-joy"], false);
    groups["joystick-open"] = buildJoystick(ps, boards.print.meta, groups["comel-joy"], true);
    groups.mesa = buildMesa(ps, boards.print.meta, groups["comel-pth"]);
  }

  const VIEWS = {
    comel: { group: "comel", target: [66, 1, 32], pos: [-10, 105, 175], ground: -9, s: 150 },
    "comel-top": { group: "comel", target: [66, 0, 32], pos: [66, 205, 32.01], ground: -9, up: [0, 0, -1], s: 150 },
    "comel-bottom": { group: "comel", target: [66, 0, 32], pos: [66, -205, 32.01], ground: -300, up: [0, 0, -1], s: 150 },
    pth: { group: "comel-pth", target: [80, 1, 50], pos: [-15, 140, 245], ground: -9, s: 190 },
    "pth-top": { group: "comel-pth", target: [80, 0, 50], pos: [80, 255, 50.01], ground: -9, up: [0, 0, -1], s: 190 },
    mesa: { group: "mesa", target: [205, 88, -40], pos: [75, 285, -690], ground: 0, s: 330 },
    "mesa-back": { group: "mesa", target: [170, 55, 40], pos: [560, 380, 780], ground: 0, s: 330 },
    "print-open": { group: "print-open", target: [83, 30, -66], pos: [-150, 270, -430], ground: 0, s: 170 },
    "print-back": { group: "print-closed", target: [83, 16, -66], pos: [300, 170, 260], ground: 0, s: 170 },
    joystick: { group: "joystick", target: [100, 40, -62], pos: [175, 290, 330], ground: 0, s: 190 },
    "joystick-open": { group: "joystick-open", target: [120, 45, -80], pos: [-60, 300, 260], ground: 0, s: 210 },
    "joy-board": { group: "comel-joy", target: [36, 0, 16], pos: [70, 95, 110], ground: -1.6, s: 80 },
  };

  let current = null;
  function show(name) {
    const v = VIEWS[name];
    if (current) { scene.remove(current); current.rotation.y = 0; current.position.set(0, 0, 0); }
    current = groups[v.group];
    scene.add(current);
    controls.target.set(...v.target);
    camera.position.set(...v.pos);
    camera.up.set(...(v.up || [0, 1, 0]));
    ground.position.y = v.ground;
    sun.position.set(v.target[0] - v.s * 0.6, v.s * 1.4, v.target[2] + v.s * 0.8);
    sun.target.position.set(...v.target); scene.add(sun.target);
    const sc = sun.shadow.camera;
    sc.left = -v.s; sc.right = v.s; sc.top = v.s; sc.bottom = -v.s; sc.near = 1; sc.far = v.s * 5;
    sc.updateProjectionMatrix();
    controls.update();
  }

  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    renderer.setSize(w, h); camera.aspect = w / h; camera.updateProjectionMatrix();
  }
  window.addEventListener("resize", resize);
  renderer.setAnimationLoop(() => { controls.update(); renderer.render(scene, camera); });

  // usado pelos GIFs (tools/render/viewer/gifs.mjs): gira o grupo em volta do alvo da vista, anima a montagem
  function giro(a) {
    const g = current, t = controls.target, c = Math.cos(a), s = Math.sin(a);
    g.rotation.y = a; g.position.set(t.x - (c * t.x + s * t.z), 0, t.z - (-s * t.x + c * t.z));
  }
  function orbita(az, el, dist) {
    const t = controls.target;
    camera.position.set(t.x + dist * Math.cos(el) * Math.sin(az), t.y + dist * Math.sin(el), t.z - dist * Math.cos(el) * Math.cos(az));
    camera.lookAt(t);
  }
  const anim = {
    giro, orbita,
    montagem: (t) => montagem(groups.mesa.userData.partes, t),
    cursor: (on) => groups.mesa.userData.partes.tex.cursor(on),
    // fundo de estúdio claro (degradê radial), para os GIFs não dependerem da cor do tema do GitHub
    fundo: () => {
      const c = document.createElement("canvas"); c.width = 1024; c.height = 640;
      const g = c.getContext("2d"), gr = g.createRadialGradient(512, 240, 40, 512, 260, 760);
      gr.addColorStop(0, "#fbfcfd"); gr.addColorStop(0.55, "#e6ebef"); gr.addColorStop(1, "#c3ccd3");
      g.fillStyle = gr; g.fillRect(0, 0, 1024, 640);
      const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; scene.background = t;
    },
    sombra: (op) => { ground.material.opacity = op; },
    camera, controls,
  };

  return {
    show, resize, renderer, anim,
    stop: () => renderer.setAnimationLoop(null),
    renderOnce: () => { controls.update(); renderer.render(scene, camera); },
  };
}

window.COMEL3D = { createViewer };
