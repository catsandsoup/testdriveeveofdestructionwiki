# Contributing Technical Knowledge

This repository documents *Test Drive: Eve of Destruction* (`SLUS_209.10`) reverse engineering, decompilation, native PC/Mac engine architecture (`eod-recomp`), next-gen PBR graphics (`eod-recomp-shadows`), and modding pipelines for humans, Context7 MCP, and LLMs.

## Rules for Adding or Revising Findings

1. **Label branch and target explicitly:** Original PS2 `SLUS_209.10`, `eod-recomp` (`main` — Native Plume Classic), and `eod-recomp-shadows` (`pbr-layer2a` — PBR/HDR/BC7 graphics branch) are distinct targets. Never blend planned roadmap items into claims of implemented behavior.
2. **Edit upstream sources first:** Almost all pages under `docs/` are imported or auto-generated from `eod-recomp`, `eod-recomp-shadows`, and `eod-mods` via `scripts/import-knowledge.py`. Update the upstream spec, header, config, or CSV first and re-run the generator rather than hand-editing generated pages.
3. **Never commit game binaries or private data:** Do not commit game executables, ISO/disc contents, extracted retail textures/models, generated `gen/rec_*.c` dumps, credentials, or personal local filesystem paths.
4. **Preserve technical precision:** Keep exact `SLUS_209.10` addresses, struct layouts, byte offsets, FourCC tags, and schema version numbers intact. Separate verified observations (`verified-retail-data`, `extracted-from-code`, `implemented-pbr-branch`) from specs and plans (`implementation-spec`, `acceptance-spec`, `code-audit-and-roadmap`).
5. **Validate MDX 1 & links:** Run `npm run build` before committing. Docusaurus 2.4.3 treats unescaped `<` and `{...}` in prose as JSX; `scripts/import-knowledge.py` escapes these automatically while preserving clean raw Markdown under `static/raw/`.
