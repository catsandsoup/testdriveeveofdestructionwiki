import React, { useState } from 'react';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import PS2Button from './PS2Button';

function StatMeter({ label, value, max = 5 }) {
  const blocks = [];
  for (let i = 1; i <= max; i++) {
    blocks.push(
      <span
        key={i}
        className={`stat-meter__block ${i <= value ? 'stat-meter__block--active' : ''}`}
      />
    );
  }
  return (
    <div className="stat-meter">
      <span className="stat-meter__label">{label}</span>
      <div className="stat-meter__track">{blocks}</div>
      <span className="stat-meter__val">{value}/{max}</span>
    </div>
  );
}

export default function TdeodHub() {
  const [activeCategory, setActiveCategory] = useState('all');

  const subsystems = [
    {
      title: 'SLUS_209.10 Symbols & HLE',
      platform: 'RETAIL / 356 SYMBOLS',
      badge: '431 HOOKS',
      desc: 'Complete PS2 symbol map ([V]/[I]), wrap/replace runtime hook table, and pbr-layer2a hook deltas extracted directly from config/.',
      link: '/retail/SYMBOLS_AND_HLE',
      category: 'retail',
      stats: [
        { label: 'Symbols', val: 5 },
        { label: 'HLE Hooks', val: 5 },
      ],
    },
    {
      title: 'Car & Track Models + Damage',
      platform: '0TSR v6 / EODCOOK v9',
      badge: 'MESHES & BONES',
      desc: 'All 37 vehicle models, VU1 0x2E0 Bone.mvl denting, 128-car slots, GRAF track layers, SCOL/SOBL/ILIN collision, and VALT rules.',
      link: '/retail/CAR_MODELS_AND_DAMAGE',
      category: 'retail',
      stats: [
        { label: 'Vehicles', val: 5 },
        { label: 'Tracks', val: 5 },
      ],
    },
    {
      title: 'Decompiled Subsystems',
      platform: '34 DECOMP MODULES',
      badge: 'EOD_DIFF PARITY',
      desc: 'Portable C++ decompilations of physics/SCOL, vehicle damage, Battle AI, chicken weapons, trailers, career, and 13,890-function census.',
      link: '/decomp/DECOMP_SUBSYSTEMS',
      category: 'retail',
      stats: [
        { label: 'Physics/AI', val: 5 },
        { label: 'Bit Parity', val: 5 },
      ],
    },
    {
      title: 'PS2 vs Plume Architecture',
      platform: 'GS/VU -> PLUME -> PBR',
      badge: 'RENDER PIPELINE',
      desc: 'Side-by-side spec of legacy PS2 GS/VU scaffolding, Native Plume Classic (main), RenderPassTag PBR (pbr-layer2a), and C++20 core.',
      link: '/engine/PS2_VS_PLUME_ARCHITECTURE',
      category: 'engine',
      stats: [
        { label: 'Plume Core', val: 5 },
        { label: '128 Cars', val: 5 },
      ],
    },
    {
      title: 'Online, Streaming & Joint Play',
      platform: 'WIRE v28 / v3 / 0x60+',
      badge: 'MODS + SKINS',
      desc: 'Garage Codes, 2P split-screen Joint Play, Opus voice, hybrid P2P/HTTP mod streaming, QOI-style online skin streaming, and MCP QA.',
      link: '/engine/ONLINE_NETPLAY_AND_STREAMING',
      category: 'engine',
      stats: [
        { label: 'Netplay', val: 5 },
        { label: 'Streaming', val: 5 },
      ],
    },
    {
      title: 'Wreckfest 2 PBR Deep Audit',
      platform: 'PBR-LAYER2A BRANCH',
      badge: 'PRE-VU1 SPEC',
      desc: 'Pre-VU1/GS delivery boundary, real EE hooks vs H1-H16 heuristics, 14-track optical matrix, LOD0 interiors, and G1-G10 gates.',
      link: '/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN',
      category: 'remaster',
      stats: [
        { label: 'EE Hooks', val: 5 },
        { label: 'Lighting', val: 5 },
      ],
    },
    {
      title: 'PBR Pipeline & 3,961 Atlas',
      platform: 'HDR / AGX / BC7',
      badge: '14 TRACKS / 37 CARS',
      desc: 'Implemented HDR/AgX/Karis bloom, 4K HDRI IBL, 1M-blade 3D grass, volumetric dust, TAA, SSR, and the 3,961-asset material atlas.',
      link: '/remaster/ASSET_REMASTER_ATLAS',
      category: 'remaster',
      stats: [
        { label: 'BC7 Pack', val: 5 },
        { label: '3,961 Rows', val: 5 },
      ],
    },
    {
      title: 'NASCAR, Workshop & Tools',
      platform: '134 TOOLS / 32 TRACKS',
      badge: 'CREATION KIT',
      desc: 'NASCAR Dirt to Daytona C++20 track/car/wheel/ESFX converter, Blender 4.2+ addon, World Editor, FBX 7.4 writer, and Workshop catalog.',
      link: '/modding/NASCAR_PIPELINE_COMPLETE',
      category: 'modding',
      stats: [
        { label: 'NASCAR', val: 5 },
        { label: '134 Tools', val: 5 },
      ],
    },
  ];

  const filteredSubsystems = activeCategory === 'all'
    ? subsystems
    : subsystems.filter((s) => s.category === activeCategory);

  return (
    <div className="eod-hub">
      <div className="eod-topbar">
        <div className="eod-topbar__left">
          <span className="eod-topbar__badge">EOD C++20</span>
          <span className="eod-topbar__text">
            SLUS_209.10 • Native PC/Mac Remaster, Decomp, PBR Graphics &amp; Modding Wiki
          </span>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
          <span className="ps2-pill ps2">MAIN: PLUME CLASSIC</span>
          <span className="ps2-pill active">PBR-LAYER2A: HDR / BC7</span>
        </div>
      </div>

      <div className="ps2-panel ps2-panel-riveted eod-hero">
        <div className="eod-hero__inner">
          <div style={{ flexShrink: 0 }}>
            <img
              src={useBaseUrl('/img/logo.svg')}
              alt="Test Drive: Eve of Destruction Logo"
              className="eod-hero__logo"
            />
          </div>

          <div className="eod-hero__body">
            <div className="eod-hero__kicker">
              TECHNICAL, DECOMPILATION, PBR REMASTER &amp; MODDING KNOWLEDGE CORPUS
            </div>

            <h1 className="eod-hero__title">
              <span style={{ fontFamily: "'Russo One', sans-serif" }}>Test Drive:</span>
              <span className="spray-graffiti">EVE OF DESTRUCTION</span>
            </h1>

            <p className="eod-hero__desc">
              Evidence-backed engineering documentation for developers, modders, and AI coding agents (Context7 MCP &amp; <code>llms.txt</code>).
              Covers the <strong>SLUS_209.10</strong> symbol/HLE map and binary formats, 34 portable C++ decompiled subsystems, the native PC/Mac <strong>eod-recomp</strong> engine (128-car grids, online multiplayer, Unified UI, Paint Shop, Workshop, World Editor), and the <strong>pbr-layer2a</strong> HDR/BC7/shadows graphics remaster.
            </p>

            <div className="eod-actions">
              <Link to="/engine/PS2_VS_PLUME_ARCHITECTURE" className="stamped-tab stamped-tab--primary">
                <span>PS2 VS PLUME</span>
                <PS2Button btn="cross" />
              </Link>

              <Link to="/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN" className="stamped-tab stamped-tab--yellow">
                <span>PBR DEEP AUDIT</span>
                <PS2Button btn="triangle" />
              </Link>

              <Link to="/decomp/DECOMP_SUBSYSTEMS" className="stamped-tab">
                <span>DECOMP &amp; SYMBOLS</span>
                <PS2Button btn="square" />
              </Link>

              <Link to="/modding/NASCAR_PIPELINE_COMPLETE" className="stamped-tab">
                <span>NASCAR &amp; MODDING</span>
                <PS2Button btn="circle" />
              </Link>
            </div>
          </div>
        </div>
      </div>

      <div style={{ marginBottom: '22px' }}>
        <div className="eod-section-header">
          <div>
            <h2 style={{ margin: '0 0 4px', fontSize: '1.25rem' }}>
              Knowledge Domains &amp; Technical Specifications
            </h2>
            <span style={{ fontSize: '0.88rem', color: 'var(--eod-text-muted)' }}>
              Filter by engineering domain to inspect source-backed specifications, binary schemas, and verification contracts:
            </span>
          </div>

          <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
            <button
              type="button"
              onClick={() => setActiveCategory('all')}
              className={`stamped-tab ${activeCategory === 'all' ? 'stamped-tab--active' : ''}`}
            >
              All [8]
            </button>
            <button
              type="button"
              onClick={() => setActiveCategory('retail')}
              className={`stamped-tab ${activeCategory === 'retail' ? 'stamped-tab--active' : ''}`}
            >
              Retail &amp; Decomp
            </button>
            <button
              type="button"
              onClick={() => setActiveCategory('engine')}
              className={`stamped-tab ${activeCategory === 'engine' ? 'stamped-tab--active' : ''}`}
            >
              Engine &amp; Online
            </button>
            <button
              type="button"
              onClick={() => setActiveCategory('remaster')}
              className={`stamped-tab ${activeCategory === 'remaster' ? 'stamped-tab--active' : ''}`}
            >
              PBR Remaster
            </button>
            <button
              type="button"
              onClick={() => setActiveCategory('modding')}
              className={`stamped-tab ${activeCategory === 'modding' ? 'stamped-tab--active' : ''}`}
            >
              Modding &amp; Editor
            </button>
          </div>
        </div>

        <div className="eod-grid">
          {filteredSubsystems.map((sub, i) => (
            <Link key={i} to={sub.link} style={{ textDecoration: 'none', display: 'block' }}>
              <div className="ps2-panel ps2-panel-riveted eod-card">
                <div className="eod-card__meta">
                  <span className="eod-card__platform">{sub.platform}</span>
                  <span className="eod-card__badge">{sub.badge}</span>
                </div>

                <h3 className="eod-card__title">{sub.title}</h3>
                <p className="eod-card__desc">{sub.desc}</p>

                <div className="eod-card__meters">
                  {sub.stats.map((st, idx) => (
                    <StatMeter key={idx} label={st.label} value={st.val} />
                  ))}
                </div>

                <div className="eod-card__footer">
                  <span>Open Reference</span>
                  <span style={{ color: 'var(--eod-accent)', fontWeight: 'bold' }}>→</span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>

      <div className="ps2-panel" style={{ marginTop: '28px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px', flexWrap: 'wrap', gap: '8px' }}>
          <strong style={{ fontSize: '0.96rem', color: 'var(--eod-heading)' }}>
            Structured Retrieval for Context7 MCP, Modders &amp; LLMs
          </strong>
          <span style={{ fontSize: '0.78rem', color: 'var(--eod-text-muted)', fontFamily: 'var(--ifm-font-family-monospace)' }}>
            MACHINE-READABLE CORPUS
          </span>
        </div>

        <p style={{ fontSize: '0.92rem', color: 'var(--eod-text-secondary)', margin: '0 0 14px', lineHeight: '1.6' }}>
          Query 36 indexed technical documents, 13,890 lifted functions, 356 symbols, 431 HLE hooks, ~134 tools/services, and all 3,961 retail material classifications directly via JSON or raw Markdown:
        </p>

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginBottom: '14px' }}>
          <a href={useBaseUrl('/knowledge-index.json')} target="_blank" rel="noopener noreferrer" className="stamped-tab">
            knowledge-index.json
          </a>
          <a href={useBaseUrl('/asset-remaster-manifest.json')} target="_blank" rel="noopener noreferrer" className="stamped-tab">
            asset-remaster-manifest.json
          </a>
          <a href={useBaseUrl('/llms.txt')} target="_blank" rel="noopener noreferrer" className="stamped-tab">
            llms.txt
          </a>
          <a href={useBaseUrl('/llms-full.txt')} target="_blank" rel="noopener noreferrer" className="stamped-tab">
            llms-full.txt
          </a>
        </div>

        <div className="eod-code-box">
          <code>jq '.entries[] | select(.domain == "remaster" or .domain == "decomp") | &#123;id, source_branch, raw_url&#125;' knowledge-index.json</code>
        </div>
      </div>
    </div>
  );
}
