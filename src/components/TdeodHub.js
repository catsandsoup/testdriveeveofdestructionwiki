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
    <div style={{ maxWidth: '1120px', margin: '0 auto', padding: '10px 0 40px' }}>

      {/* Top Architecture Header Bar */}
      <div style={{
        background: 'linear-gradient(90deg, #131722 0%, #0d1017 100%)',
        border: '1px solid #283140',
        borderRadius: '6px',
        padding: '10px 18px',
        marginBottom: '24px',
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'space-between',
        alignItems: 'center',
        gap: '12px',
        boxShadow: '0 2px 8px rgba(0,0,0,0.6)',
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <span style={{
            background: '#003791',
            color: '#ffffff',
            padding: '3px 10px',
            borderRadius: '3px',
            fontFamily: "'Russo One', sans-serif",
            fontSize: '0.78rem',
            letterSpacing: '0.6px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.5)',
          }}>
            EOD C++20
          </span>
          <span style={{ fontFamily: "'JetBrains Mono', monospace", fontSize: '0.82rem', color: '#cbd5e1' }}>
            SLUS_209.10 • Native PC/Mac Remaster, Decomp, PBR Graphics &amp; Modding Wiki
          </span>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
          <span className="ps2-pill ps2">MAIN: PLUME CLASSIC</span>
          <span className="ps2-pill active">PBR-LAYER2A: HDR / BC7</span>
        </div>
      </div>

      {/* Main Hero: Riveted Galvanized Steel Panel */}
      <div className="ps2-panel ps2-panel-riveted" style={{
        padding: '32px 36px',
        marginBottom: '32px',
      }}>
        <div style={{ display: 'flex', flexWrap: 'wrap', alignItems: 'center', gap: '28px' }}>

          {/* Authentic Square Game Logo */}
          <div style={{ flexShrink: 0 }}>
            <img
              src={useBaseUrl('/img/logo.svg')}
              alt="Test Drive: Eve of Destruction Square Logo"
              style={{
                width: '140px',
                height: '140px',
                borderRadius: '12px',
                border: '2px solid #3b4556',
                boxShadow: '0 8px 24px rgba(0, 0, 0, 0.8), inset 0 1px 0 rgba(255, 255, 255, 0.1)',
                display: 'block',
              }}
            />
          </div>

          {/* Title & Engineering Tagline */}
          <div style={{ flex: 1, minWidth: '280px' }}>
            <div style={{ marginBottom: '6px', display: 'flex', alignItems: 'center', gap: '8px' }}>
              <span style={{
                fontFamily: "'JetBrains Mono', monospace",
                fontSize: '0.76rem',
                fontWeight: 700,
                color: 'var(--ps2-game-yellow)',
                letterSpacing: '1.2px',
                textTransform: 'uppercase',
              }}>
                TECHNICAL, DECOMPILATION, PBR REMASTER &amp; MODDING KNOWLEDGE CORPUS
              </span>
            </div>

            <h1 style={{
              fontSize: '2.4rem',
              margin: '2px 0 14px',
              borderBottom: 'none',
              paddingBottom: 0,
              lineHeight: '1.15',
              display: 'flex',
              flexWrap: 'wrap',
              alignItems: 'center',
              gap: '12px',
            }}>
              <span style={{ color: '#ffffff', fontFamily: "'Russo One', sans-serif" }}>Test Drive:</span>
              <span className="spray-graffiti" style={{ fontSize: '2.5rem', transform: 'rotate(-2deg)' }}>
                EVE OF DESTRUCTION
              </span>
            </h1>

            <p style={{
              fontSize: '0.98rem',
              lineHeight: '1.6',
              color: '#94a3b8',
              maxWidth: '820px',
              margin: '0 0 20px',
            }}>
              Evidence-backed engineering documentation for developers, modders, and AI coding agents (Context7 MCP &amp; <code>llms.txt</code>).
              Covers the <strong>SLUS_209.10</strong> symbol/HLE map and binary formats, 34 portable C++ decompiled subsystems, the native PC/Mac <strong>eod-recomp</strong> engine (128-car grids, online multiplayer, Unified UI, Paint Shop, Workshop, World Editor), and the <strong>pbr-layer2a</strong> HDR/BC7/shadows graphics remaster.
            </p>

            {/* Career-style Action Buttons */}
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '12px' }}>
              <Link
                to="/engine/CPP20_ARCHITECTURE_SPEC"
                className="stamped-tab stamped-tab--primary"
              >
                <span>C++20 ENGINE</span>
                <PS2Button btn="cross" />
              </Link>

              <Link
                to="/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN"
                className="stamped-tab stamped-tab--yellow"
              >
                <span>PBR DEEP AUDIT</span>
                <PS2Button btn="triangle" />
              </Link>

              <Link
                to="/decomp/DECOMP_SUBSYSTEMS"
                className="stamped-tab"
              >
                <span>DECOMP &amp; SYMBOLS</span>
                <PS2Button btn="square" />
              </Link>

              <Link
                to="/modding/WORKSHOP_SPEC"
                className="stamped-tab"
              >
                <span>MODDING &amp; WORKSHOP</span>
                <PS2Button btn="circle" />
              </Link>
            </div>
          </div>

        </div>
      </div>

      {/* Category Filter Tabs */}
      <div style={{ marginBottom: '22px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px', flexWrap: 'wrap', gap: '10px' }}>
          <div>
            <h2 style={{ margin: 0, fontSize: '1.25rem', color: '#f8fafc', letterSpacing: '0.5px' }}>
              KNOWLEDGE DOMAINS &amp; TECHNICAL SPECIFICATIONS
            </h2>
            <span style={{ fontSize: '0.8rem', color: '#94a3b8' }}>
              Filter by engineering domain to inspect source-backed specifications, binary schemas, and verification contracts:
            </span>
          </div>

          <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
            <button
              onClick={() => setActiveCategory('all')}
              className={`stamped-tab ${activeCategory === 'all' ? 'stamped-tab--active' : ''}`}
            >
              ALL [8]
            </button>
            <button
              onClick={() => setActiveCategory('retail')}
              className={`stamped-tab ${activeCategory === 'retail' ? 'stamped-tab--active' : ''}`}
            >
              RETAIL &amp; DECOMP
            </button>
            <button
              onClick={() => setActiveCategory('engine')}
              className={`stamped-tab ${activeCategory === 'engine' ? 'stamped-tab--active' : ''}`}
            >
              ENGINE &amp; ONLINE
            </button>
            <button
              onClick={() => setActiveCategory('remaster')}
              className={`stamped-tab ${activeCategory === 'remaster' ? 'stamped-tab--active' : ''}`}
            >
              PBR REMASTER
            </button>
            <button
              onClick={() => setActiveCategory('modding')}
              className={`stamped-tab ${activeCategory === 'modding' ? 'stamped-tab--active' : ''}`}
            >
              MODDING &amp; EDITOR
            </button>
          </div>
        </div>

        {/* 8 Domain Cards */}
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))',
          gap: '16px',
        }}>
          {filteredSubsystems.map((sub, i) => (
            <Link
              key={i}
              to={sub.link}
              style={{
                textDecoration: 'none',
                display: 'block',
              }}
            >
              <div
                className="ps2-panel ps2-panel-riveted"
                style={{
                  height: '100%',
                  display: 'flex',
                  flexDirection: 'column',
                  padding: '16px 18px',
                  transition: 'all 0.15s ease',
                  cursor: 'pointer',
                }}
                onMouseEnter={(e) => {
                  e.currentTarget.style.borderColor = 'var(--ps2-game-yellow)';
                  e.currentTarget.style.transform = 'translateY(-2px)';
                  e.currentTarget.style.boxShadow = '0 6px 20px rgba(0, 0, 0, 0.8), 0 0 10px rgba(255, 208, 0, 0.2)';
                }}
                onMouseLeave={(e) => {
                  e.currentTarget.style.borderColor = 'var(--ps2-border-light)';
                  e.currentTarget.style.transform = 'translateY(0)';
                  e.currentTarget.style.boxShadow = '0 4px 16px rgba(0, 0, 0, 0.7)';
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                  <span style={{
                    fontFamily: "'JetBrains Mono', monospace",
                    fontSize: '0.7rem',
                    color: '#94a3b8',
                  }}>
                    {sub.platform}
                  </span>
                  <span style={{
                    fontFamily: "'JetBrains Mono', monospace",
                    fontSize: '0.68rem',
                    fontWeight: 700,
                    color: 'var(--ps2-game-yellow)',
                    background: 'rgba(255, 208, 0, 0.1)',
                    padding: '2px 7px',
                    borderRadius: '3px',
                    border: '1px solid rgba(255, 208, 0, 0.3)',
                  }}>
                    {sub.badge}
                  </span>
                </div>

                <h3 style={{
                  fontSize: '1.05rem',
                  color: '#ffffff',
                  margin: '0 0 8px',
                  fontFamily: "'Russo One', sans-serif",
                  letterSpacing: '0.3px',
                }}>
                  {sub.title}
                </h3>

                <p style={{
                  fontSize: '0.84rem',
                  color: '#94a3b8',
                  lineHeight: '1.5',
                  margin: '0 0 14px',
                  flex: 1,
                }}>
                  {sub.desc}
                </p>

                <div style={{
                  background: '#090c12',
                  border: '1px solid #1a202c',
                  borderRadius: '4px',
                  padding: '8px 10px',
                  marginBottom: '12px',
                }}>
                  {sub.stats.map((st, idx) => (
                    <StatMeter key={idx} label={st.label} value={st.val} />
                  ))}
                </div>

                <div style={{
                  paddingTop: '8px',
                  borderTop: '1px solid #1e2430',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  fontSize: '0.78rem',
                  color: '#94a3b8',
                  fontFamily: "'JetBrains Mono', monospace",
                }}>
                  <span>Open Reference</span>
                  <span style={{ color: 'var(--ps2-game-yellow)', fontWeight: 'bold' }}>→</span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>

      {/* Machine & Context7 / LLM Retrieval Section */}
      <div className="ps2-panel" style={{
        marginTop: '32px',
        padding: '22px 24px',
      }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px', flexWrap: 'wrap', gap: '8px' }}>
          <strong style={{ fontSize: '0.92rem', color: '#f8fafc', fontFamily: "'Russo One', sans-serif", letterSpacing: '0.5px' }}>
            STRUCTURED RETRIEVAL FOR CONTEXT7 MCP, MODDERS &amp; LLMS
          </strong>
          <span style={{ fontSize: '0.75rem', color: '#64748b', fontFamily: "'JetBrains Mono', monospace" }}>
            MACHINE-READABLE CORPUS
          </span>
        </div>

        <p style={{ fontSize: '0.86rem', color: '#94a3b8', margin: '0 0 14px' }}>
          Query 36 indexed technical documents, 13,890 lifted functions, 356 symbols, 431 HLE hooks, ~134 tools/services, and all 3,961 retail material classifications directly via JSON or raw Markdown:
        </p>

        <div style={{
          display: 'flex',
          flexWrap: 'wrap',
          gap: '10px',
          marginBottom: '14px',
        }}>
          <a
            href={useBaseUrl('/knowledge-index.json')}
            target="_blank"
            rel="noopener noreferrer"
            className="stamped-tab"
            style={{ color: '#60a5fa' }}
          >
            knowledge-index.json
          </a>
          <a
            href={useBaseUrl('/asset-remaster-manifest.json')}
            target="_blank"
            rel="noopener noreferrer"
            className="stamped-tab"
            style={{ color: '#c084fc' }}
          >
            asset-remaster-manifest.json
          </a>
          <a
            href={useBaseUrl('/llms.txt')}
            target="_blank"
            rel="noopener noreferrer"
            className="stamped-tab"
            style={{ color: '#facc15' }}
          >
            llms.txt
          </a>
          <a
            href={useBaseUrl('/llms-full.txt')}
            target="_blank"
            rel="noopener noreferrer"
            className="stamped-tab"
            style={{ color: '#4ade80' }}
          >
            llms-full.txt
          </a>
        </div>

        <div style={{
          background: '#06080c',
          border: '1px solid #1a202c',
          padding: '10px 14px',
          borderRadius: '4px',
          fontFamily: "'JetBrains Mono', monospace",
          fontSize: '0.78rem',
          color: '#cbd5e1',
        }}>
          <code>jq '.entries[] | select(.domain == "remaster" or .domain == "decomp") | &#123;id, source_branch, raw_url&#125;' knowledge-index.json</code>
        </div>
      </div>

    </div>
  );
}
