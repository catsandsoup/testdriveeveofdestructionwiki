# Test Drive: Eve of Destruction — Technical & Modding Wiki

Docusaurus **2.4.3** site and **Context7 MCP / LLM-ready** technical knowledge corpus for *Test Drive: Eve of Destruction* (`SLUS_209.10`), the native PC/Mac remaster (`eod-recomp` `main`), the PBR/HDR/shadows graphics branch (`eod-recomp-shadows` `pbr-layer2a`), and the Workshop mod catalog (`eod-mods`).

- **Live Site:** https://catsandsoup.github.io/testdriveeveofdestructionwiki/
- **Context7 Config:** [`context7.json`](context7.json) (indexes `docs/` cleanly while excluding generated raw mirrors and build files)
- **Machine Retrieval:** `static/knowledge-index.json`, `static/asset-remaster-manifest.json`, `static/llms.txt`, `static/llms-full.txt`, and `static/raw/`

## Domains

| Directory | Contents |
| :--- | :--- |
| `docs/retail/` | `SLUS_209.10` 356-symbol & 431-HLE hook registry, 14-track × event availability matrix, and retail/cooked/`EODHTX2` binary format specs |
| `docs/decomp/` | 34 portable C++ decompiled subsystems (`src/decomp_*`) and `EOD_DIFF=1` bit-exact parity harness |
| `docs/engine/` | C++20 engine/cooker architecture, 128-car grid budgets, Online Multiplayer lobby/sync, Unified Play Hub, Paint Shop specs, Game MCP QA tools, and v1.0–v1.2 release notes |
| `docs/remaster/` | `pbr-layer2a` PBR/HDR/shadows status, Wreckfest 2–grade deep audit & pre-VU1/GS delivery boundary spec, and 3,961-asset material remaster atlas |
| `docs/modding/` | Workshop & hybrid P2P/HTTP distribution, mod publishing, C++20 World Editor spec, NASCAR track/car pipelines, and published Workshop catalog |

## Develop and Build

Use Node 22 (`nvm use`):

```sh
npm ci
npm start
npm run build
npm run serve
```

Production builds enforce strict link checking (`onBrokenLinks: 'throw'`, `onBrokenMarkdownLinks: 'throw'`) on Docusaurus 2.4.3 (React 17 / MDX 1).

## Refresh Knowledge Corpus

Source paths default to sibling checkouts `../eod-recomp`, `../eod-recomp-shadows`, and `../eod-mods` (or `EOD_MAIN_SOURCE`, `EOD_SHADOWS_SOURCE`, `EOD_MODS_SOURCE`):

```sh
python3 scripts/import-knowledge.py \
  --main /path/to/eod-recomp \
  --shadows /path/to/eod-recomp-shadows \
  --mods /path/to/eod-mods
npm run build
```

The generator records repository, branch, commit SHA, dirty state, and SHA-256 checksums for every imported specification and auto-extracted reference page in `knowledge-manifest.json`. See [CONTRIBUTING.md](CONTRIBUTING.md) and [DOCUMENTATION_HANDOFF.md](DOCUMENTATION_HANDOFF.md) for evidence standards and sanitization rules.

## Deployment

`.github/workflows/pages.yml` builds pull requests and deploys successful `main` builds to GitHub Pages.
