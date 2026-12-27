import React, { useEffect, useMemo, useState } from 'react';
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

const TRACK_LABELS = {
  '01-start-here': '1. Start Here',
  '02-guides': '2. How-To Guides',
  '03-systems': '3. Engine Systems',
  '04-formats': '4. Formats',
  '05-reference': '5. Reference',
};

export default function TdeodHub() {
  const [activeCategory, setActiveCategory] = useState('all');
  const [query, setQuery] = useState('');
  const [indexEntries, setIndexEntries] = useState([]);
  const indexUrl = useBaseUrl('/knowledge-index.json');

  useEffect(() => {
    let alive = true;
    fetch(indexUrl)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => {
        if (alive && data && Array.isArray(data.entries)) {
          setIndexEntries(data.entries);
        }
      })
      .catch(() => {});
    return () => {
      alive = false;
    };
  }, [indexUrl]);

  const searchResults = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return [];
    const tokens = q.split(/\s+/).filter(Boolean);
    return indexEntries
      .map((entry) => {
        const hay = [
          entry.title,
          entry.description,
          entry.id,
          entry.source_path,
          ...(entry.headings || []),
          ...(entry.tags || []),
        ]
          .join(' ')
          .toLowerCase();
        if (!tokens.every((t) => hay.includes(t))) return null;
        let score = 0;
        if (entry.title.toLowerCase().includes(q)) score += 6;
        if ((entry.headings || []).some((h) => h.toLowerCase().includes(q))) score += 4;
        if (entry.id.toLowerCase().includes(q)) score += 3;
        return { entry, score };
      })
      .filter(Boolean)
      .sort((a, b) => b.score - a.score)
      .slice(0, 10)
      .map((x) => x.entry);
  }, [query, indexEntries]);

  const tracks = [
    {
      title: '1. Start Here & Routing Map',
      platform: 'ORIENTATION (4 PAGES)',
      badge: 'START HERE',
      desc: 'Project overview, end-to-end architecture walkthrough, goal-based Documentation Map ("What do you want to do?"), and Quick-Start Build.',
      link: '/start-here/01-project-overview',
      category: 'start',
      stats: [
        { label: 'Onboarding', val: 5 },
        { label: 'Routing', val: 5 },
      ],
    },
    {
      title: '2. Decomp, MCP QA & Modding Guides',
      platform: 'HOW-TO RECIPES (6 PAGES)',
      badge: 'COPY-PASTEABLE',
      desc: 'Step-by-step cookbooks: EOD_DIFF=1 decompilation, eod --mcp QA, .eodmod publishing, Blender 4.2+, NASCAR ISO conversion, and Oracle/Supabase hosting.',
      link: '/guides/01-decompiling-with-eod-diff',
      category: 'guides',
      stats: [
        { label: 'Workflows', val: 5 },
        { label: 'Snippets', val: 5 },
      ],
    },
    {
      title: 'NASCAR ISO -> EOD & Hosting Stack',
      platform: 'CONVERSION + CLOUD',
      badge: 'FREE INFRA',
      desc: 'Physical NASCAR ISO -> 0TSR v6 -> .eodmod pipeline, GitHub Releases/Pages 3-tier mirrors, Sydney Oracle UDP Relay, and Supabase Crash/Stats.',
      link: '/guides/05-nascar-iso-to-eod-pipeline',
      category: 'guides',
      stats: [
        { label: 'NASCAR 32+', val: 5 },
        { label: 'Infra Map', val: 5 },
      ],
    },
    {
      title: 'PS2 GS/VU -> Plume -> PBR Manual',
      platform: 'RENDERING (MAIN + PBR)',
      badge: 'HDR / BC7 / GRASS',
      desc: 'How scene_tap + dma_batch_ref bypass VIF/VU1 into Native Plume Classic (main) and RenderPassTag HDR/CSM/3D Grass/BC7 (pbr-layer2a).',
      link: '/systems/02-rendering-ps2-to-plume',
      category: 'systems',
      stats: [
        { label: 'Plume Core', val: 5 },
        { label: 'PBR Branch', val: 5 },
      ],
    },
    {
      title: 'Cars, Tracks, Physics & Modes',
      platform: 'SIMULATION & 128 CARS',
      badge: 'BONE.MVL / AI',
      desc: 'All 37 vehicles, Bone.mvl denting, 128-car slots, 14+ tracks, GRAF/SCOL/CustomMapCollision, Battle bots, Mutator party modes & 30 Dares.',
      link: '/systems/04-vehicles-physics-and-damage',
      category: 'systems',
      stats: [
        { label: 'Vehicles', val: 5 },
        { label: 'World/AI', val: 5 },
      ],
    },
    {
      title: 'Online, Joint Play & Streaming',
      platform: 'WIRE v28 / v3 / 0x60+',
      badge: 'MODS + SKINS',
      desc: 'UDP opcodes, NAT punch/Relay, 2P split-screen Joint Play, hybrid GitHub/P2P mod streaming, QOI-style online skin streaming, and Opus voice.',
      link: '/systems/07-online-joint-play-and-streaming',
      category: 'systems',
      stats: [
        { label: 'Joint Play', val: 5 },
        { label: 'Streaming', val: 5 },
      ],
    },
    {
      title: 'Proprietary Binary Format Specs',
      platform: '8 DEDICATED SPECS',
      badge: 'BYTE-ACCURATE',
      desc: '0TSR v2/v6, EODCOOK v9 (29 SoA sections), MODL/VIF/Bone.mvl, GRAF/SCOL/ILIN, TEX/EODHTX2 BC7, VALT rules, SPU2 audio, .eodmod & .eodsave.',
      link: '/formats/01-0tsr-archives',
      category: 'formats',
      stats: [
        { label: 'Hex Layout', val: 5 },
        { label: 'C++ Readers', val: 5 },
      ],
    },
    {
      title: 'Annotated Codebase & Data Reference',
      platform: 'ZERO-DRIFT AUTO INDEX',
      badge: 'EVERY FILE',
      desc: 'Every single file in src/, runtime/, and tools/ annotated with purpose & symbols, plus CMake/ctests, 356 symbols, 431 hooks, 13,890 funcs & 3,961 atlas.',
      link: '/reference/01-src-file-directory',
      category: 'reference',
      stats: [
        { label: 'File Index', val: 5 },
        { label: 'Atlas/MCP', val: 5 },
      ],
    },
  ];

  const filtered = activeCategory === 'all'
    ? tracks
    : tracks.filter((s) => s.category === activeCategory);

  return (
    <div className="eod-hub">
      <div className="eod-topbar">
        <div className="eod-topbar__left">
          <span className="eod-topbar__badge">EOD DEV DOCS</span>
          <span className="eod-topbar__text">
            Test Drive: Eve of Destruction • Game Engine, Formats, Modding &amp; Context7 MCP Wiki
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
              5-TRACK GAME ENGINEERING MANUAL • HUMANS + CONTEXT7 MCP
            </div>

            <h1 className="eod-hero__title">
              <span style={{ fontFamily: "'Russo One', sans-serif" }}>Test Drive:</span>
              <span className="spray-graffiti">EVE OF DESTRUCTION</span>
            </h1>

            <p className="eod-hero__desc">
              Complete developer &amp; modder documentation for <strong>eod-recomp</strong> (<code>main</code>), <strong>eod-recomp-shadows</strong> (<code>pbr-layer2a</code>), and <strong>eod-mods</strong>.
              Organized in logical progression—from <em>Start Here</em> and step-by-step <em>How-To Guides</em> through <em>Engine Systems</em>, byte-level <em>Proprietary Formats</em>, and an annotated <em>File-by-File Codebase Reference</em>.
            </p>

            <div className="eod-actions">
              <Link to="/start-here/01-project-overview" className="stamped-tab stamped-tab--primary">
                <span>START HERE</span>
                <PS2Button btn="cross" />
              </Link>

              <Link to="/start-here/03-documentation-map" className="stamped-tab stamped-tab--yellow">
                <span>FIND MY TASK</span>
                <PS2Button btn="triangle" />
              </Link>

              <Link to="/formats/01-0tsr-archives" className="stamped-tab">
                <span>BINARY FORMATS</span>
                <PS2Button btn="square" />
              </Link>

              <Link to="/reference/01-src-file-directory" className="stamped-tab">
                <span>FILE INDEX</span>
                <PS2Button btn="circle" />
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Instant Client-Side Search Bar */}
      <div className="ps2-panel" style={{ marginBottom: '24px', padding: '16px 18px' }}>
        <label
          htmlFor="eod-wiki-search"
          style={{
            display: 'block',
            fontSize: '0.84rem',
            fontWeight: 700,
            color: 'var(--eod-heading)',
            marginBottom: '8px',
          }}
        >
          Quick Jump — Search pages, formats, opcodes, or files (e.g. <code>0TSR</code>, <code>NASCAR</code>, <code>Oracle</code>, <code>Supabase</code>, <code>Bone.mvl</code>, <code>Joint Play</code>, <code>EODHTX2</code>)
        </label>
        <input
          id="eod-wiki-search"
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Type a format, subsystem, service, tool, or filename..."
          style={{
            width: '100%',
            padding: '10px 14px',
            borderRadius: '6px',
            border: '1px solid var(--eod-border-light)',
            background: 'var(--eod-bg-slot)',
            color: 'var(--eod-heading)',
            fontSize: '0.95rem',
            outline: 'none',
          }}
        />
        {query.trim() && (
          <div style={{ marginTop: '12px', display: 'flex', flexDirection: 'column', gap: '8px' }}>
            {searchResults.length === 0 ? (
              <div style={{ fontSize: '0.88rem', color: 'var(--eod-text-muted)' }}>
                No matching pages. Try searching in{' '}
                <Link to="/reference/01-src-file-directory">src/ File Directory</Link>,{' '}
                <Link to="/reference/03-tools-and-services-directory">Tools Directory</Link>, or{' '}
                <Link to="/reference/05-decomp-modules-and-symbols">Symbols &amp; HLE</Link>.
              </div>
            ) : (
              searchResults.map((entry) => (
                <Link
                  key={entry.id}
                  to={`/${entry.id}`}
                  style={{
                    display: 'block',
                    padding: '10px 12px',
                    borderRadius: '5px',
                    border: '1px solid var(--eod-border)',
                    background: 'var(--eod-bg-surface)',
                    textDecoration: 'none',
                  }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', gap: '8px', flexWrap: 'wrap', marginBottom: '3px' }}>
                    <strong style={{ color: 'var(--eod-heading)', fontSize: '0.94rem' }}>{entry.title}</strong>
                    <span className="eod-card__badge">{TRACK_LABELS[entry.track] || entry.track}</span>
                  </div>
                  <div style={{ fontSize: '0.84rem', color: 'var(--eod-text-secondary)' }}>{entry.description}</div>
                </Link>
              ))
            )}
          </div>
        )}
      </div>

      {/* Track Filter & Cards */}
      <div style={{ marginBottom: '22px' }}>
        <div className="eod-section-header">
          <div>
            <h2 style={{ margin: '0 0 4px', fontSize: '1.25rem' }}>
              Documentation Tracks (Logical Progression)
            </h2>
            <span style={{ fontSize: '0.88rem', color: 'var(--eod-text-muted)' }}>
              Start at Track 1 for orientation, or jump straight to a How-To Guide, Engine Manual, Format Spec, or File Directory:
            </span>
          </div>

          <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
            {[
              ['all', 'All [8]'],
              ['start', 'Start Here'],
              ['guides', 'Guides'],
              ['systems', 'Systems'],
              ['formats', 'Formats'],
              ['reference', 'Reference'],
            ].map(([key, label]) => (
              <button
                key={key}
                type="button"
                onClick={() => setActiveCategory(key)}
                className={`stamped-tab ${activeCategory === key ? 'stamped-tab--active' : ''}`}
              >
                {label}
              </button>
            ))}
          </div>
        </div>

        <div className="eod-grid">
          {filtered.map((sub, i) => (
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
                  <span>Open Track</span>
                  <span style={{ color: 'var(--eod-accent)', fontWeight: 'bold' }}>→</span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>

      {/* Machine & Context7 Retrieval Panel */}
      <div className="ps2-panel" style={{ marginTop: '28px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px', flexWrap: 'wrap', gap: '8px' }}>
          <strong style={{ fontSize: '0.96rem', color: 'var(--eod-heading)' }}>
            Machine &amp; Context7 MCP Retrieval Endpoints
          </strong>
          <span style={{ fontSize: '0.78rem', color: 'var(--eod-text-muted)', fontFamily: 'var(--ifm-font-family-monospace)' }}>
            SCHEMA v3 • CONTEXT7 READY
          </span>
        </div>

        <p style={{ fontSize: '0.92rem', color: 'var(--eod-text-secondary)', margin: '0 0 14px', lineHeight: '1.6' }}>
          Configured with <code>context7.json</code> for clean heading-level snippet ranking, plus direct JSON &amp; raw Markdown endpoints for automated agents:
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
          <code>jq '.entries[] | select(.track == "04-formats") | &#123;id, title, raw_url&#125;' knowledge-index.json</code>
        </div>
      </div>
    </div>
  );
}
