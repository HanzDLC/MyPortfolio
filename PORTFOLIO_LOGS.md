# Portfolio Change Logs

Chronological record of portfolio updates. Newest entries on top. Append a new entry every time portfolio content is modified.

Format:
```
## YYYY-MM-DD — Short title
- What changed (files + summary)
- Why (motivation / user intent)
- Commit hash (if committed)
```

---

## 2026-12-29 — Added ERP workspace to homepage work
- Added the ERP & AI Proposal Workspace to the homepage Selected Works list using its existing proposal-tool image.

## 2026-12-29 — Added The Way imagery to homepage work
- Added The Way Church to the homepage Selected Works list so its project image appears on the homepage as well as the Projects page.

## 2026-12-29 — Refined church and flooring ERP project details
- Linked the The Way Church project to its live website at thewaychurch.ph.
- Folded the generic ERP card into the existing confidential AI Proposal Workspace card and documented its current workflow, workspace controls, work types, export formats, and handoff features.

## 2026-12-29 — Added The Way Church and US flooring ERP work
- Added portfolio copy for The Way Church's website and ongoing church dashboard build.
- Added portfolio, CV, résumé, and knowledge-base copy for the ERP created for a US flooring company.

## 2026-05-25 — Landing page showreel (Remotion 30s video)
- New `remotion-landing/` Remotion project (React + TypeScript) renders a 30s 1920×1080 showreel → [static/Videos/portfolio-showreel.mp4](static/Videos/portfolio-showreel.mp4) + poster [static/images/showreel-poster.jpg](static/images/showreel-poster.jpg).
- Wired into [templates/index.html](templates/index.html) as a new `<section class="showreel">` between the Hero and the tool marquee (`autoplay muted loop playsinline`). CSS `.showreel__frame` / `.showreel__video` added in [static/styles.css](static/styles.css) (16:9 glass frame + glow, mirrors `.hero-v3__photo-wrap`).
- Video mirrors the site design: Kameron font, `#08090d` bg, `#4361ee→#a584ff→#f5b14a` gradient, drifting blobs + grain. 5 scenes: name intro → role/title → project montage (ARIA, Hermes, DriveXP, OpenClaw in browser frames) → tech-stack marquee + stat counters (20+, 6, 4+, 30+) → portrait CTA. Silent (autoplay-muted, per user).
- Branch: `feature` (fast-forwarded from stale `6e00f93` to main `b8ad757` first, so the diff is video-only). NOT pushed — local preview per user request.
- Commit: pending.

## 2026-05-20 — About page: guitar photo + editorial pull-quote redesign
- Files: [templates/about.html](templates/about.html), [static/styles.css](static/styles.css), [templates/base.html](templates/base.html), new `static/images/About/guitar.jpg`.
- "Beyond Tech" section (section 5) was a plain centered pull-quote with no image. Rebuilt it as a two-column editorial layout: `guitar.jpg` on the left in a styled photo card (rounded 18px, bordered, 4/5 ratio, shadow, hover lift + slight rotate, reused `.about-v3__photo-tag` pill = "Guitarist · Multiple contest wins"), quote + byline on the right, left-aligned with the oversized quote mark.
- No `data-parallax` on the new media (about.html doesn't load redesign-fx.js anyway) — avoids the hero-style transform/overlap risk.
- Mobile (`@media ≤768px`): stacks single-column, photo centered max-width 360px, text/eyebrow re-centered, quote mark re-centered. 480px inherits.
- Cache-buster `v=2.7` → `v=2.8`.
- Commit: pending.

## 2026-05-20 — Mobile: kill hero photo parallax that covered the text
- Files: [static/styles.css](static/styles.css), [templates/base.html](templates/base.html).
- Playwright confirmed `.hero-v3__visual` had `transform: matrix(1,0,0,1,0,-563.2)` — the JS scroll-parallax (`redesign-fx.js` reading `data-parallax="0.08"`) translating the photo UP ~563px so it overlapped `.hero-v3__content` at every scroll position on the stacked mobile layout (equal z-index:5, photo later in DOM → painted over the text).
- Fix (CSS-only, no JS change): in `@media (max-width:768px)` set `.hero-v3__visual / [data-parallax] / .hero-v3__photo-wrap(.is-floating) { transform:none !important; animation:none !important; }` (CSS `!important` overrides the JS inline transform). Hardened stacking: content `z-index:6`, visual `z-index:1`. Photo now stays in normal flow below the text.
- Cache-buster `v=2.6` → `v=2.7`. Desktop parallax untouched.
- Commit: pending.

## 2026-05-20 — Mobile: stop sticky header covering content + icon resolution
- Files: [static/styles.css](static/styles.css), [tools_data.py](tools_data.py), [templates/base.html](templates/base.html).
- **Scroll-covering fix:** Playwright `elementsFromPoint` confirmed the sticky `.site-header` (z-index 1000, 66px, bg rgba(8,9,13,0.92) + blur(20px) backdrop) overlays content (hero photo + sections below) as you scroll on mobile. Added `header,.site-header,.site-header.is-scrolled { position: static !important; }` inside the existing `@media (max-width:768px)` block — header scrolls away with the page on phones; desktop sticky nav untouched. CSS-only, no JS/markup change.
- **FastAPI icon:** root cause was the generic `if "api" in name_lower` branch matching "fastapi" first (substring) → moved a `fastapi` check above it; removed the dead duplicate. Now `cdn.simpleicons.org/fastapi/009688`, verified rendering live.
- **Codex icon:** simpleicons removed the `openai` slug; lobehub's openai.svg is a `currentColor`/`1em` glyph (invisible in `<img>`). Switched to the ChatGPT blossom Wikimedia SVG already proven rendering on the site (Codex is an OpenAI product). 
- Cache-buster `v=2.5` → `v=2.6`.
- Approach (answer to "refactor mobile without touching desktop/logic"): all changes are CSS overrides scoped to `@media (max-width:768/480px)` appended at end of styles.css; no HTML/JS edits; verified on the live Vercel deploy via Playwright DOM measurement.
- Commit: pending.

## 2026-05-20 — Fix FastAPI icon + wrap long tool names
- Files: [tools_data.py](tools_data.py), [static/styles.css](static/styles.css), [templates/base.html](templates/base.html).
- FastAPI showcase icon was broken in-browser (devicon jsdelivr SVG not rendering). Swapped to `https://cdn.simpleicons.org/fastapi/009688` (Simple Icons — reliable single-path SVG for `<img>` embedding).
- `.tool-logo-name` was truncating long names ("Hermes Su…") via `white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:90px`. Changed to `white-space:normal; overflow-wrap/word-break:break-word; max-width:100%` so names wrap to multiple lines under the icon. Mobile override `max-width:72px` → `100%`. Both duplicate rule instances updated.
- Cache-buster `v=2.4` → `v=2.5`.
- Commit: pending.

## 2026-05-19 — Mobile responsive overhaul (v3 sections) + content updates
- Files: [static/styles.css](static/styles.css), [templates/base.html](templates/base.html), [projects_data.py](projects_data.py), [tools_data.py](tools_data.py), [PORTFOLIO_KB.md](PORTFOLIO_KB.md).
- **Mobile fix:** the v3 editorial sections (hero-v3, marquee, Selected Works, projects-hero-v3, project cards, certifications sticky-scroll, about-v3) had NO mobile breakpoint. Root cause: `.hero-v3` is a fixed grid `minmax(0,560px) minmax(0,414px)` with `gap:250px`, so on a 375px phone the content block was ~563px and clipped on both sides (Playwright-measured: `.hero-v3__content` left:-94 right:469 at vw 375). Appended a consolidated `@media (max-width:768px)` + `@media (max-width:480px)` block at the END of styles.css (wins equal-specificity cascade over old @media blocks). Built via 3 parallel selector-lane agents (hero / works+marquee+sections / projects+about+certs) returning CSS text; orchestrator assembled + wrote once (no file conflicts).
- Hero now single-column (text over photo), display heading clamps down to ~28–40px, meta row wraps then stacks, buttons full-width on ≤480px, chip cluster hidden, drift blobs shrunk. Works grid → 1 col. Certs sticky-scroll neutralized into a native swipe carousel on mobile (kills the 300vh horizontal-overflow risk). Project cards → full width. About-v3 fully single-column.
- Cache-buster bumped `styles.css?v=2.3` → `?v=2.4` so the new CSS isn't served stale.
- **School MIS status:** changed from "Ongoing MVP / Ongoing Development" to "Completed / Delivered" in projects_data.py (title, card/modal descriptions, impact chips) and PORTFOLIO_KB.md — user confirmed the school system is finished, not an ongoing MVP.
- **Tools showcase:** added FastAPI (icon mapping already existed) and Codex (new OpenAI-mark icon branch) to `get_all_tools_with_icons()`; added Codex + FastAPI to the KB Tools & Platforms list.
- Verification: pushed first, then Playwright-checks the live deployed site at 375px (per the verify-after-deploy workflow).
- Commit: pending.

## 2026-05-16 — Synced full certifications list into resume + CV
- Files: [templates/resume_document.html](templates/resume_document.html), [templates/cv_document.html](templates/cv_document.html).
- Resume Certifications was showing only 4 (with mismatched names). Now lists all 7: the 6 canonical portfolio certs from `get_certifications()` (Google AI Essentials, Data Science Essentials, Python Essentials 1, Apply AI: Analyze Customer Reviews, Intro to Cyber Security, DevOps Basics) + CSE Professional Passer (2024).
- CV "Certifications and Eligibility" was missing Python Essentials 1 — added it (Cisco Networking Academy style to match the others). CV now also has the full set.
- Why: User noted the resume only showed 4 certs when the portfolio (index.html via `get_certifications()`) has 6–7. Synced both docs to the canonical list.
- Note: +3 cert lines on the resume (~42px) — must re-verify one-page Letter fit on the live deploy with Playwright.
- Commit: pending.

## 2026-05-16 — Resume ATS pass: ≥10pt fonts, linear contact, comma skills (Letter + A4 verified)
- Files: [static/styles.css](static/styles.css) (resume `@media print` block), [templates/resume_document.html](templates/resume_document.html).
- **Fonts raised to ATS-safe minimums** (all ≥10pt): body/bullets/details/dates/institution 10pt (was 9–9.8pt), edu job-title h4 10.5pt, section titles 12.5pt, name 17pt. No text below the 10pt ATS/readability floor anymore.
- **Contact block de-risked for ATS:** `.cv-contact-grid` changed from CSS grid → `display:flex; flex-wrap:wrap` so parsers read Address/Phone/Email/Portfolio in DOM/source order (multi-column grid was the real ATS risk, not point size).
- **Skills separators:** `&middot;` (·) → commas in both `.cv-skills-inline` lines — commas are the most universally ATS-parseable skill separator. Skills were already inline `<p>` text (not columns/table), so structurally fine; this is the max-compatibility refinement.
- **Spacing tightened to keep one page:** bigger fonts overflowed Letter by 141px (Playwright-measured 1120px). Tightened line-heights (~1.18–1.25) and section/entry margins (no font reduction) → recompacted to **907px**, fits Letter (979px limit) AND A4 (1045px limit) with headroom.
- **Playwright-verified end to end:** natural 907px; fits Letter + A4; flex-fill distributes evenly on both (Letter gaps ~2–3px, A4 ~8–9px). Single resume works for US (Letter) and UK/EU (A4) applications.
- Why: User asked to follow ATS font-size standards, fix the structural ATS killers (contact grid, separators), and keep it applicable to both Letter and A4 for US + UK applications.
- Commit: pending.

## 2026-05-16 — Print: resume flex-fills the full page on any size (Playwright-verified)
- File: [static/styles.css](static/styles.css) — resume-scoped `@media print` `.cv-paper` rule.
- Made the resume print container `display:flex; flex-direction:column; min-height:100vh; justify-content:space-between` so sections distribute to fill the full page height instead of clustering at the top with a big bottom gap. `.cv-paper > *` set to `flex:0 0 auto` so sections keep natural size and only the gaps absorb leftover space.
- Playwright-tested against the deployed site with print compaction simulated: compacted resume = exactly 979px (one Letter page) → fills Letter perfectly; on Legal (1267px) the inter-section gaps grow evenly from ~5px to ~36px and content spreads from ending at 947px → 1101px (even distribution instead of one ~320px bottom void); A4 distributes similarly.
- Combined with the earlier `@page size: auto` change, the resume now fills Letter/A4/Legal cleanly with evenly distributed spacing.
- Why: User wanted the resume to maximize/fill the page on any standard size, not leave dead space — verified with Playwright per their request.
- Commit: pending.

## 2026-05-16 — Print: make CV/resume adapt to any standard paper size
- File: [static/styles.css](static/styles.css) — `@media print` `@page` rule.
- Changed `@page { size: letter }` → `@page { size: auto }` so the printed CV/resume adapts to whatever standard paper size the user selects (Letter, Legal, A4) instead of forcing Letter and leaving dead space when the dialog is set to Legal.
- `.cv-paper` already uses `width: 100%` + `height: auto` + `min-height: auto`, so content flows naturally on any page size. Only the one `@page` rule existed in the whole stylesheet — no other hardcoded sizes.
- Why: User repeatedly hit the Legal-vs-Letter print mismatch (resume didn't fill the page when the dialog defaulted to Legal). `size: auto` removes the forced-Letter conflict so it's flexible to any standard size.
- Commit: pending.

## 2026-05-13 — Resume restructure: stronger bullets + reordered sections
- Files: [templates/resume_document.html](templates/resume_document.html), [templates/cv_document.html](templates/cv_document.html), [static/styles.css](static/styles.css).
- **Resume section reorder:** new order is Header → Professional Summary → Relevant Experience (moved up, was after Core Skills) → Certifications (vertical bullets, moved up from bottom) → Education → Core Skills (horizontal inline, moved to bottom).
- **Skills layout:** Technical + Professional Skills now render as two inline pipe-separated rows (`<p class="cv-skills-inline">`) at the bottom of the resume instead of a two-column bulleted grid at the top.
- **Certifications layout:** Now a vertical bulleted list (4 items, one per line) instead of a single inline pipe-separated row.
- **Bullets strengthened** in both resume and CV:
  - Removed duplicate "Product Specialist / Hoversight" entry — user clarified Hoversight work and School System MVP Project are the same engagement. Kept the "Prompt Engineer / QA Tester / n8n Automation Specialist" title and retained "January 2026 - Present" date from the Hoversight entry.
  - OpenClaw bullet rewritten with action verb + outcome: "Architected and deployed an autonomous workflow orchestration system that handles task automation and real-time monitoring without manual oversight."
  - ARIA bullet leads with stronger verb ("Led development of…"); DriveXP bullet now includes 9 database models alongside the 16-page admin dashboard.
  - Freelance Thesis bullets rewritten to lead with action verbs (Cleaned and analyzed / Prepared and organized / Translated) and added outcome ("helped the client successfully defend their research").
- **CSS:** added `.cv-skills-inline` rule for the new horizontal skills band (10pt body text, bold label, middot separators).
- Why: user audit revealed weak bullets (e.g., "Creating and managing systems.", "Automations.", "Prompt engineering."), duplicate experience entry, and wanted a less skills-heavy top of resume. Reorganized so the first thing recruiters see after Professional Summary is real work, not a skills list.

## 2026-05-06 — Hero meta strip on one line
- Files: [static/styles.css](static/styles.css) (`.hero-v3__meta` flex-wrap → nowrap, gap 24px, `width: max-content`; `.hero-v3__meta-item` `white-space: nowrap` + `flex: 0 0 auto`), [templates/base.html](templates/base.html) (cache buster `v=2.2` → `v=2.3`).
- Why: user wanted Currently / Based in / Building / Reach me on a single row instead of wrapping "Reach me · GitHub · LinkedIn" onto its own line. Meta row now extends into the 160px hero gap (which has clear space) so all four items fit horizontally.
- Commit: pending.

---

## 2026-05-06 — Hero gap bumped 130px → 160px
- Files: [static/styles.css](static/styles.css) (`.hero-v3` gap), [templates/base.html](templates/base.html) (cache buster `v=2.1` → `v=2.2`).
- Why: user wanted a little more breathing room between the hero text column and the photo card.
- Commit: pending.

---

## 2026-05-06 — Editorial redesign 2026 (homepage, projects, about) + parallel agent workflow
- Files: [static/styles.css](static/styles.css) (~+1000 lines new "REDESIGN 2026" block), [static/js/redesign-fx.js](static/js/redesign-fx.js) (new), [templates/index.html](templates/index.html), [templates/projects.html](templates/projects.html), [templates/about.html](templates/about.html), [templates/base.html](templates/base.html), [app.py](app.py), [tools_data.py](tools_data.py).
- New homepage hero (`.hero-v3`): centered text+photo cluster, oversized Kameron serif title with multi-color gradient italic on "AI Systems Architect", live "Available for new work — 2026" pill with pulse dot, meta strip (Currently / Based in / Building / Reach me), refined CTA buttons (`.btn-arrow` filled + `.btn-ghost` outline). Photo card with status badge + 3D tilt (mouse-tracked) + scroll parallax. Drift gradient blobs spanning full viewport.
- Marquee tool/stack band: 15 tools (Next.js, React, TypeScript, Flask, Python, Prisma, Tailwind, n8n, Claude Code, Hermes, Docker, Supabase, MongoDB, ChatGPT, Gemini) with proper logos via `get_tool_info()`. Hermes uses `hermes-banner.png` rendered with auto-width up to 72px so banner-style logos display correctly alongside square ones.
- Selected Works (homepage): pivoted from text-row list to 6-col image-card grid — 1 hero card spanning full width, 4 cards in 2x2 below. Card hover: gradient-masked border, corner bracket, image scale, arrow rotation. Centered section header.
- Projects page hero (`.projects-hero-v3`): centered "All projects." display, scoped padding so the first category sits 24px below (was 220px gap from old `.section-shell` margin).
- Project cards (`.project-card`): per-card `--card-accent` driving gradient borders + corner bracket; tech tags converted to mono-uppercase outline labels; arrow-slide micro-interactions; respects `prefers-reduced-motion`.
- Certifications: full-bleed sticky-scroll section restored (had been broken by `.section-shell` wrapper); cert-item image now fills the full card with `object-fit: contain` + 24px white padding so no certificate is letterboxed; info moved to bottom gradient overlay. New skip-up / skip-down buttons (`.cert-skip-controls`) pinned top-right of the sticky-wrapper so users can jump past the 300vh sticky scroll.
- About page (`.about-v3`): full rewrite — 6 sections (hero intro with photo + status badge, count-up stat strip, auto-scrolling chip marquee, numbered spotlight cards with hover gradient sweep, italic pull-quote for the guitar story, closing CTA). Drift gradient breaks out to full viewport via 100vw centered absolute. Stat numbers count up via IntersectionObserver in `redesign-fx.js`.
- Typography unification: Kameron serif for everything that's prose or heading; mono stack ONLY for tiny uppercase labels/eyebrows/meta. CV/resume (`.cv-*` selectors) intentionally untouched — formal Times New Roman preserved.
- Section headers: editorial `.section-eyebrow` (mono uppercase) + `.section-display` (oversized Kameron with italic-accent last word) used across homepage, about, projects.
- New JS layer ([static/js/redesign-fx.js](static/js/redesign-fx.js)): scroll-progress bar, header is-scrolled state, hero photo parallax, hero photo 3D tilt, hero spotlight (mouse-tracked CSS vars), hero photo float class hook, project card 3D tilt, stat count-up. Respects `prefers-reduced-motion` throughout.
- Backend additions: `/api/projects` and `/api/projects/featured` JSON endpoints with CORS for cross-origin tooling. SEO/Open Graph/Twitter Card meta tags added to `base.html` (17 new tags + canonical link + lang=en). `FEATURED_WORK_IDS` tuple in `app.py` driving the homepage Selected Works (ARIA, Hermes, DriveXP, School MIS, OpenClaw).
- Bug fixes from auditors: malformed footer email-icon SVG path (`L2V6` → `L2 6`); `#contact` href → `#contact-modal`; legacy scattered cube background (`#background-container`) hidden globally (clashed with editorial design); `<video alt>` → `<video aria-label>` on projects.html.
- Audits delivered (read-only auditor agents): a11y punch list (top issues: duplicate h1 from header brand, hero photo alt duplicates name, contact modal missing `aria-modal`, `<div role=link>` project cards) and performance punch list (`myimage.jpg` 1MB unopt, `cube.gif` 1MB × 8 instances, ~600 lines of dead pre-v3 CSS, `hero-effects.js` 100% dead on the new hero, no woff2 for Kameron, 5,892-line monolithic CSS render-blocking). These remain as a follow-up backlog.
- Workflow: this session pioneered a parallel-agent delegation pattern — 4 write-agents on disjoint files (redesign-fx.js / styles.css scoped selectors / projects.html / base.html) running concurrently with no merge conflicts, plus 2 read-only auditors in parallel. Pattern: lane-by-file or lane-by-selector-prefix to guarantee no overlap. Multiple iterations of the parallel-agent setup were used through the session.
- Why: User wanted a "designer-grade" portfolio inspired by Alex Chen-style editorial references (clean serif typography, big titles, photo-led hero), but with the existing dark color scheme preserved. Iterated heavily on hero spacing per real-time visual feedback. User also explicitly asked for parallel sub-agents to move faster.


- Files: [templates/index.html](templates/index.html), [app.py](app.py).
- Restored hero section (with `myimage.jpg`, hero pill, hero-title, hero-subtext, hero-actions, social-links, hero-bg-blobs, hero-spotlight) + certifications sticky-scroll + tools showcase grid + image zoom modal — exact markup from commit `c7ae82b` (the April 15 baseline).
- Substituted the old `<div class="card">` Skills section with the new Skills v2 markup (icon + accent + tools chip row + proficiency dots).
- Kept the "What I can do for you" Services section as-is.
- Hero "Contact Me" button now opens the contact modal via `data-contact-trigger` (was previously a dead `#` link).
- `app.py /index` now passes `skills`, `services`, `certifications`, `showcase_tools` (was only passing `about_content` after the earlier cleanup).
- Re-enabled `js/hero-effects.js` (referenced by the hero animations).
- Why: User said the April 15 landing was more beautiful than the current one and wanted it back, but with the new Skills design preserved.

## 2026-05-06 — Let's Talk contact form (Flask + Gmail SMTP)
- Files: [app.py](app.py), [requirements.txt](requirements.txt), [templates/base.html](templates/base.html), [static/js/contact-modal.js](static/js/contact-modal.js), [static/styles.css](static/styles.css), [.env.example](.env.example).
- New `/contact` POST route: validates subject/message, builds an `EmailMessage`, sends via `smtplib.SMTP_SSL('smtp.gmail.com', 465)` using `GMAIL_USER` + `GMAIL_APP_PASSWORD` from env. Returns JSON `{ok: true}` or descriptive error.
- "Let's Talk" nav button now opens a dark-themed modal (matches the screenshot's TO/SUBJECT/MESSAGE structure) with TO pre-filled to `hdlcruz03@gmail.com`. ESC/backdrop/Cancel close it; Send Email POSTs JSON to `/contact` and shows inline status (info/success/error).
- Required env vars (must be set in Vercel dashboard for production): `GMAIL_USER`, `GMAIL_APP_PASSWORD` (Gmail app password — needs 2FA on the Google account first; generate at https://myaccount.google.com/apppasswords). Locally, drop them in `.env` (gitignored). `python-dotenv` added to requirements for local loading.
- Why: User chose Gmail SMTP (option 2 from a 3-option pitch covering Web3Forms / SMTP / mailto). Wanted form submissions to land directly in Hanz's Gmail inbox.

## 2026-05-06 — Renamed CarBnb → DriveXP across portfolio
- Files: [projects_data.py](projects_data.py), [PORTFOLIO_KB.md](PORTFOLIO_KB.md), [CLAUDE.md](CLAUDE.md), [vectordb.py](vectordb.py), [templates/cv_document.html](templates/cv_document.html), [templates/resume_document.html](templates/resume_document.html), folder rename `static/images/CarBnb/` → `static/images/DriveXP/`, plus memory entry `user_profile.md`.
- Updated project title, modal id (`carbnb-modal` → `drivexp-modal`), category id (`carbnb` → `drivexp`), image paths, and gallery alt text. Updated CV/resume professional summary and experience bullets. Memory note keeps "(formerly CarBnb)" tag for continuity.
- The GitHub repo at internz2026-sys/CarBNB still uses the old name; this rebrand is portfolio-side only until the repo is renamed.
- Why: User rebranded the project from CarBnb to DriveXP and replaced the landing image.
- Note: historical log entry from 2026-03-29 still says "ARIA, CarBnb, OpenClaw & Hermes" — left intact as a record of what was true at that time.

## 2026-05-06 — Skills section creative redesign (v2)
- Files: [index_data.py](index_data.py), [app.py](app.py), [templates/index.html](templates/index.html), [static/styles.css](static/styles.css).
- Re-added Skills section to homepage (was removed in earlier uncommitted index.html cleanup) with three visual upgrades: per-card icon + accent color, hover-reveal tool chips, and proficiency dots + years badge.
- `index_data.py`: each skill now carries `icon` (lucide-style key), `accent` (hex), `tools` (array), `proficiency` (1–5), `years` (string). Renamed "n8n Workflow Automation" → "Automation & Agentic AI" to cover n8n + OpenClaw + Hermes SuperAgent.
- `app.py`: imported `get_skills`, passed to `index.html`.
- `templates/index.html`: new `<section class="skills-v2-section">` with inline SVG icon switch by `skill.icon`.
- `static/styles.css`: added ~210 lines for `.skill-card-v2` system — uses CSS `color-mix()` with the per-card `--skill-accent` so accents drive icon background, border, dots, and chip hover color.
- Mobile: tool chips always show (no hover available); single-column grid below 720px.
- Why: User asked to make the Skills tab more creative; greenlit options 1+2+3 from a 3-option pitch.

## 2026-05-06 — Added Claude Code + Hermes SuperAgent to tools showcase
- Files: [tools_data.py](tools_data.py), [PORTFOLIO_KB.md](PORTFOLIO_KB.md).
- `tools_data.py`: added a `claude code` branch (lobehub claude-color icon) before the generic `claude` fallback so "Claude Code" matches first; also gave the generic `claude` branch a real icon. Added a `hermes` branch using `/static/images/Hermes/hermes1.png`. Appended `"Claude Code"` and `"Hermes SuperAgent"` to the showcase list.
- `PORTFOLIO_KB.md`: added Hermes SuperAgent and Claude Code to the Tools & Platforms list.
- Why: User asked to surface his actual daily AI dev tools (Claude Code, Hermes) in the homepage tools grid.

## 2026-05-06 — SessionStart hook auto-loads PORTFOLIO_KB + recent logs
- Files: [.claude/settings.json](.claude/settings.json), [.claude/hooks/load-portfolio-context.ps1](.claude/hooks/load-portfolio-context.ps1).
- Added a SessionStart hook (PowerShell) that emits `hookSpecificOutput.additionalContext` containing the full PORTFOLIO_KB.md and the 5 most recent PORTFOLIO_LOGS.md entries, so each new Portfolio Agent session opens with the latest KB+logs already in context.
- Pipe-tested: script produced ~11.7K chars of valid JSON; settings.json validated against schema.
- Note: if Claude Code doesn't pick the hook up live, open `/hooks` once or restart the CLI — the settings watcher only re-reads `.claude/` if the file existed at session start.

## 2026-04-23 — Added Hostinger to skills KB
- File: [PORTFOLIO_KB.md](PORTFOLIO_KB.md).
- Added Hostinger under DevOps skills and to Tools & Platforms list alongside Vercel.
- Why: User confirmed Hostinger is part of his deployment/hosting toolkit; including it in KB so future applications and portfolio updates pick it up automatically.

## 2026-04-15 — Resume print v3 (readable sizing + balanced margins)
- File: [static/styles.css](static/styles.css).
- v2 was too aggressive (8.8pt lists looked cramped) and margins were asymmetric (0.35in top / 0.25in bottom / 10mm sides).
- Balanced `@page margin` to uniform `0.4in 0.5in` and bumped resume fonts: base 9.5→10pt, lists 8.8→9.5pt, name 14→15pt, section titles 11.5→12.5pt. Kept the `page-break-inside: auto` override from v2.
- Note: User's print dialog was set to Legal paper. Must select **Letter** to match `@page size: letter`.

## 2026-04-15 — Resume print fit v2 (override page-break-inside)
- File: [static/styles.css](static/styles.css).
- First pass (font/margin shrink) didn't fully fix 2-page issue: Education section was getting pushed to page 2 by `page-break-inside: avoid` on `.cv-edu-entry` even though content had room.
- Added resume-scoped override setting `page-break-inside: auto` on `.cv-edu-entry`, `.cv-skills-grid`, `.cv-section`, `.cv-header`. Also trimmed `.cv-section` margin 3px→2px and `.cv-edu-entry` margin 3px→2px, padding 2px→1px.
- Why: User confirmed PDF download still spilled to 2 pages. Goal: force single-page resume.
- Note for user: In Chrome print dialog, set **Margins: Minimum or None** if it still spills — `@page` rules can be overridden by browser "Default" margins.

## 2026-04-15 — Resume print compaction (force 1-page fit)
- File: [static/styles.css](static/styles.css) — `@media print` block.
- Shrank `@page` margins (0.6in/5mm → 0.35in/0.25in) and tightened resume-scoped overrides: base font 10.5pt → 9.5pt, line-height 1.35 → 1.22, section/entry margins halved, list `padding/margin` zeroed, skills grid padding reduced.
- Why: User reported resume downloading as 2 pages (Education + Certifications overflowed). Goal: fit on one letter page.
- CV print styles untouched (still tuned for 2-page fit); smaller `@page` margins only give CV more room, won't push it past 2 pages.
- Not committed yet — verify print preview before commit.

## 2026-04-15 — Initialized Portfolio Agent memory system + Vercel deploy unblock
- Created [CLAUDE.md](CLAUDE.md), [PORTFOLIO_LOGS.md](PORTFOLIO_LOGS.md), and seeded `memory/` with user, project, feedback, and reference memories. Opening handshake: "I am your Portfolio Agent. What do we need to update?"
- Vercel deploy was blocked with "commit author does not have contributing access" / "Hobby teams do not support collaboration." Root cause: earlier commits were authored with `internz.2026@gmail.com` (maps to a different GitHub account, `internz2026-sys`). Fixed by:
  1. Set local `git config user.email` to `144861507+HanzDLC@users.noreply.github.com` (HanzDLC's GitHub noreply — required because "Keep my email addresses private" is ON under github.com/settings/emails).
  2. Rebased last 2 commits with `--reset-author` to rewrite author.
  3. Force-pushed `main`.
- Also made the repo public to remove the Hobby-plan private-repo collaboration restriction.
- Commits on `main`: `dc68d19` (Hermes + ARIA-6) and `2623dfd` (Portfolio Agent instructions + logs), both authored by `HanzDLC <144861507+HanzDLC@users.noreply.github.com>`.
- If Vercel still blocks after this, root cause shifts to Vercel project ownership (project was imported under a non-HanzDLC Vercel account) — fix = delete and re-import under the HanzDLC Vercel login.

## 2026-03-29 — Added Hermes AI Agent + updated ARIA to 6 agents
- Files: [projects_data.py](projects_data.py), [templates/cv_document.html](templates/cv_document.html), [templates/resume_document.html](templates/resume_document.html), new `static/images/Hermes/` (banner, sessions, workspace, hermes1).
- ARIA: card/modal descriptions updated from "5 AI marketing agents" to "6 AI marketing agents" (added Media Agent); added Paperclip overhaul (~3x faster CEO chat), sub-agent delegation watcher, structured email drafting, self-healing Claude CLI. Workflow steps 5→6, features 6→10, impact metrics updated to "6 Agents / ~3x Faster / Self-Healing".
- Hermes: new project entry (agentic-ai-hermes category) covering migration from OpenClaw, persistent memory, cron automations, multi-platform messaging (Telegram/Discord/Slack), Hermes WebUI.
- CV + resume: professional summary and experience bullets updated; experience section title now "ARIA, CarBnb, OpenClaw & Hermes Agentic AI Projects".
- Why: Keep portfolio/CV/resume accurate after Hermes deployment and ARIA Paperclip overhaul.
- Commit: `29d53f6` — "feat: Add Hermes AI agent project and update ARIA to 6 agents" (merged to `main`).

## 2026-03-26 — CV print compaction (2-page fit)
- Commits: `c497af2` (CV print compaction), `cda5ae0` (letter page size), `27ef6a9` (consolidate CV to 2 pages), `17100d4` (resume single-page print), `daf11bf` (remove vector DB deps from prod requirements).
- Why: Ensure CV prints on exactly 2 pages and resume on 1 page (letter size).
