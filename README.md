# NYXCORE N27 — Browser AI

**NYXCORE** is a static website. **CRYSTAL C27** runs directly inside the visitor's browser.

## Open it
When GitHub Pages is enabled for this repository, open the published Pages URL. The root `index.html` forwards to `/static/` automatically.

## No backend
The GitHub Pages version uses:
- HTML, CSS and JavaScript only.
- Transformers.js loaded from jsDelivr.
- The Qwen2.5 0.5B Instruct model from the ONNX Community on Hugging Face, quantized for browser inference.
- WebGPU when supported, with a WebAssembly CPU fallback.
- GDELT's public news search API for live news results.

There is no FastAPI server, Python runtime, Ollama service, or hosted model API required for the static chat page. The old Python application files remain in the repository as a separate optional prototype; the GitHub Pages entry point does not call them.

## First visit
The browser downloads the model files on first use. This can take a while and uses browser storage/cache. Later visits may reuse cached files. A modern desktop browser with a working WebGPU implementation is recommended. CPU fallback may be slow and may need substantial memory.

## Live information
For questions that appear to need recent updates, NYXCORE queries GDELT from the browser and supplies returned article titles, dates, and links to the local model. Search can fail due to network, browser CORS, or third-party service availability. If it fails, NYXCORE says it could not verify current information. Search results are not proof that a rumour is true; the model is instructed to distinguish confirmed reports from speculation.

## Privacy and limitations
- Chat history is kept in the current page's memory only and disappears when the page is reloaded.
- Model inference happens in the browser after model download.
- Search queries are sent to the public GDELT service.
- Model quality is limited by the small 0.5B parameter model. It is not equivalent to a large hosted assistant and may make mistakes.
- No API keys are embedded in the website.
- This browser-only version has no account system, cloud sync, server-side memory, voice, image understanding, or autonomous actions.

## Repository
The static GitHub Pages entry point is `index.html`; the chat UI and JavaScript are in `static/`.
