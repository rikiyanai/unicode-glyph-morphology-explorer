// Runs Python away from the page, so the page stays responsive.
const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";

const queue = [];
let waiting = null;
let hidden = false;

function deliver() {
  if (!waiting || !queue.length) return;
  const { resolve, timer } = waiting;
  waiting = null;
  clearTimeout(timer);
  resolve(queue.shift());
}

const host = {
  rows: 0,
  cols: 0,
  draw: (json) => postMessage({ draw: json }),
  ready: () => postMessage({ ready: true }),
  // Resolves with a key code, or with -1 after the delay, like getch.
  nextKey: (delay) => new Promise((resolve) => {
    const giveUp = () => {
      // Nothing to animate in a tab that nobody sees.
      if (hidden) waiting.timer = setTimeout(giveUp, 500);
      else { waiting = null; resolve(-1); }
    };
    waiting = { resolve, timer: delay < 0 ? undefined : setTimeout(giveUp, delay) };
    deliver();
  }),
  // The viewers read files in the middle of ordinary code, so this must block.
  fetchNow: (path) => {
    const request = new XMLHttpRequest();
    request.open("GET", new URL(path, location.href), false);
    request.responseType = "arraybuffer";
    request.send();
    if (request.status !== 200) throw new Error(`Could not load ${path} (${request.status})`);
    return new Uint8Array(request.response);
  },
};

const status = (text) => postMessage({ status: text });

// Count bytes as they arrive, for the loading text.
let step = "";
let received = 0;
const plainFetch = self.fetch.bind(self);
self.fetch = async (...args) => {
  const response = await plainFetch(...args);
  if (!response.ok || !response.body) return response;
  const counter = new TransformStream({
    transform(part, controller) {
      received += part.byteLength;
      status(`${step} ${(received / 1e6).toFixed(1)} MB unpacked.`);
      controller.enqueue(part);
    },
  });
  return new Response(response.body.pipeThrough(counter), {
    status: response.status, headers: response.headers,
  });
};

async function start({ program, args, files, packages }) {
  step = "Loading Python.";
  status(step);
  const { loadPyodide } = await import(`${PYODIDE}pyodide.mjs`);
  const python = await loadPyodide({ indexURL: PYODIDE, packages });
  step = "Loading the program and glyphs.";
  received = 0;
  status(step);
  const [archive] = await Promise.all(["program.zip", ...files].map(async (path) => {
    const response = await fetch(new URL(path, location.href));
    if (!response.ok) throw new Error(`Could not load ${path} (${response.status})`);
    return response.arrayBuffer();
  }));
  python.unpackArchive(archive, "zip", { extractDir: "/app" });
  python.registerJsModule("glyph_host", host);
  status("Starting.");
  python.runPython("import sys; sys.path.insert(0, '/app/web/py')");
  await python.pyimport("web_main").start(program, args);
}

onmessage = ({ data }) => {
  if (data.keys) queue.push(...data.keys);
  if (data.size) {
    [host.rows, host.cols] = data.size;
    if (!data.start) queue.push(410); // KEY_RESIZE
  }
  if ("hidden" in data) hidden = data.hidden;
  if (data.start) start(data.start).catch((error) => postMessage({ error: String(error) }));
  deliver();
};
