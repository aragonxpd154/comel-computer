// GIFs animados para o README (Chrome headless + WebGL): mesa com o monitor, placa girando, caixa girando,
// montagem e joystick. Cada quadro sai do canvas em PNG e o ffmpeg + gifsicle fazem o GIF.
// Uso: node gifs.mjs <raiz_do_repo> [nome]
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const root = path.resolve(process.argv[2]);
const only = process.argv[3];

// nome, vista, tamanho do render, quadros, quadros por segundo, largura do GIF, tipo de animação
const GIFS = [
  { nome: "comel-mesa", vista: "mesa", w: 1200, h: 680, n: 72, fps: 15, largura: 840, tipo: "balanco" },
  { nome: "comel-pth-placa-giro", vista: "pth", w: 1200, h: 720, n: 72, fps: 15, largura: 760, tipo: "giro" },
  { nome: "comel-pth-caixa-giro", vista: "print-back", w: 1200, h: 760, n: 72, fps: 15, largura: 760, tipo: "giro" },
  { nome: "comel-pth-montagem", vista: "mesa", w: 1200, h: 680, n: 132, fps: 15, largura: 840, tipo: "montagem" },
  { nome: "joystick-giro", vista: "joystick", w: 1200, h: 760, n: 60, fps: 15, largura: 640, tipo: "giro" },
];

const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined,
  args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
const destino = path.join(root, "docs/images/gif");
fs.mkdirSync(destino, { recursive: true });

for (const G of GIFS) {
  if (only && only !== G.nome) continue;
  const tmp = path.join(root, "build/gif", G.nome);
  fs.rmSync(tmp, { recursive: true, force: true }); fs.mkdirSync(tmp, { recursive: true });
  const page = await browser.newPage({ viewport: { width: G.w, height: G.h }, deviceScaleFactor: 1 });
  page.on("pageerror", (e) => console.log("pageerror:", e.message));
  await page.goto(`file://${root}/docs/3d/viewer.html?view=${G.vista}`);
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 400000 });
  await page.evaluate(() => {
    for (const s of ["header", "footer"]) document.querySelector(s).style.display = "none";
    document.getElementById("stage").style.inset = "0";
    const v = window.__viewer; v.stop(); v.resize(); v.anim.fundo(); v.anim.sombra(0.3);
  });
  const teste = process.env.TESTE ? [0, 0.25, 0.5, 0.75, 0.95].map((f) => Math.floor(f * G.n)) : null;  // só alguns quadros
  for (let i = 0; i < G.n; i++) {
    if (teste && !teste.includes(i)) continue;
    await page.evaluate(({ i, G }) => {
      const v = window.__viewer, a = v.anim, u = i / G.n;
      if (G.vista === "mesa") a.montagem(G.tipo === "montagem" ? Math.min(1, i / (G.n - 18)) : 1);
      if (G.vista === "mesa") a.cursor(Math.floor(i / 6) % 2 === 0);
      if (G.tipo === "giro") a.giro(2 * Math.PI * u);
      if (G.tipo === "balanco" || G.tipo === "montagem") {
        if (!window.__cam0) {                                  // posição inicial da câmera em ângulos
          const t = a.controls.target, p = a.camera.position.clone().sub(t), d = p.length();
          window.__cam0 = { az: Math.atan2(p.x, -p.z), el: Math.asin(p.y / d), d };
        }
        const c = window.__cam0;
        const az = G.tipo === "balanco" ? c.az + 0.42 * Math.sin(2 * Math.PI * u) : c.az - 0.45 + 0.5 * Math.min(1, u * 1.15);
        a.orbita(az, c.el, c.d);
      }
    }, { i, G });
    // renderOnce chama controls.update(); a câmera já foi posta pela órbita
    const data = await page.evaluate(() => { window.__viewer.renderOnce(); return window.__viewer.renderer.domElement.toDataURL("image/png"); });
    fs.writeFileSync(path.join(tmp, String(i).padStart(3, "0") + ".png"), Buffer.from(data.split(",")[1], "base64"));
  }
  await page.close();
  if (teste) { console.log("teste:", tmp); continue; }
  const gif = path.join(destino, G.nome + ".gif");
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(G.fps), "-i", path.join(tmp, "%03d.png"),
    "-vf", `scale=${G.largura}:-1:flags=lanczos,split[a][b];[a]palettegen=stats_mode=full:max_colors=192[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle`,
    "-loop", "0", gif]);
  try { execFileSync("gifsicle", ["-O3", "--lossy=35", "-b", gif]); } catch (e) { /* sem gifsicle: fica o do ffmpeg */ }
  console.log(`✓ docs/images/gif/${G.nome}.gif (${(fs.statSync(gif).size / 1e6).toFixed(1)} MB)`);
}
await browser.close();
