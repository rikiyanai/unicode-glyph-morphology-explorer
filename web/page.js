// Draws the character grid and passes keys to the program.
const CELL_W = 8;
const CELL_H = 16;
const MIN_COLS = 118;
const MIN_ROWS = 30;
const BACKGROUND = 0x111111;

const canvas = document.getElementById("screen");
const typing = document.getElementById("typing");
const frame = document.getElementById("frame");
const statusLine = document.getElementById("status");
const screenText = document.getElementById("screen-text");
const context = canvas.getContext("2d");
const worker = new Worker("worker.js", { type: "module" });

let rows = 0;
let cols = 0;
let grid = [];
let cursor = null;
let zoom = 0; // In device pixels for each glyph pixel. 0 means not chosen yet.
let running = false;

// The 256 terminal colors, packed the way ImageData stores them.
const pack = (r, g, b) => (255 << 24 | b << 16 | g << 8 | r) >>> 0;
const palette = [
  [0, 0, 0], [205, 0, 0], [0, 205, 0], [205, 205, 0], [0, 0, 238], [205, 0, 205], [0, 205, 205], [229, 229, 229],
  [127, 127, 127], [255, 0, 0], [0, 255, 0], [255, 255, 0], [92, 92, 255], [255, 0, 255], [0, 255, 255], [255, 255, 255],
].map((c) => pack(...c));
const level = (n) => (n ? 55 + 40 * n : 0);
for (let i = 0; i < 216; i++) palette.push(pack(level(Math.floor(i / 36)), level(Math.floor(i / 6) % 6), level(i % 6)));
for (let i = 0; i < 24; i++) palette.push(pack(8 + 10 * i, 8 + 10 * i, 8 + 10 * i));
const color = (n) => (n < 0 ? pack(BACKGROUND >> 16, BACKGROUND >> 8 & 255, BACKGROUND & 255) : palette[n]);

// Glyph rasters, 32 bytes for each character, in files of 4096 characters.
const chunks = new Map();
let known = null;
async function loadChunk(number) {
  chunks.set(number, null);
  known ??= fetch("glyphs/index.json").then((r) => r.json()).then((index) => new Set(index.chunks));
  if (!(await known).has(number)) return chunks.set(number, new Uint8Array(0));
  const response = await fetch(`glyphs/${number.toString(16)}.bin.gz`);
  const unpacked = new Response(response.body.pipeThrough(new DecompressionStream("gzip")));
  chunks.set(number, new Uint8Array(await unpacked.arrayBuffer()));
  drawAll();
}

const BLANK = new Uint16Array(16);
const MISSING = Uint16Array.from({ length: 16 }, (_, y) => (y < 2 || y > 13 ? 0 : y === 2 || y === 13 ? 0x7e00 : 0x4200));
function glyph(char) {
  const code = char.codePointAt(0);
  if (code === 32 || code === 0x3000) return BLANK;
  const data = chunks.get(code >> 12);
  if (!data) {
    if (data === undefined) loadChunk(code >> 12);
    return BLANK;
  }
  const lines = new Uint16Array(16);
  let ink = 0;
  for (let y = 0; y < 16; y++) ink |= lines[y] = data[(code & 4095) * 32 + y * 2] << 8 | data[(code & 4095) * 32 + y * 2 + 1];
  return ink ? lines : MISSING;
}

function drawRow(y) {
  const { cells, colors } = grid[y];
  const image = context.createImageData(cols * CELL_W, CELL_H);
  const pixels = new Uint32Array(image.data.buffer);
  const foreground = [];
  let x = 0;
  for (const [count, fg, bg] of colors) {
    for (let line = 0; line < CELL_H; line++) {
      const start = line * image.width + x * CELL_W;
      pixels.fill(color(bg), start, start + count * CELL_W);
    }
    for (let i = 0; i < count; i++) foreground.push(color(fg));
    x += count;
  }
  cells.forEach((text, column) => {
    if (!text || text === " ") return;
    // A 16 pixel glyph in one cell may run into an empty neighbor. Otherwise
    // it is squeezed to 8 pixels so that it does not cover the next character.
    const room = cells[column + 1] === "" || cells[column + 1] === " ";
    for (const char of text) {
      const lines = glyph(char);
      const wide = lines.some((bits) => bits & 255);
      for (let line = 0; line < CELL_H; line++) {
        for (let bit = 0; bit < 16; bit++) {
          if (!(lines[line] >> (15 - bit) & 1)) continue;
          const px = column * CELL_W + (wide && !room ? bit >> 1 : bit);
          if (px < image.width) pixels[line * image.width + px] = foreground[column];
        }
      }
    }
  });
  if (cursor && cursor[0] === y) {
    const start = 14 * image.width + cursor[1] * CELL_W;
    pixels.fill(color(252), start, start + CELL_W);
    pixels.fill(color(252), start + image.width, start + image.width + CELL_W);
  }
  context.putImageData(image, 0, y * CELL_H);
}

let pending = false;
function drawAll() {
  if (pending) return;
  pending = true;
  requestAnimationFrame(() => {
    pending = false;
    grid.forEach((row, y) => row && drawRow(y));
  });
}

function draw(message) {
  const before = cursor;
  cursor = message.cursor;
  const changed = new Set();
  for (const [y, [text, colors]] of Object.entries(message.rows)) {
    if (y >= rows) continue;
    const cells = text.split("\t");
    if (cells.length !== cols) continue; // Sent before a resize.
    grid[y] = { cells, colors };
    changed.add(Number(y));
  }
  if (String(before) !== String(cursor)) for (const at of [before, cursor]) if (at && grid[at[0]]) changed.add(at[0]);
  changed.forEach(drawRow);
  if (changed.size) screenText.textContent = grid.map((row) => (row ? row.cells.join("").trimEnd() : "")).join("\n");
}

function resize() {
  const ratio = window.devicePixelRatio || 1;
  const width = frame.clientWidth;
  const height = window.innerHeight - frame.getBoundingClientRect().top - window.scrollY
    - document.querySelector("footer").offsetHeight - 16;
  const fit = (scale) => [Math.floor(height * ratio / (CELL_H * scale)), Math.floor(width * ratio / (CELL_W * scale))];
  let scale = zoom;
  if (!scale) {
    scale = Math.max(1, Math.round(ratio));
    while (fit(scale + 1)[0] >= MIN_ROWS && fit(scale + 1)[1] >= MIN_COLS) scale++;
  }
  const [fitRows, fitCols] = fit(scale);
  const next = [Math.max(MIN_ROWS, fitRows), Math.max(MIN_COLS, fitCols)];
  canvas.style.width = `${next[1] * CELL_W * scale / ratio}px`;
  canvas.dataset.scale = scale;
  if (next[0] === rows && next[1] === cols) return;
  [rows, cols] = next;
  canvas.width = cols * CELL_W;
  canvas.height = rows * CELL_H;
  grid = Array(rows).fill(null);
  worker.postMessage({ size: [rows, cols], start: running ? undefined : startOptions() });
  running = true;
}

function startOptions() {
  const { program, option, value, files, packages } = document.body.dataset;
  const chosen = new URLSearchParams(location.search).get(option) || value;
  return {
    program,
    args: chosen ? [`--${option}`, chosen] : [],
    files: files.split(" "),
    packages: packages ? packages.split(" ") : [],
  };
}

const NAMED = {
  ArrowDown: 258, ArrowUp: 259, ArrowLeft: 260, ArrowRight: 261, Home: 262, End: 360,
  PageDown: 338, PageUp: 339, Backspace: 263, Enter: 10, Escape: 27,
};
const codeFor = (key) => {
  if (NAMED[key]) return NAMED[key];
  if ([...key].length !== 1) return 0;
  const code = key.codePointAt(0);
  return code < 127 ? code : -code;
};
const send = (keys) => worker.postMessage({ keys });

addEventListener("keydown", (event) => {
  if (event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return;
  if (event.target.closest("input")) return;
  if (event.target.closest("button, a") && "Enter ".includes(event.key)) return;
  const code = codeFor(event.key);
  if (!code) return;
  event.preventDefault();
  send([code]);
});

// A focused text field also gets the letters that keyboard extensions such as
// Vimium would take, and it opens the keyboard on a phone.
typing.addEventListener("input", () => {
  send([...typing.value].map(codeFor).filter(Boolean));
  typing.value = "";
});
canvas.addEventListener("click", () => typing.focus({ preventScroll: true }));
document.getElementById("keys").addEventListener("pointerdown", (event) => event.preventDefault());

let wheel = 0;
canvas.addEventListener("wheel", (event) => {
  if (event.ctrlKey || Math.abs(event.deltaX) > Math.abs(event.deltaY)) return;
  event.preventDefault();
  wheel += event.deltaMode ? event.deltaY * CELL_H : event.deltaY;
  const steps = Math.trunc(wheel / 40);
  wheel -= steps * 40;
  if (steps) send(Array(Math.min(20, Math.abs(steps))).fill(steps > 0 ? 258 : 259));
}, { passive: false });

document.getElementById("keys").addEventListener("click", (event) => {
  const { key, zoom: change } = event.target.dataset;
  if (key) send([codeFor(key)]);
  if (change) {
    zoom = Math.max(1, Number(canvas.dataset.scale) + Number(change));
    resize();
  }
});

document.getElementById("copy").addEventListener("click", async () => {
  await navigator.clipboard.writeText(screenText.textContent);
  statusLine.textContent = "Copied the screen as text.";
});

document.getElementById("find")?.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = event.target.elements.text.value.trim();
  if (text) send([codeFor(event.submitter?.value || "/"), ...[...text].map(codeFor), 10]);
  typing.focus({ preventScroll: true });
});

document.addEventListener("visibilitychange", () => worker.postMessage({ hidden: document.hidden }));
addEventListener("resize", resize);

const began = performance.now();
worker.onmessage = ({ data }) => {
  if (data.draw) draw(JSON.parse(data.draw));
  if (data.status) statusLine.textContent = data.status;
  if (data.ready) {
    statusLine.textContent = "Ready. Use the keyboard or the buttons.";
    canvas.dataset.readyAfter = Math.round(performance.now() - began);
    typing.focus({ preventScroll: true });
  }
  if (data.error) {
    console.error(data.error);
    statusLine.textContent = `The program stopped. Reload the page to try again. ${data.error.trim().split("\n").pop()}`;
  }
};
worker.onerror = () => { statusLine.textContent = "This browser could not start the program."; };

resize();
