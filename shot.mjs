// Pictures of the boards at their own width.   node shot.mjs <out dir> [Board ...]
import { createServer } from "node:http"; import { readFileSync } from "node:fs"; import { homedir } from "node:os";
import { createRequire } from "node:module"; const pp = createRequire(homedir() + "/.local/lib/node_modules/lighthouse/package.json")("puppeteer-core");
const [out, ...names] = process.argv.slice(2), T = { html: "text/html", css: "text/css", svg: "image/svg+xml", js: "text/javascript", png: "image/png" };
const s = createServer((q, r) => { const p = new URL(q.url, "http://x").pathname.slice(1); try { const b = readFileSync(p); r.writeHead(200, { "content-type": T[p.split(".").pop()] || "text/plain" }); r.end(b); } catch { r.writeHead(404); r.end(); } }).listen(0);
await new Promise((r) => s.once("listening", r));
const b = await pp.launch({ executablePath: "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", headless: true });
const c = JSON.parse(readFileSync("canvas.json", "utf8")).artboards.filter((a) => !names.length || names.includes(a.file.slice(0, -5)));
await Promise.all(c.map(async (a) => { const p = await b.newPage(); await p.setViewport({ width: a.w, height: a.h, deviceScaleFactor: a.w > 1000 ? 1 : 2 }); await p.goto(`http://127.0.0.1:${s.address().port}/${a.file}`, { waitUntil: "networkidle0", timeout: 30000 }); await p.evaluate(() => document.fonts.ready);
  console.log(a.file, await p.evaluate(() => getComputedStyle(document.querySelector(".wordmark svg")).animationName)); await p.screenshot({ path: `${out}/${a.file.slice(0, -5)}.png` }); await p.close(); }));
await b.close(); s.close();
