// Renderiza as cenas GLB das peças impressas (Chrome headless + WebGL).
// Uso: node fotografar.mjs <cena.glb> <saida.png> <câmera px,py,pz,tx,ty,tz> [largura altura]
import { createRequire } from "node:module";
import path from "node:path";
const require = createRequire(path.resolve("../../../tools/render/viewer/package.json"));
const { chromium } = require("playwright");
const [glb, out, cam, w = "1600", h = "1100"] = process.argv.slice(2);
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined,
  args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--allow-file-access-from-files"] });
const page = await browser.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
page.on("pageerror", (e) => console.log("pageerror:", e.message));
page.on("console", (m) => { if (m.type() === "error") console.log("console:", m.text().slice(0, 200)); });
await page.goto(`file://${path.resolve("cena.html")}?glb=${encodeURIComponent(path.resolve(glb))}&cam=${cam}&w=${w}&h=${h}`);
await page.waitForFunction(() => window.__pronto === true, null, { timeout: 300000 });
await page.waitForTimeout(500);
await page.screenshot({ path: out, omitBackground: true });
await browser.close();
console.log("✓", out);
