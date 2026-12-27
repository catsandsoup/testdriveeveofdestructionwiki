# Documentation Maintenance Handoff

This repository is the public technical knowledge corpus for *Test Drive: Eve of Destruction* (`SLUS_209.10`), designed for developers, modders, **Context7 MCP**, and LLM coding agents. Keep all published content focused on reusable technical mechanisms, schemas, binary formats, verified decompilation findings, and implementation specifications. Exclude private local paths, credentials, and copyrighted game binary assets. Keep the locked Docusaurus 2.4.3 toolchain.

## Structure & Generated Outputs

- **Five domain folders under `docs/`:**
  - `docs/retail/` — `SLUS_209.10` symbols, HLE hooks, retail track/event matrix, and retail/cooked/`EODHTX2` binary formats
  - `docs/decomp/` — 34 portable C++ decompiled subsystems (`src/decomp_*`) and `EOD_DIFF=1` parity harness
  - `docs/engine/` — Native C++20 engine, 128-car scaling, Online Multiplayer, Unified Play Hub, Paint Shop, Game MCP QA tools, and release notes
  - `docs/remaster/` — `eod-recomp-shadows` (`pbr-layer2a`) PBR/HDR/BC7 pipeline status, deep audit & pre-VU1/GS delivery boundary spec, and 3,961-asset material atlas
  - `docs/modding/` — Workshop, publishing workflow, C++20 World Editor, NASCAR track/car conversion pipelines, and published mod catalog
- **Auto-generated outputs (do not hand-edit):**
  - `knowledge-manifest.json` — Dual-repo commit SHA and SHA-256 provenance for every page
  - `sidebars.js` — Domain-first Docusaurus navigation
  - `static/raw/<domain>/<page>.md` — Clean unescaped raw Markdown mirrors
  - `static/knowledge-index.json` — Structured JSON catalog with domain, branch, evidence tag, and address candidates
  - `static/asset-remaster-manifest.json` — Compact 3,961-row JSON export of `asset_remaster_manifest.csv`
  - `static/llms.txt` and `static/llms-full.txt` — LLM entry point and concatenated Markdown corpus
- **Context7 MCP configuration:** `context7.json` indexes `docs/` while excluding `static/`, `scripts/`, and build directories so Context7 never indexes duplicate raw mirrors.

## Refresh & Verification Workflow

From the wiki checkout (Node 22 + Python 3):

```sh
nvm use
npm ci
python3 scripts/import-knowledge.py \
  --main ../eod-recomp \
  --shadows ../eod-recomp-shadows \
  --mods ../eod-mods
npm run build
```

Environment variable equivalents: `EOD_MAIN_SOURCE`, `EOD_SHADOWS_SOURCE`, and `EOD_MODS_SOURCE` (CLI flags take precedence).

### Pre-Commit Checklist

1. Confirm `npm run build` succeeds with zero broken links or MDX 1 syntax errors.
2. Scan `docs/` and `static/` for leaked local paths (`/Users/`, `/private/tmp/`, `C:\Users\`) or accidental binary assets.
3. Verify `knowledge-manifest.json` records the expected commit SHAs for `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`), and `eod-mods`.
4. After pushing to `main`, verify the GitHub Actions workflow (`Build and deploy documentation`) succeeds for that exact commit and confirm the live GitHub Pages site serves the updated pages and JSON manifests.
