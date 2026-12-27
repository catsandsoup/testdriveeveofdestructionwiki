# Test Drive: Eve of Destruction — Developer & Modding Wiki

Structured 5-track Docusaurus **2.4.3** documentation site and **Context7 MCP** knowledge corpus covering `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`), and `catsandsoup/eod-mods`.

- **Live Site:** https://catsandsoup.github.io/testdriveeveofdestructionwiki/
- **Context7 Config:** [`context7.json`](context7.json) (indexes `docs/` cleanly, excluding raw mirrors, authored sources, and repo boilerplate)
- **Machine Retrieval:** `static/knowledge-index.json` (schema v3), `static/asset-remaster-manifest.json` (3,961 rows), `static/llms.txt`, `static/llms-full.txt`, and `static/raw/`

## 5-Track Structure

| Track | Folder | Purpose |
| :--- | :--- | :--- |
| **1. Start Here** | `docs/01-start-here/` | Project overview, end-to-end architecture walkthrough, goal-based Documentation Map, quick-start build |
| **2. How-To Guides** | `docs/02-guides/` | Copy-pasteable recipes: `EOD_DIFF=1` decomp, `eod --mcp` QA, `.eodmod` publishing, Blender 4.2+, physical NASCAR ISO conversion, GitHub/Oracle/Supabase hosting |
| **3. Engine Systems** | `docs/03-systems/` | Ordered architecture manual: Core/Cooker → PS2-to-Plume → PBR/Shadows → Vehicles/Damage → Tracks/Collision → AI/Modes/Dares → Online/Joint Play/Streaming → Unified UI/Paint Shop → NASCAR Runtime |
| **4. Proprietary Formats** | `docs/04-formats/` | 8 dedicated byte-level specs (`0TSR`, `EODCOOK` v9, `MODL`/`VIF`/`Bone.mvl`, `GRAF`/`SCOL`/`ILIN`, `TEX`/`EODHTX2` BC7, `VALT`, `SPU2`/`ESFX`, `.eodmod`/`.eodlivery`/`.eodsave`) |
| **5. Codebase & Data Reference** | `docs/05-reference/` | Auto-generated file-by-file annotated directories (`src/`, `runtime/`, `tools/`), CMake/ctests, symbols/HLE, 13,890-function census, MCP schemas, retail events, 3,961-asset atlas, Workshop catalog & PBR audit |

## Refresh & Build

```sh
nvm use
npm ci
python3 scripts/import-knowledge.py \
  --main /path/to/eod-recomp \
  --shadows /path/to/eod-recomp-shadows \
  --mods /path/to/eod-mods
npm run build
```

Edit curated Tracks 1–4 under `authored/01-start-here/` through `authored/04-formats/` and re-run `scripts/import-knowledge.py`; Track 5 (`docs/05-reference/`) regenerates automatically from live source code and configs.
