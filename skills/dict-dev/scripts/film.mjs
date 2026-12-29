// Records strips of consecutive frames from a browser game, so that movement can be judged from pictures.
import { writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const HELP = `node film.mjs <url> <out.png> [options]

  --hold KeyD,Space       keys to hold while filming (KeyboardEvent.code or Playwright names)
  --click 640,300         click there first
  --before "js"           run in the page first, for example to load a scene or stop the clock
  --step "js"             run between two frames to advance the game's own clock. Without it, time runs by itself
  --warmup 10             steps (or frames) before the first picture
  --frames 12             number of pictures
  --every 50              milliseconds between pictures when time runs by itself
  --scale 1               2 draws the crop with double the detail, for a small player character
  --size 1280x720         window, add "@touch" for a phone
  --crop x,y,w,h          part of the window to keep, for example around the player character
  --columns 6             pictures in a row
  --frame                 show the game inside a frame of another page, as game sites do
  --wait 3000             milliseconds to load

Needs Playwright in the current project or installed globally. Example, a walk cycle seen close up:
  node film.mjs http://localhost:5173/?test walk.png --before "__game.manual()" --step "__game.step(1/20)" --hold KeyD --crop 480,200,320,320

Without a graphics card a picture can take seconds. Use a small window such as 640x360 with --scale 2, and the game's low quality.`;

const args = process.argv.slice(2);
if (args.length < 2 || args.includes("--help")) {
  console.log(HELP);
  process.exit(args.includes("--help") ? 0 : 1);
}
const [url, out] = args;
const option = (name, fallback) => {
  const at = args.indexOf(`--${name}`);
  return at < 0 ? fallback : args[at + 1];
};
const numbers = (text) => text.split(/[x,]/).map(Number);

let playwright;
for (const from of [pathToFileURL(`${process.cwd()}/`), import.meta.url]) {
  try {
    playwright = createRequire(from)("playwright");
    break;
  } catch {}
}
if (!playwright) throw new Error("Playwright was not found. Install it in the project: npm i -D playwright");

const [size, touch] = option("size", "1280x720").split("@");
const [width, height] = numbers(size);
const crop = option("crop");
const [x, y, w, h] = crop ? numbers(crop) : [0, 0, width, height];
const before = option("before");
const step = option("step");
const frames = Number(option("frames", 12));
const scale = Number(option("scale", 1));
const every = Number(option("every", 50));

const browser = await playwright.chromium.launch(
  process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {},
);
try {
  const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor: scale, hasTouch: !!touch, isMobile: !!touch });
  const errors = [];
  page.on("pageerror", (error) => errors.push(String(error)));
  let game = page;
  if (args.includes("--frame")) {
    const host = new URL("/__film", url).href;
    await page.route(host, (route) =>
      route.fulfill({
        contentType: "text/html",
        body: `<body style="margin:0"><iframe src="${url}" style="border:0;width:100vw;height:100vh"></iframe>`,
      }),
    );
    await page.goto(host);
    game = await (await page.waitForSelector("iframe")).contentFrame();
  } else await page.goto(url);
  await page.waitForTimeout(Number(option("wait", 3000)));

  if (option("click")) await page.mouse.click(...numbers(option("click")));
  if (before) await game.evaluate(before);
  const keys = (option("hold", "") || "").split(",").filter(Boolean);
  for (const key of keys) await page.keyboard.down(key);
  const advance = () => (step ? game.evaluate(step) : page.waitForTimeout(every));
  for (let i = 0; i < Number(option("warmup", 0)); i++) await advance();

  const pictures = [];
  for (let i = 0; i < frames; i++) {
    if (i) await advance();
    const image = await page.screenshot({ type: "jpeg", quality: 90, clip: { x, y, width: w, height: h } });
    pictures.push(`data:image/jpeg;base64,${image.toString("base64")}`);
  }
  for (const key of keys) await page.keyboard.up(key);

  const columns = Math.min(Number(option("columns", 6)), frames);
  const sheet = await browser.newPage({ deviceScaleFactor: scale, viewport: { width: columns * w, height: Math.ceil(frames / columns) * h } });
  await sheet.setContent(
    `<style>body{margin:0;display:grid;grid-template-columns:repeat(${columns},${w}px)}div{position:relative;height:${h}px}
    b{position:absolute;left:4px;top:4px;font:700 14px sans-serif;background:#000;color:#fff;padding:1px 5px}</style>` +
      pictures.map((source, i) => `<div><img src="${source}"><b>${i + 1}</b></div>`).join(""),
  );
  writeFileSync(out, await sheet.screenshot());
  console.log(`${out}: ${frames} frames, ${columns} in a row, read from left to right`);
  if (errors.length) console.log("Errors in the page:\n" + errors.join("\n"));
} finally {
  await browser.close();
}
