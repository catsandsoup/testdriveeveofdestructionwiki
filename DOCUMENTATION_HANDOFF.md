# Documentation Maintenance Handoff

This repository is the dual-audience (**Human Developers/Modders + Context7 MCP**) documentation site for *Test Drive: Eve of Destruction* Remastered.

## Architecture: Authored Manuals + Auto-Extracted Reference

- **Curated Tracks 1–4 (`authored/01-start-here/` .. `authored/04-formats/`):** Hand-authored, code-verified manuals, guides, and byte-level format specs. Every page starts with a `What this page is / Applies to / Primary source files` orientation callout, includes self-contained language-tagged code snippets for Context7's 5-metric ranking, and concludes with explicit **Next Steps**.
- **Auto-Generated Track 5 (`docs/05-reference/`):** Built directly from `eod-recomp`, `eod-recomp-shadows`, and `eod-mods` by `scripts/import-knowledge.py` (file-by-file annotated `src/`, `runtime/`, and `tools/` directories, CMake/ctests, symbols/HLE, 13,890-function census, MCP schemas, retail events, 3,961-asset atlas, Workshop catalog, and PBR deep audit).
- **Never publish raw internal sprint/research dumps** (e.g. `PAINT_SHOP_COMPETITIVE_RESEARCH.md` or `UNIFIED_UI_HANDOFF.md`) into `docs/`; distill verified technical contracts into `authored/03-systems/` instead.
- **Context7 MCP config (`context7.json`):** Indexes `docs/` only and excludes `authored/`, `static/`, `scripts/`, `README.md`, `CONTRIBUTING.md`, and `DOCUMENTATION_HANDOFF.md` so Context7 retrieves zero duplicates or boilerplate.

## Refresh, Verify & Publish

```sh
nvm use
npm ci
python3 scripts/import-knowledge.py \
  --main ../eod-recomp \
  --shadows ../eod-recomp-shadows \
  --mods ../eod-mods
BASE_URL=/testdriveeveofdestructionwiki/ npm run build
npm run build
```

Verify zero leaked local paths (`/Users/`, `/private/tmp/`, `C:\Users\`), zero broken links, and green GitHub Actions Pages deployment after pushing to `main`.
