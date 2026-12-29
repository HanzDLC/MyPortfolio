
def get_projects():
    return [
        {
            "category": "Web Development / MVP Creation",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="14" rx="2"/><path d="M8 20h8"/><path d="M12 18v2"/><path d="M8 10l-2 2 2 2"/><path d="M16 10l2 2-2 2"/></svg>""",
            "projects": [
                {
                    "id": "the-way-church-website-modal",
                    "category_id": "the-way-church",
                    "title": "The Way Church Website & Dashboard",
                    "card_description": "Created The Way Church's public website for visitors in Iloilo City and am building its church dashboard for ongoing digital operations.",
                    "tags": ["Next.js", "React", "TypeScript", "Web Development", "Dashboard"],
                    "has_modal": False,
                    "placeholder_icon": """<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\"><path d=\"M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5z\"/><path d=\"M4 5.5v16\"/><path d=\"M8 7h8M8 11h8M8 15h5\"/></svg>""",
                },
                {
                    "id": "us-flooring-erp-modal",
                    "category_id": "us-flooring-erp",
                    "title": "ERP System — US Flooring Company",
                    "card_description": "Created an enterprise resource planning (ERP) system for a US flooring company, bringing internal workflows and business operations into one connected platform.",
                    "tags": ["ERP", "Business Systems"],
                    "has_modal": False,
                    "placeholder_icon": """<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\"><rect x=\"3\" y=\"4\" width=\"18\" height=\"16\" rx=\"2\"/><path d=\"M3 9h18M8 4v16M8 13h4M14 13h4M8 17h4M14 17h4\"/></svg>""",
                },
                {
                    "id": "mvp-school-mis-modal",
                    "category_id": "mvp-school-mis",
                    "title": "School MIS & ECR System (Completed)",
                    "card_description": "Completed web-based school MIS centralizing accounting transparency, audit trails, DepEd-aligned ECR grading, and core school setup workflows in one integrated system.",
                    "modal_description": "Completed and delivered school MIS platform covering accounting transparency, audit trail support, DepEd-aligned ECR grading, and administrative setup modules (school, subjects, teachers, and grading configs). Disclaimer: all screenshots use test data in a testing environment (not production).",
                    "tags": ["Base44", "ChatGPT", "n8n", "MongoDB", "MIS", "MVP"],
                    "image": "images/MVP Project/MVP_Dashboard.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/MVP Project/MVP_Dashboard.png", "alt": "MVP MIS Dashboard (Test Data)"},
                        {"path": "images/MVP Project/MVP_ECR.png", "alt": "Electronic Class Record (ECR) Module (Test Data)"},
                        {"path": "images/MVP Project/MVP_Accounting1.png", "alt": "Accounting Module View 1 (Test Data)"},
                        {"path": "images/MVP Project/MVP_Accounting2.png", "alt": "Accounting Module View 2 (Test Data)"}
                    ],
                    "problem": """<p>The school process relied on manual and fragmented workflows, which caused delays, missing records, and inconsistent tracking. Key pain points included:</p><ul><li>Manual tracking of accounting trails and audit trails</li><li>Manual grade processing</li><li>Slow system-wide operational processes</li><li>Missing data and incomplete audit visibility</li></ul><p><strong>Disclaimer:</strong> All data shown in the screenshots are test data in a testing environment and are not production data.</p>""",
                    "tools": ["ChatGPT", "Base44", "n8n Workflow Automation", "MongoDB", "Prompt Engineering"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Problem Mapping:</strong> Identified manual bottlenecks in accounting/audit tracking, grading workflows, and school administrative setup processes."},
                        {"number": 2, "text": "<strong>MVP Planning & Prompt Engineering:</strong> Prompt-engineered the system behavior and module requirements to accelerate MVP creation and iteration in Base44."},
                        {"number": 3, "text": "<strong>Core MIS Module Setup:</strong> Built foundational school setup, subject setup, teacher setup, and grading configuration modules for integrated data flow."},
                        {"number": 4, "text": "<strong>ECR Integration:</strong> Created an Electronic Class Record (ECR) grading system using the same DepEd formula and format so grading workflows stay integrated in one system."},
                        {"number": 5, "text": "<strong>Process Support & Transparency:</strong> Implemented accounting process handling focused on improving transparency and supporting audit trail visibility."},
                        {"number": 6, "text": "<strong>Automation Support:</strong> Used n8n workflows to support related process automation and operational efficiency during MVP development/testing."}
                    ],
                    "features_title": "Modules and Implementations",
                    "features": [
                        {"title": "Accounting Transparency", "text": "Implemented MIS workflows to support accounting transparency and process handling within the school system."},
                        {"title": "Electronic Class Record (ECR)", "text": "Built an integrated grading system module with DepEd-aligned formula and format for centralized grade processing."},
                        {"title": "Grading Configurations", "text": "Created grading setup/configuration options to standardize grading logic across the system."},
                        {"title": "School Setup", "text": "Configured foundational school settings to support system-wide initialization and integration."},
                        {"title": "Subject Setup", "text": "Implemented subject configuration modules for organized academic structure and grading linkage."},
                        {"title": "Teacher Setup", "text": "Created teacher setup/management modules for assignment and grading workflow integration."},
                        {"title": "Prompt-Engineered MVP Build", "text": "Used prompt engineering to accelerate system design, feature iteration, and module implementation during development."}
                    ],
                    "impact": [
                        {"value": "Completed", "label": "Project Status", "icon_type": "check"},
                        {"value": "Integrated", "label": "MIS + ECR Workflow", "icon_type": "trend"},
                        {"value": "Delivered", "label": "Outcome", "icon_type": "time"}
                    ]
                },
                {
                    "id": "drivexp-modal",
                    "category_id": "drivexp",
                    "title": "DriveXP — Car Rental Platform",
                    "card_description": "Full-stack car rental app prototype with admin dashboard, booking management, owner verification, and Kanban-style availability scheduling — built with Next.js 16, Prisma 7, and PostgreSQL.",
                    "modal_description": "A full-stack car rental platform prototype featuring an admin workspace for managing car listings, bookings, owners, and customers. Built with Next.js 16 (Turbopack), React 19, Prisma 7 ORM, PostgreSQL, and Tailwind CSS 4 with a custom Material Design-inspired design system.",
                    "tags": ["Next.js", "React", "TypeScript", "Prisma", "PostgreSQL", "Tailwind CSS", "Docker", "Supabase"],
                    "image": "images/DriveXP/landing.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/DriveXP/landing.png", "alt": "DriveXP Landing Page — Rent a car or become a host"}
                    ],
                    "problem": """<p>Car rental businesses often rely on fragmented tools — spreadsheets for bookings, manual owner verification, and no centralized system for availability and accounting. Key pain points included:</p><ul><li>No centralized platform for managing car listings, bookings, and owner payouts</li><li>Manual availability tracking leading to double-bookings</li><li>Lack of transparency in accounting and commission calculations</li><li>No structured verification workflow for onboarding car owners</li></ul>""",
                    "tools": ["Next.js", "React", "TypeScript", "Prisma", "PostgreSQL", "Tailwind CSS", "Docker", "Supabase"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Architecture Design:</strong> Designed a full-stack app with Next.js 16 App Router, Prisma 7 ORM with PostgreSQL, and a custom Material Design-inspired design system (\"The Curated Engine\")."},
                        {"number": 2, "text": "<strong>Database Modeling:</strong> Built 9 interconnected Prisma models covering Users, Owners, CarListings, Bookings, Customers, Availability Rules/Exceptions, Accounting Entries, and Owner Payouts."},
                        {"number": 3, "text": "<strong>Admin Dashboard:</strong> Created 16 admin pages including dashboard with KPIs, owner management with verification flow, car listing CRUD, booking tracking, customer profiles, and accounting reports."},
                        {"number": 4, "text": "<strong>Public Interface:</strong> Built landing page with vehicle showcase, listing detail pages, and booking initiation flow for end-user customers."},
                        {"number": 5, "text": "<strong>Containerization:</strong> Configured multi-stage Docker builds and docker-compose with PostgreSQL for portable local development and deployment."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Admin Workspace", "text": "16 admin pages covering dashboard, owners, listings, bookings, customers, accounting, availability, calendar, reports, and settings."},
                        {"title": "Owner Verification Flow", "text": "Structured onboarding workflow for car owners with status tracking (Pending → Verified → Active)."},
                        {"title": "Booking Management", "text": "Full booking lifecycle with reference numbers, date ranges, pricing breakdowns, and payment status tracking."},
                        {"title": "Availability Engine", "text": "Weekly availability rules and date-specific exceptions with calendar visualization for scheduling management."},
                        {"title": "Accounting & Payouts", "text": "Financial tracking for booking amounts, platform commission, and owner payout management."},
                        {"title": "Custom Design System", "text": "Material Design-inspired tokens with primary (#003d9b), surface hierarchy, Manrope/Inter typography, and tonal layering."}
                    ],
                    "impact": [
                        {"value": "Prototype", "label": "Project Status", "icon_type": "check"},
                        {"value": "16 Pages", "label": "Admin Dashboard", "icon_type": "trend"},
                        {"value": "9 Models", "label": "Database Schema", "icon_type": "time"}
                    ]
                },
                {
                    "id": "ai-proposal-builder-modal",
                    "category_id": "ai-proposal-builder",
                    "title": "AI Proposal Builder — Confidential Client",
                    "card_description": "AI proposal tool that auto-fills project info from pasted lead notes, computes an audit-grade estimate, and auto-drafts the proposal. Now a full workspace: multiple floor systems per job, exact bid pricing, bulk-discount and county remodel tax, one consistent price across every screen and file, automatic Dropbox filing, and a customer-portal handoff. Built for a US commercial flooring client under NDA.",
                    "modal_description": "A full-stack AI tool that replaces manual proposal creation: a lead intake form where Claude auto-fills project fields from pasted email or call notes, a live-editable estimate, and a reactive proposal preview — every screen and generated file showing one consistent price. It handles multiple floor systems per job, exact bid pricing from the estimator's own numbers, bulk discounts and Kansas county remodel tax, and user-added extra materials. Finished files auto-file to the team Dropbox, and a proposal can be sent to the customer portal for online approval. The estimate screen was optimized from ~15s to ~2s. Now sits in a workspace with Projects, Pipeline, History, and Admin. Built under NDA for a US commercial flooring client.",
                    "tags": ["Next.js", "FastAPI", "Claude AI", "Python", "Docker", "Tailwind CSS", "React"],
                    "image": "images/AI-Proposal-Tool/01-intake.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-Proposal-Tool/01-intake.png", "alt": "Lead Intake — project info form with AI Autofill from pasted email/call notes"},
                        {"path": "images/AI-Proposal-Tool/05-done-review.png", "alt": "Summary — project, scope, and lump-sum total ready to generate the estimate and proposal"}
                    ],
                    "problem": """<p>Creating proposals manually required experienced staff, took significant time per job, and produced inconsistent outputs. Key pain points included:</p><ul><li>Unstructured intake interviews missed key project details</li><li>Estimate computation required manual formula management in Excel</li><li>Proposal documents were drafted separately, so edits to the estimate fell out of sync with the proposal</li><li>No single tool covered the full intake-to-proposal workflow</li></ul>""",
                    "tools": ["Next.js 14", "Tailwind CSS", "FastAPI", "Python 3.11", "Claude Sonnet 4.6", "openpyxl", "python-docx", "Docker"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Lead Intake:</strong> A structured intake form captures project info. Paste raw email or call notes and Claude auto-fills the project fields — no manual data entry required."},
                        {"number": 2, "text": "<strong>AI Field Inference:</strong> Claude reads the lead notes and infers structured values (scope, square footage, work type, contact), pre-filling the estimate."},
                        {"number": 3, "text": "<strong>Estimate Review:</strong> All values are editable inline in a spreadsheet view. Totals recompute live. Estimate downloads as a formatted .xlsx file."},
                        {"number": 4, "text": "<strong>Proposal Drafting:</strong> Claude auto-drafts the proposal document from the estimate values. A split-layout preview updates reactively as any field is edited."},
                        {"number": 5, "text": "<strong>Export:</strong> Final estimate (.xlsx) and proposal (.docx) download directly from the browser with one click."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "AI Autofill from Lead Notes", "text": "Paste a raw email or call notes and Claude infers and fills the structured project fields — scope, square footage, work type, and contact — eliminating manual intake entry."},
                        {"title": "Live Estimate Computation", "text": "Inline-editable spreadsheet with totals that recompute in real time, mirroring the Excel formula chain in Python."},
                        {"title": "Reactive Proposal Drafting", "text": "Proposal document updates live as estimate values change — no copy-paste or manual re-entry required."},
                        {"title": "Multiple Floor Systems + Exact Pricing", "text": "Prices several floor systems in one job from the estimator's own numbers, with bulk discounts, county remodel tax, and user-added extra materials — one consistent price across every screen and file."},
                        {"title": "Auto Dropbox Filing + Portal Handoff", "text": "Finished .xlsx and .docx files auto-file to the team Dropbox, and a proposal can be sent to the customer portal for online approval."},
                        {"title": "Human-in-the-Loop by Design", "text": "Final pricing, scope narrative, and exclusion review stay with the human. The estimate screen was optimized from ~15s to ~2s."}
                    ],
                    "impact": [
                        {"value": "Exact Bid", "label": "Multi-System Pricing", "icon_type": "check"},
                        {"value": "Auto-Filed", "label": "Dropbox + Portal", "icon_type": "trend"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "time"}
                    ]
                },
                {
                    "id": "ai-systems-roadmap-modal",
                    "category_id": "ai-systems-roadmap",
                    "title": "AI Systems Showcase & Roadmap — Confidential Client",
                    "card_description": "Login-gated internal command center presenting the whole AI system portfolio as a 'virtual office' of business divisions (Operations, Finance, Sales & Marketing, Admin & IT). Tracks five live systems plus a planned-work roadmap, with per-system SOPs and developer docs, roles, and notifications. Built for a US commercial flooring client under NDA.",
                    "modal_description": "A login-gated systems command center and knowledge base for the AI systems built for a commercial flooring client. The home view is a 'virtual office' — business divisions (Operations, Finance, Sales & Marketing, Admin & IT) each holding their live systems and planned sub-processes with status (Live / In Progress / Planned). It tracks five shipped systems (Proposal Tool, News Feed, Assess, Customer Portal, and the showcase itself), carries per-system SOPs and developer documentation, and adds role-based access, notifications, project notes, and drag-to-move planning. Standalone Docker container behind Nginx on a VPS.",
                    "tags": ["FastAPI", "React", "TypeScript", "PostgreSQL", "Docker", "Nginx", "Roles", "Notifications"],
                    "image": "images/AI-Systems-Roadmap/roadmap-office.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-Systems-Roadmap/roadmap-office.png", "alt": "The virtual office — business divisions each holding their live systems and planned work with status filters"}
                    ],
                    "problem": """<p>As multiple AI systems were built for the client, there was no centralized place for stakeholders, staff, and developers to understand how each system worked. Key needs:</p><ul><li>Non-technical staff needed plain-language SOPs for each tool</li><li>Developers needed architecture, DevOps, and security documentation per system</li><li>Stakeholders needed a visual overview of the AI roadmap and implementation progress</li><li>All content needed to be login-gated and not publicly accessible</li></ul>""",
                    "tools": ["FastAPI", "React", "TypeScript", "Vite", "Tailwind CSS", "PostgreSQL", "Docker", "Nginx", "Let's Encrypt"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Auth Gate:</strong> JWT-based login system — only authorized users can access the roadmap and documentation."},
                        {"number": 2, "text": "<strong>Roadmap Visualization:</strong> Each AI system is presented as a flooring install process — layers reveal as the user scrolls, making progress visually intuitive for non-technical stakeholders."},
                        {"number": 3, "text": "<strong>Per-System SOPs:</strong> Plain-language how-to guides covering day-to-day use of each AI tool for staff."},
                        {"number": 4, "text": "<strong>Developer Documentation:</strong> Full architecture, DevOps, and security docs for each system — written for technical maintainers."},
                        {"number": 5, "text": "<strong>Deployment:</strong> Single Docker container behind Nginx with Let's Encrypt SSL on a VPS subdomain."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Login-Gated Access", "text": "JWT-based authentication restricts access to authorized stakeholders, staff, and developers only."},
                        {"title": "Thematic Roadmap Visualization", "text": "Roadmaps styled as the flooring install process — layers reveal layer-by-layer as you scroll through each system."},
                        {"title": "Dual Documentation", "text": "Each system includes SOPs for non-technical staff and full technical docs (architecture, DevOps, security) for developers."},
                        {"title": "Self-Contained Deployment", "text": "Single Docker container with Postgres, served behind Nginx with Let's Encrypt on a VPS subdomain."}
                    ],
                    "impact": [
                        {"value": "Login-Gated", "label": "Internal Access", "icon_type": "check"},
                        {"value": "SOPs + Dev Docs", "label": "Per System", "icon_type": "trend"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "time"}
                    ]
                },
                {
                    "id": "ai-news-feed-modal",
                    "category_id": "ai-news-feed",
                    "title": "AI Construction Opportunity Radar — Confidential Client",
                    "card_description": "Daily AI pipeline that monitors news, permits, and filings — clustering them into deduplicated project records enriched with location, stage, and contractor hierarchy — then emails a digest so a commercial flooring team can identify leads before bid invites go out.",
                    "modal_description": "A standalone AI-powered lead intelligence system built under NDA for a commercial flooring client. The system ingests RSS feeds and HTML sources daily, uses Claude to extract construction project signals, clusters them into deduplicated project-level records enriched with build stage and team hierarchy (GC, Developer, Owner), filters by radius from the client's base, and emails a daily digest to subscribers.",
                    "tags": ["FastAPI", "React", "TypeScript", "Supabase", "Claude CLI", "Docker", "Nginx", "APScheduler", "Resend"],
                    "image": "images/AI-News-Feed/feed-projects.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-News-Feed/feed-projects.png", "alt": "Project feed — construction opportunities ranked by relevance with HOT score, radius filter, and stage"},
                        {"path": "images/AI-News-Feed/feed-pipeline.png", "alt": "Pipeline view — Watching and Pursuing projects with status tracking and notes"}
                    ],
                    "problem": """<p>Commercial flooring companies need to get in front of large construction projects before bid invites go out — but tracking news, permits, and filings manually is not viable. Key gaps:</p><ul><li>No centralized view of upcoming commercial construction projects in the target region</li><li>News articles and permit filings about the same project arrive from multiple sources, creating duplicates</li><li>No way to identify project stage, size, or the GC and developer without manual research per project</li><li>Relevant opportunities were being missed because discovery depended entirely on manual effort</li></ul>""",
                    "tools": ["FastAPI", "React", "Vite", "TypeScript", "Tailwind CSS", "Supabase (Postgres)", "Claude CLI", "APScheduler", "Resend", "httpx", "feedparser", "BeautifulSoup", "Docker", "Nginx", "certbot"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Source Ingestion:</strong> Daily job fetches RSS feeds and HTML pages from construction news and permit sources using httpx, feedparser, and BeautifulSoup."},
                        {"number": 2, "text": "<strong>Signal Extraction:</strong> Claude CLI processes each article to extract structured project signals — name, location, type, stage, value, and team contacts."},
                        {"number": 3, "text": "<strong>Deduplication and Clustering:</strong> Signals from multiple sources about the same project are clustered into a single deduplicated record and updated over time as new signals arrive."},
                        {"number": 4, "text": "<strong>Enrichment and Radius Filter:</strong> Each project is geocoded and filtered by distance from the client's base, with different radius rules by project type."},
                        {"number": 5, "text": "<strong>Daily Digest Email:</strong> In-radius projects are compiled into a digest and emailed to subscribers via Resend — one email per daily pipeline run."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Daily AI Pipeline", "text": "APScheduler triggers the full pipeline daily — ingest, extract, dedup, enrich, geocode, score, digest, email — without manual intervention."},
                        {"title": "Project-Level Deduplication", "text": "Multiple articles about the same construction project are clustered into one record and enriched over time as new signals arrive."},
                        {"title": "Team Hierarchy Enrichment", "text": "Each project record maps the team: General Contractor, Developer, and Owner — with confidence scoring on each contact."},
                        {"title": "Radius-Based Filtering", "text": "Projects are geocoded and filtered by distance from the client's base, with different radius rules per project type."},
                        {"title": "Daily Email Digest", "text": "In-radius projects are compiled and emailed to subscribers via Resend — keeping the team informed without logging in."},
                        {"title": "Demo Mode", "text": "System starts with sample fixture data when the database is unconfigured, making local development and demos frictionless."}
                    ],
                    "impact": [
                        {"value": "Daily", "label": "AI Pipeline", "icon_type": "time"},
                        {"value": "Automated", "label": "Lead Discovery", "icon_type": "check"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "trend"}
                    ]
                },
                {
                    "id": "ai-assess-modal",
                    "category_id": "ai-assess",
                    "title": "AI Hiring Assessment Platform — Confidential Client",
                    "card_description": "Behavioral + cognitive hiring assessment platform. Employers define a role's ideal behavioral range, send candidates one tokenized link, and review who actually fits — with per-candidate PDF reports. Built for a US commercial flooring client under NDA.",
                    "modal_description": "A standalone hiring-assessment platform with 100% original content mapped to the public DISC model (17 in-house archetypes). Employers set a Job Target behavioral band and cognitive minimum, candidates take a no-login behavioral adjective assessment plus a timed cognitive test, and a Candidates dashboard ranks Behavioral Fit, reference archetype, and cognitive fit. Deterministic, calibratable scoring engine with downloadable/emailable PDF reports. Built under NDA.",
                    "tags": ["FastAPI", "Next.js", "TypeScript", "PostgreSQL", "Docker", "DISC", "Scoring Engine"],
                    "image": "images/AI-Assess/assess-reference.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-Assess/assess-reference.png", "alt": "Archetype reference — 17 in-house archetypes mapped one-to-one to a public behavioral model"},
                        {"path": "images/AI-Assess/assess-target.png", "alt": "Job Target — set the ideal behavioral band on each DISC drive and compare candidates against it"}
                    ],
                    "problem": """<p>Hiring by gut feel produced inconsistent offshore hires. The client needed an objective, repeatable way to screen candidates on behavior and cognition without buying per-seat licenses of a commercial tool. Key needs:</p><ul><li>Define the behavioral profile a role actually needs, not a generic one</li><li>Assess candidates with no login friction and no account creation</li><li>Score behavioral fit and cognitive ability deterministically and defensibly</li><li>Give hiring managers a readable per-candidate report, not raw numbers</li></ul>""",
                    "tools": ["FastAPI", "Next.js 16", "TypeScript", "PostgreSQL", "Docker", "Supabase Auth", "Deterministic Scoring Engine"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Job Target:</strong> The employer sets an ideal behavioral band on each of four DISC drives plus a cognitive minimum for the role."},
                        {"number": 2, "text": "<strong>Tokenized Assessment:</strong> Candidates open one no-login link and complete a behavioral adjective assessment and a timed, auto-submitting cognitive test."},
                        {"number": 3, "text": "<strong>Deterministic Scoring:</strong> A calibratable engine maps responses to 17 in-house archetypes and computes Behavioral Fit and cognitive fit against the target."},
                        {"number": 4, "text": "<strong>Candidates Dashboard + Reports:</strong> Hiring managers review ranked fit, reference archetype, and a per-candidate PDF report they can download or email."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Role-Specific Behavioral Target", "text": "Employers set the ideal range on each DISC drive so fit is measured against the role, not a generic ideal."},
                        {"title": "No-Login Candidate Flow", "text": "Tokenized links let candidates assess with zero account creation; the timed cognitive test auto-submits."},
                        {"title": "Deterministic Scoring Engine", "text": "Calibratable, repeatable scoring maps responses to 17 original archetypes and computes behavioral and cognitive fit."},
                        {"title": "Per-Candidate PDF Reports", "text": "Readable reports (strengths, watch-outs, how to work with them) download or email straight from the dashboard."}
                    ],
                    "impact": [
                        {"value": "DISC-Mapped", "label": "17 Archetypes", "icon_type": "check"},
                        {"value": "No-Login", "label": "Candidate Flow", "icon_type": "trend"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "time"}
                    ]
                },
                {
                    "id": "ai-portal-modal",
                    "category_id": "ai-portal",
                    "title": "Customer Proposal Portal — Confidential Client",
                    "card_description": "Customer-facing portal that pairs with the proposal tool: an estimator sends a proposal, the portal mints a secure link, emails the customer, and lets them view the branded proposal, ask questions, and approve online — while staff track the pipeline. Built for a US commercial flooring client under NDA.",
                    "modal_description": "The customer-facing half of the proposal workflow plus a staff pipeline view. After the proposal tool generates a proposal, staff send it to the portal, which mints a secure link and emails the customer (Resend). Customers sign in with a 6-digit email code, view their branded proposal, ask questions, and approve online; staff track each deal from sent → deposit → scheduled. Runs as its own Docker service sharing a Supabase Postgres database with the proposal tool, linked server-to-server via a shared service token. Built under NDA.",
                    "tags": ["FastAPI", "JavaScript", "Supabase", "PostgreSQL", "Docker", "Nginx", "Resend"],
                    "image": "images/AI-Portal/portal-login.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-Portal/portal-login.png", "alt": "Customer sign-in — passwordless 6-digit email code to view the proposal it was sent to"}
                    ],
                    "problem": """<p>Proposals were emailed as attachments, so the client had no visibility into whether a customer opened, understood, or accepted a bid, and follow-up was manual. Key gaps:</p><ul><li>No secure, branded place for customers to view and approve a proposal</li><li>No online approval or deposit step — everything happened over email and phone</li><li>No pipeline view of which proposals were sent, viewed, or accepted</li><li>The proposal tool and the customer experience were disconnected</li></ul>""",
                    "tools": ["FastAPI", "JavaScript", "Supabase (Postgres)", "Docker", "Nginx", "Resend", "Email OTP"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Send to Portal:</strong> From the proposal tool, staff push a finished proposal to the portal, which mints a secure per-customer link and emails it via Resend."},
                        {"number": 2, "text": "<strong>Passwordless Sign-In:</strong> The customer signs in with a 6-digit email code (or Google) — no account setup — and sees only their own branded proposal."},
                        {"number": 3, "text": "<strong>Review + Approve:</strong> The customer reviews the proposal, asks questions, and approves online, moving the deal forward without back-and-forth email."},
                        {"number": 4, "text": "<strong>Pipeline Tracking:</strong> Staff track each proposal through sent → deposit → scheduled, with the portal and proposal tool sharing one database via a server-to-server token."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Passwordless Customer Access", "text": "6-digit email-code sign-in (or Google) — customers view their proposal with no account creation."},
                        {"title": "Online Review + Approval", "text": "Customers read the branded proposal, ask questions, and approve online instead of over email and phone."},
                        {"title": "Staff Pipeline View", "text": "Each deal is tracked from sent → deposit → scheduled so the team always knows where a proposal stands."},
                        {"title": "Paired with the Proposal Tool", "text": "A separate Docker service that shares one Supabase Postgres database with the proposal tool, linked by a shared service token."}
                    ],
                    "impact": [
                        {"value": "Passwordless", "label": "Customer Login", "icon_type": "check"},
                        {"value": "Online", "label": "Proposal Approval", "icon_type": "trend"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "time"}
                    ]
                },
                {
                    "id": "ai-profiles-modal",
                    "category_id": "ai-profiles",
                    "title": "Offshore Talent Portal — Confidential Client",
                    "card_description": "A candidate portal for a staffing firm: clients sign in, browse pre-assessed offshore accounting candidates, read standardized profiles, build a shortlist, and book interviews. Staff manage candidates through an intake form with auto-generated résumés. Built under NDA.",
                    "modal_description": "A two-sided talent portal. Clients sign in (approval-gated), browse pre-assessed accounting candidates, open standardized profiles, shortlist favorites, and book interviews via Calendly; each candidate links into the hiring-assessment platform. Staff manage the roster through an intake form and a standardized résumé generator. Role-based auth (admin/client) with new client sign-ups held pending until an admin approves. Built as a Dockerized Next.js + FastAPI app under NDA.",
                    "tags": ["Next.js", "Tailwind CSS", "Clerk", "FastAPI", "SQLAlchemy", "PostgreSQL", "Docker"],
                    "image": "images/AI-Profiles/profiles-grid.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/AI-Profiles/profiles-grid.png", "alt": "Candidate browse — pre-assessed talent cards with role, experience, and rate (candidate identities anonymized)"}
                    ],
                    "problem": """<p>Placing offshore accounting talent meant emailing inconsistent résumés and coordinating interviews by hand. The firm needed a self-serve portal where vetted clients could browse pre-assessed candidates and book calls. Key needs:</p><ul><li>A branded, access-controlled place for clients to review candidates</li><li>Standardized candidate profiles and résumés instead of ad-hoc documents</li><li>Shortlisting and interview booking without manual scheduling</li><li>Role-based access so only approved clients see the roster</li></ul>""",
                    "tools": ["Next.js 16", "Tailwind CSS 4", "Clerk", "FastAPI", "SQLAlchemy 2", "PostgreSQL", "Docker", "Calendly", "python-docx"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Role-Based Access:</strong> Clerk auth with admin and client roles; new client sign-ups land pending until an admin approves access to the roster."},
                        {"number": 2, "text": "<strong>Browse + Shortlist:</strong> Clients browse pre-assessed candidates, open standardized profiles, and build a shortlist of favorites."},
                        {"number": 3, "text": "<strong>Book Interviews:</strong> Clients book calls through Calendly; each candidate can link into the hiring-assessment platform for behavioral fit."},
                        {"number": 4, "text": "<strong>Staff Intake:</strong> Admins add candidates through an intake form and generate standardized résumé PDFs, keeping every profile consistent."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Approval-Gated Client Access", "text": "Clerk role-based auth — client sign-ups stay pending until an admin approves, so only vetted clients see candidates."},
                        {"title": "Standardized Profiles + Résumés", "text": "A résumé generator produces consistent candidate PDFs instead of ad-hoc documents."},
                        {"title": "Shortlist + Calendly Booking", "text": "Clients shortlist favorites and book interviews directly, with no manual scheduling."},
                        {"title": "Linked to Assessment", "text": "Each candidate can link into the hiring-assessment platform so clients see behavioral fit alongside the profile."}
                    ],
                    "impact": [
                        {"value": "Role-Based", "label": "Client Access", "icon_type": "check"},
                        {"value": "Self-Serve", "label": "Browse + Book", "icon_type": "trend"},
                        {"value": "NDA", "label": "Confidential Client", "icon_type": "time"}
                    ]
                }
            ]
        },
        {
            "category": "Agentic AI",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a4 4 0 0 1 4 4v1a2 2 0 0 1 2 2v1a4 4 0 0 1-1.17 2.83L12 18l-4.83-5.17A4 4 0 0 1 6 10V9a2 2 0 0 1 2-2V6a4 4 0 0 1 4-4z"/><circle cx="9" cy="9" r="1"/><circle cx="15" cy="9" r="1"/><path d="M8 22h8"/><path d="M12 18v4"/></svg>""",
            "projects": [
                {
                    "id": "openclaw-modal",
                    "category_id": "agentic-ai-openclaw",
                    "title": "OpenClaw Agentic AI",
                    "card_description": "Set up an OpenClaw AI Agent to autonomously manage, orchestrate, and monitor automation workflows — bringing agentic AI capabilities to workflow management.",
                    "modal_description": "Deployed an OpenClaw Agentic AI system to autonomously manage and orchestrate automation workflows. The agent handles workflow monitoring, execution decisions, and orchestration tasks that would otherwise require manual oversight.",
                    "tags": ["OpenClaw", "Agentic AI", "Ollama", "Workflow Management", "Automation"],
                    "image": "images/OpenClaw/OpenClaw1.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/OpenClaw/OpenClaw1.png", "alt": "OpenClaw Agentic AI Setup"},
                        {"path": "images/OpenClaw/OpenClaw2.png", "alt": "OpenClaw Agentic AI Workflow Management"}
                    ],
                    "problem": """<p>Managing multiple automation workflows required constant manual oversight and intervention. Key challenges included:</p><ul><li>Manually monitoring workflow execution status and health</li><li>Deciding when and how to trigger, retry, or adjust workflows</li><li>Coordinating between multiple automation pipelines</li><li>Lack of an intelligent layer that could autonomously manage workflows end-to-end</li></ul><p>An agentic AI solution was needed to act as an autonomous manager over the entire workflow ecosystem.</p>""",
                    "tools": ["OpenClaw", "Agentic AI", "Workflow Orchestration", "Automation Management"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Agent Setup:</strong> Configured the OpenClaw Agentic AI environment and connected it to existing automation workflows."},
                        {"number": 2, "text": "<strong>Workflow Integration:</strong> Linked the agent to manage and monitor active automation pipelines and their execution states."},
                        {"number": 3, "text": "<strong>Autonomous Management:</strong> The agent autonomously orchestrates workflow execution, handling decisions, retries, and pipeline coordination without manual intervention."}
                    ],
                    "features_title": "Key Capabilities",
                    "features": [
                        {"title": "Autonomous Orchestration", "text": "The AI agent manages workflow execution autonomously, reducing the need for manual monitoring and intervention."},
                        {"title": "Intelligent Decision Making", "text": "Uses agentic reasoning to make real-time decisions about workflow execution, retries, and error handling."},
                        {"title": "Centralized Management", "text": "Provides a single intelligent layer to oversee and coordinate multiple automation pipelines."}
                    ],
                    "impact": [
                        {"value": "Autonomous", "label": "Workflow Mgmt", "icon_type": "check"},
                        {"value": "Centralized", "label": "Orchestration", "icon_type": "trend"},
                        {"value": "24/7", "label": "Monitoring", "icon_type": "time"}
                    ]
                },
                {
                    "id": "hermes-modal",
                    "category_id": "agentic-ai-hermes",
                    "title": "Hermes AI Agent",
                    "card_description": "Deployed Hermes — Nous Research's self-improving AI agent — with all OpenClaw agents migrated over, adding persistent memory, cron-scheduled automations, a web UI, and cross-platform messaging gateway (Telegram, Discord, Slack).",
                    "modal_description": "Set up Hermes Agent by Nous Research as the next-generation home for my agentic workflows — migrating all existing OpenClaw agents via the built-in migration path. Hermes adds a self-improving learning loop, persistent cross-session memory, a built-in cron scheduler, a web UI (Hermes WebUI), and a single gateway that reaches the agent from Telegram, Discord, Slack, and more. Runs the same agents I had on OpenClaw, but smarter and more reachable.",
                    "tags": ["Hermes", "Nous Research", "Agentic AI", "Cron", "Messaging Gateway", "Subagents", "Python"],
                    "image": "images/Hermes/hermes-banner.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Hermes/hermes-banner.png", "alt": "Hermes Agent — Self-improving AI agent by Nous Research"},
                        {"path": "images/Hermes/hermes-sessions.png", "alt": "Hermes WebUI — Session projects, tags, and tool call cards"},
                        {"path": "images/Hermes/hermes-workspace.png", "alt": "Hermes WebUI — Workspace file browser with inline preview"}
                    ],
                    "problem": """<p>OpenClaw gave me autonomous workflow orchestration, but I wanted a platform that could persist knowledge across sessions, reach me off the laptop, and keep improving itself over time. Key limitations I hit:</p><ul><li>No persistent memory — agents re-learned my environment every session</li><li>No built-in messaging gateway — I couldn't reach my agents from Telegram, Discord, or Slack on the go</li><li>No native cron scheduler for unattended daily/weekly tasks</li><li>No skill self-improvement loop — reusable procedures weren't being captured or refined automatically</li></ul><p>Hermes solved all four in one platform, and the built-in <code>hermes claw migrate</code> command made the migration painless.</p>""",
                    "tools": ["Hermes Agent", "Nous Research", "Hermes WebUI", "Python", "Cron Scheduler", "Messaging Gateway", "Subagents"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Hermes Setup:</strong> Installed Hermes Agent and configured the model provider, tools, and gateway through the <code>hermes setup</code> wizard."},
                        {"number": 2, "text": "<strong>OpenClaw Migration:</strong> Ran <code>hermes claw migrate</code> to import all existing OpenClaw agents, sessions, and configuration into Hermes with minimal manual rework."},
                        {"number": 3, "text": "<strong>Web UI Deployment:</strong> Deployed Hermes WebUI — a three-panel Claude-style browser interface (sessions sidebar, chat, workspace browser) accessed through an SSH tunnel for secure remote use."},
                        {"number": 4, "text": "<strong>Cron Automations:</strong> Configured the built-in cron scheduler so agents fire daily/weekly jobs even while offline, with results delivered to messaging platforms."},
                        {"number": 5, "text": "<strong>Messaging Gateway:</strong> Enabled the Hermes gateway so the same agent is reachable from Telegram, Discord, and Slack — not just the terminal."},
                        {"number": 6, "text": "<strong>Skill Capture:</strong> Let Hermes's self-improvement loop autonomously create and refine reusable skills from completed tasks, building up a persistent procedural memory."}
                    ],
                    "features_title": "Key Capabilities",
                    "features": [
                        {"title": "Self-Improving Learning Loop", "text": "Hermes autonomously creates skills from experience, refines them during use, and nudges itself to persist knowledge — the agent gets more capable the longer it runs."},
                        {"title": "Persistent Memory", "text": "Agent-curated memory with FTS5 session search and LLM summarization for cross-session recall — no more re-explaining the environment every chat."},
                        {"title": "Cross-Platform Messaging", "text": "Single gateway process reaches the agent from Telegram, Discord, Slack, WhatsApp, Signal, and CLI — with voice memo transcription and continuity across platforms."},
                        {"title": "Scheduled Automations", "text": "Built-in cron scheduler fires daily/weekly jobs while offline and delivers results to any connected messaging platform — all configured in natural language."},
                        {"title": "Subagent Delegation", "text": "Spawns isolated subagents for parallel workstreams, collapsing multi-step pipelines into zero-context-cost turns."},
                        {"title": "OpenClaw Migration Path", "text": "Used <code>hermes claw migrate</code> to bring over all my existing OpenClaw agents into Hermes without rebuilding from scratch."},
                        {"title": "Web UI with Workspace Browser", "text": "Hermes WebUI gives a three-panel Claude-style browser interface with workspace file preview — 1:1 parity with the CLI, accessible through an SSH tunnel."}
                    ],
                    "impact": [
                        {"value": "Migrated", "label": "OpenClaw → Hermes", "icon_type": "check"},
                        {"value": "Persistent", "label": "Cross-Session Memory", "icon_type": "trend"},
                        {"value": "Multi-Platform", "label": "Messaging Reach", "icon_type": "time"}
                    ]
                },
                {
                    "id": "aria-modal",
                    "category_id": "aria-ai",
                    "title": "ARIA — AI Runs It All",
                    "card_description": "Multi-tenant B2B SaaS platform deploying 6 AI marketing agents (CEO, Content Writer, Email Marketer, Social Manager, Ad Strategist, Media) for developer founders — powered by Claude and orchestrated through Paperclip AI with sub-agent delegation and real-time inbox plumbing.",
                    "modal_description": "A full-stack AI marketing team platform for developer founders. ARIA deploys 6 specialized AI agents that autonomously handle GTM strategy, content creation, email campaigns, social media, ad management, and media asset generation. Built with Next.js 14, FastAPI, Supabase, and orchestrated through Paperclip AI with real-time Socket.IO updates, a hardened sub-agent delegation watcher, structured email drafting, and self-healing Claude CLI integration.",
                    "tags": ["Next.js", "FastAPI", "Claude AI", "Paperclip AI", "Supabase", "Socket.IO", "Python", "TypeScript"],
                    "image": "images/ARIA/aria-demo-thumbnail.png",
                    "thumbnail_video": "Videos/aria-demo.mp4",
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M6 20v-2a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v2"/><path d="M16 4l2-2"/><path d="M8 4L6 2"/><circle cx="4" cy="12" r="2"/><circle cx="20" cy="12" r="2"/><path d="M4 12h4"/><path d="M16 12h4"/></svg>""",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/ARIA/virtual-office.png", "alt": "ARIA Virtual Office — 6 AI Agent Rooms (CEO, Meeting, Content Studio, Email Center, Social Hub, Ads)"},
                        {"path": "images/ARIA/ceo-chat-email-delegation.png", "alt": "CEO Agent chat — delegating email marketing strategy to the Email Marketer agent for automated sending"},
                        {"path": "images/ARIA/email-marketer-output.png", "alt": "Email Marketer output — 90-Day Campaign Blueprint auto-sent to client via Gmail integration"},
                        {"path": "Videos/aria-demo.mp4", "alt": "ARIA Full Demo — Virtual Office, CEO Chat, Agent Delegation, and Email Automation in action"}
                    ],
                    "problem": """<p>Developer founders building SaaS products often lack marketing expertise and budget for a full marketing team. Key challenges:</p><ul><li>No time or knowledge to execute GTM strategy, content marketing, and paid ads simultaneously</li><li>Hiring a marketing team is expensive and slow for early-stage startups</li><li>Existing AI tools are point solutions — no coordinated multi-agent marketing team</li><li>Marketing outputs need to be consistent with brand voice and strategy across all channels</li></ul>""",
                    "tools": ["Next.js", "FastAPI", "Claude AI", "Paperclip AI", "Supabase", "Socket.IO", "Python", "TypeScript", "Railway"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Conversational Onboarding:</strong> CEO Agent interviews the founder with 6-8 questions about their product, audience, goals, and brand voice, then generates a structured GTM playbook with 30/60/90 day plans."},
                        {"number": 2, "text": "<strong>Agent Orchestration:</strong> Paperclip AI manages the 6-agent hierarchy (CEO → Content Writer, Email Marketer, Social Manager, Ad Strategist, Media) with atomic task checkout, wake-on-comment dispatch, and budget tracking."},
                        {"number": 3, "text": "<strong>Sub-Agent Delegation Watcher:</strong> Per-issue adaptive poller (1–4s intervals) tracks delegated sub-agent runs end-to-end, writes placeholder inbox rows immediately, and updates them when agent replies land — replacing the old fire-and-forget dispatch."},
                        {"number": 4, "text": "<strong>Content Generation:</strong> Agents produce blog posts, email campaigns, social media content, ad creatives, and media assets — all filtered through the tenant's brand voice configuration with structured email_draft fields for direct Gmail sending."},
                        {"number": 5, "text": "<strong>Real-Time Dashboard:</strong> Next.js dashboard with Kanban board, KPI cards, CEO chat interface (~3x faster after Paperclip routing overhaul), and agent status monitoring via Socket.IO events."},
                        {"number": 6, "text": "<strong>Automated Workflows:</strong> Reusable workflow templates (GTM Launch, Weekly Content, Product Hunt Launch, Strategy Review, Ad Campaign) with cron-scheduled execution and self-healing Claude CLI config restore."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "6 AI Marketing Agents", "text": "CEO (GTM strategist), Content Writer (blogs, landing pages), Email Marketer (sequences, newsletters), Social Manager (X/LinkedIn/Facebook), Ad Strategist (Meta ads setup guides), and Media Agent (creative asset generation)."},
                        {"title": "Fast CEO Chat (~3x Speedup)", "text": "Chat replies dropped from 10–30s to 1–4s by bypassing Paperclip for conversational turns and calling Claude Haiku directly — Paperclip remains the orchestrator only for actual agent dispatch."},
                        {"title": "Conversational GTM Builder", "text": "Onboarding agent interviews founders and generates structured go-to-market playbooks with positioning, messaging pillars, and channel strategy."},
                        {"title": "Paperclip AI Orchestration", "text": "Distributed agent management with wake-on-comment dispatch, atomic task checkout, org chart hierarchy, and graceful local fallback on outages."},
                        {"title": "Hardened Delegation Pipeline", "text": "Sub-agent dispatch, placeholder creation, active polling, and inbox writes bundled in one background task — prevents lost replies and ensures delegated outputs actually reach users."},
                        {"title": "Structured Email Drafting", "text": "Email parser extracts email_draft fields (subject, body, recipient) from agent outputs so Email Marketer results can be reviewed and sent via Gmail integration without copy-paste."},
                        {"title": "Self-Healing Claude CLI", "text": "Auto-detects CLI auth file rotation and atomically restores from backups — ARIA recovers from container restarts and mid-runtime failures without manual SSH intervention."},
                        {"title": "Multi-Tenant Architecture", "text": "Complete tenant isolation via Supabase with per-tenant agent configs, brand voice, ICP profiles, and integration credentials."},
                        {"title": "Real-Time Dashboard", "text": "Kanban task board, KPI metrics, CEO chat interface, and live agent status updates via Socket.IO."},
                        {"title": "Zero-API-Key Agents", "text": "Agents use local Claude Code CLI instead of API keys — reducing cost and simplifying developer setup."}
                    ],
                    "impact": [
                        {"value": "6 Agents", "label": "AI Marketing Team", "icon_type": "check"},
                        {"value": "~3x Faster", "label": "CEO Chat Latency", "icon_type": "trend"},
                        {"value": "Self-Healing", "label": "Claude CLI Pipeline", "icon_type": "time"}
                    ]
                },
                {
                    "id": "paperclip-modal",
                    "category_id": "paperclip-orchestration",
                    "title": "AI Orchestration with Paperclip AI",
                    "card_description": "Built an AI organization structure using Paperclip AI to coordinate multiple autonomous agents — managing hierarchies, heartbeat scheduling, task delegation, and budget tracking across agent teams.",
                    "modal_description": "Implemented a multi-agent orchestration layer using Paperclip AI to manage AI agent teams as a virtual organization. The system handles agent registration, org chart hierarchies, heartbeat-based invocation, atomic task checkout, and budget enforcement — enabling coordinated autonomous agent execution.",
                    "tags": ["Paperclip AI", "Claude AI", "FastAPI", "Python", "Agent Orchestration", "Agentic AI"],
                    "image": "images/Paperclip/org_chart.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Paperclip/org_chart.png", "alt": "Paperclip AI Org Chart — ARIA Agent Hierarchy"}
                    ],
                    "problem": """<p>Running multiple AI agents independently leads to coordination chaos. Without orchestration:</p><ul><li>Agents duplicate work or conflict with each other's outputs</li><li>No central authority to enforce budget limits or rate limiting</li><li>No visibility into which agents are active, idle, or failed</li><li>Task handoffs between agents require manual coordination</li><li>No org chart structure to define reporting relationships and delegation chains</li></ul>""",
                    "tools": ["Paperclip AI", "Claude AI", "FastAPI", "Python", "Supabase", "Socket.IO"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Agent Registration:</strong> On startup, automatically registers all agents with Paperclip AI — syncing metadata, roles (CMO, general), and heartbeat schedules."},
                        {"number": 2, "text": "<strong>Org Chart Setup:</strong> Establishes reporting hierarchy (CEO → subordinate agents) in Paperclip to define delegation chains and authority levels."},
                        {"number": 3, "text": "<strong>Heartbeat Invocation:</strong> Paperclip triggers agents via HTTP callbacks at scheduled intervals, passing context and task assignments through the heartbeat protocol."},
                        {"number": 4, "text": "<strong>Task Coordination:</strong> Atomic task checkout prevents double-work — when one agent claims a task, others skip it. All actions are logged to Supabase with timestamps."},
                        {"number": 5, "text": "<strong>Fallback Strategy:</strong> Dual-mode orchestration — primary routing through Paperclip with automatic fallback to local dispatch when the orchestrator is unreachable."}
                    ],
                    "features_title": "Orchestration Capabilities",
                    "features": [
                        {"title": "Agent Lifecycle Management", "text": "Automatic registration, status tracking (active/running/idle), and metadata synchronization with Paperclip AI."},
                        {"title": "Org Chart Hierarchy", "text": "Defined reporting relationships enabling delegation chains — CEO agent coordinates and reviews work from subordinate agents."},
                        {"title": "Atomic Task Checkout", "text": "Prevents duplicate work across agents by ensuring only one agent can claim a given task at a time."},
                        {"title": "Budget & Rate Enforcement", "text": "Paperclip tracks run costs and enforces budget limits and rate limiting across the agent team."},
                        {"title": "Graceful Fallback", "text": "Dual-mode dispatch — routes through Paperclip when available, falls back to local execution seamlessly when unreachable."}
                    ],
                    "impact": [
                        {"value": "Coordinated", "label": "Agent Teams", "icon_type": "check"},
                        {"value": "Zero Conflicts", "label": "Task Management", "icon_type": "trend"},
                        {"value": "Resilient", "label": "Dual-Mode Dispatch", "icon_type": "time"}
                    ]
                },
                {
                    "id": "google-sheet-agent-modal",
                    "category_id": "agentic-ai-gsheet",
                    "title": "Google Sheet DTR Agent",
                    "card_description": "An OpenClaw AI agent that automatically logs Daily Time Records to a Google Sheet via a daily cron job at 11:59 PM PH time — tracking work on the ARIA project through a service account.",
                    "modal_description": "A quiet, automated data agent deployed on OpenClaw that runs a daily cron job to log DTR entries to a Google Sheet. It tracks work on the ARIA AI marketing SaaS project, writing entries via a service account. The main script is update_dtr_sheet.py — set it and forget it.",
                    "tags": ["OpenClaw", "Claude AI", "Google Sheets API", "Cron", "Python", "Automation"],
                    "image": "images/OpenClaw/google-sheet-agent.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/OpenClaw/google-sheet-agent.png", "alt": "Google Sheet Agent — OpenClaw Chat showing DTR logging capabilities"}
                    ],
                    "problem": """<p>Manually logging daily time records to a Google Sheet is tedious and error-prone:</p><ul><li>Easy to forget logging at the end of a long workday</li><li>Manual entry leads to inconsistent formatting and missed days</li><li>No automated tracking of which project (ARIA) work was done on</li></ul>""",
                    "tools": ["OpenClaw", "Claude AI", "Google Sheets API", "Python", "Cron", "Service Account"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Cron Scheduling:</strong> Runs a daily cron job at 11:59 PM Philippine time to capture the full day's work."},
                        {"number": 2, "text": "<strong>DTR Entry Generation:</strong> The agent compiles the day's DTR entry and formats it for the Google Sheet."},
                        {"number": 3, "text": "<strong>Google Sheets Write:</strong> Writes the DTR entry to the target sheet via a service account using <code>update_dtr_sheet.py</code>."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Fully Automated", "text": "Zero manual intervention — the agent logs DTR entries every day without prompting."},
                        {"title": "Service Account Auth", "text": "Uses a Google service account for secure, headless authentication to the Google Sheets API."},
                        {"title": "Project Tracking", "text": "Tracks work specifically on the ARIA AI marketing SaaS project."}
                    ],
                    "impact": [
                        {"value": "Daily", "label": "Auto-Logging", "icon_type": "time"},
                        {"value": "Zero Manual", "label": "DTR Entry", "icon_type": "check"},
                        {"value": "11:59 PM", "label": "PH Cron Job", "icon_type": "trend"}
                    ]
                },
                {
                    "id": "dtr-docx-agent-modal",
                    "category_id": "agentic-ai-dtr",
                    "title": "DTR Document Generator Agent",
                    "card_description": "An OpenClaw AI agent that pulls DTR data from Google Sheets and generates formatted SIP Experience Record .docx files — with automatic break deductions, monthly organization, and scheduled daily execution.",
                    "modal_description": "The DTR agent manages SIP Experience Record .docx generation from Google Sheets data. It pulls from the 'FINAL DTR Log Excel Structure 2026' sheet, applies formatting rules (Arial Narrow 12pt, max 8 dates per file, break deductions), and generates compliant .docx files via generate_dtr_from_sheets.py — running automatically via Windows Task Scheduler at 12:30 AM daily.",
                    "tags": ["OpenClaw", "Claude AI", "Google Sheets API", "Python", "docx", "Task Scheduler"],
                    "image": "images/OpenClaw/dtr-agent.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/OpenClaw/dtr-agent.png", "alt": "DTR Agent — OpenClaw Chat showing SIP Experience Record generation capabilities"}
                    ],
                    "problem": """<p>Generating compliant SIP Experience Record documents manually is time-consuming and error-prone:</p><ul><li>DTR data spread across a Google Sheet needs to be pulled, formatted, and organized monthly</li><li>Break deductions (lunch 12–1 PM, dinner 6–7:30 PM) must be calculated correctly every time</li><li>Documents must follow strict formatting rules (Arial Narrow 12pt, No Spacing, max 8 dates per file)</li><li>Hours need to be formatted as "X hrs Y mins" consistently</li></ul>""",
                    "tools": ["OpenClaw", "Claude AI", "Google Sheets API", "Python", "python-docx", "Windows Task Scheduler", "Service Account"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Data Pull:</strong> Pulls DTR data from the 'FINAL DTR Log Excel Structure 2026' Google Sheet using a service account."},
                        {"number": 2, "text": "<strong>Rule Application:</strong> Applies DTR rules — max 8 dates per file, monthly organization, lunch and dinner break deductions, and hour formatting as 'X hrs Y mins'."},
                        {"number": 3, "text": "<strong>Document Generation:</strong> Generates formatted .docx files using <code>generate_dtr_from_sheets.py</code> with Arial Narrow 12pt, No Spacing style."},
                        {"number": 4, "text": "<strong>Scheduled Execution:</strong> Runs automatically via Windows Task Scheduler at 12:30 AM daily to keep records up to date."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Automated .docx Generation", "text": "Generates SIP Experience Record documents from raw Google Sheets DTR data without manual intervention."},
                        {"title": "Break Deduction Logic", "text": "Automatically deducts lunch (12–1 PM) and dinner (6–7:30 PM) breaks from logged hours."},
                        {"title": "Compliant Formatting", "text": "Applies Arial Narrow 12pt, No Spacing style and organizes entries with max 8 dates per file, sorted monthly."},
                        {"title": "Daily Scheduling", "text": "Windows Task Scheduler triggers the agent at 12:30 AM daily for hands-off operation."}
                    ],
                    "impact": [
                        {"value": "Automated", "label": ".docx Generation", "icon_type": "check"},
                        {"value": "Daily", "label": "Scheduled Runs", "icon_type": "time"},
                        {"value": "Compliant", "label": "SIP Records", "icon_type": "trend"}
                    ]
                },
            ]
        },
        {
            "category": "n8n Workflow Automation",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm0 18a8 8 0 1 1 8-8 8 8 0 0 1-8 8z"/><path d="M12 8v8"/><path d="M8 12h8"/></svg>""",
            "projects": [
                {
                    "id": "n8n-modal-1",
                    "category_id": "n8n-base44",
                    "title": "Chat Trigger → AI Agent to Base44",
                    "card_description": "End-to-end automation leveraging n8n, DeepSeek AI, and Base44 API to streamline bug reporting from chat interfaces directly to internal systems.",
                    "modal_description": "An end-to-end n8n automation where a chat trigger initiates an AI agent that processes prompts and pushes structured data directly into a Base44 chatbox application.",
                    "tags": ["n8n", "DeepSeek", "API Integration", "Automation"],
                    "image": "images/Automation/Chat Prompt to Base 44 Workflow.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Automation/Chat Prompt to Base 44 Workflow.png", "alt": "Chat Prompt to Base 44 Workflow"},
                        {"path": "images/Automation/AI Agent Output.png", "alt": "AI Agent Output"},
                        {"path": "images/Automation/Posted Prompt from AI Agent to Base44.png", "alt": "Posted Prompt from AI Agent to Base44"}
                    ],
                    "problem": """<p>As QA testers performing manual testing, our workflow involved multiple manual handoffs that created bottlenecks. After identifying bugs during testing, we would:</p><ul><li>Write an issue description</li><li>Use a custom GPT in ChatGPT to get a formatted output</li><li>Send the formatted output via Messenger to our supervisor</li><li>Wait for the supervisor to manually post it to Base44</li></ul><p>This multi-step process delayed system changes after bug reporting and created unnecessary dependencies on supervisor availability.</p>""",
                    "tools": ["n8n Workflow Automation", "DeepSeek v3.2 AI Model", "OpenRouter API", "Base44 Internal API", "Chat Trigger", "HTTP Requests", "Session Management"],
                    "workflow": [
                        {"number": 1, "text": "QA tester submits bug description via chat trigger interface"},
                        {"number": 2, "text": "AI Agent (DeepSeek v3.2) processes the raw input using custom prompt engineering to format the bug report into structured developer-ready documentation"},
                        {"number": 3, "text": "System extracts formatted output and prepares Base44 session identifiers"},
                        {"number": 4, "text": "Validates Google authentication session with Base44 API to ensure access is still active"},
                        {"number": 5, "text": "If session is valid, builds HTTP payload with formatted message content"},
                        {"number": 6, "text": "Posts formatted bug report directly to Base44 chatbox, bypassing the manual Messenger handoff"}
                    ],
                    "features_title": "Error Handling",
                    "features": [
                        {"title": "Google Session Validation", "text": "Checks authentication status before attempting to post to Base44 to prevent failed submissions"},
                        {"title": "Conditional Logic Flow", "text": "IF node ensures workflow only proceeds when session validation returns a valid user identity"},
                        {"title": "Payload Construction Safeguards", "text": "Code node builds structured JSON payload with proper headers and authentication tokens before API call"},
                        {"title": "Fallback Message Extraction", "text": "Multiple fallback paths in code to extract AI output from different possible response structures"}
                    ],
                    "impact": [
                        {"value": "--", "label": "Time Saved", "icon_type": "time"},
                        {"value": "--", "label": "Efficiency Gain", "icon_type": "trend"},
                        {"value": "--", "label": "Response Time", "icon_type": "lightning"}
                    ]
                },
                {
                    "id": "n8n-modal-2",
                    "category_id": "n8n-gsheets",
                    "title": "Custom GPT → AI Agent to Google Sheets",
                    "card_description": "Integration of Custom GPT and n8n to parse unstructured text and automatically populate Google Sheets with structured QA data.",
                    "modal_description": "A custom GPT routes formatted QA bug reports through an n8n AI agent, which parses and appends structured rows directly into Google Sheets for streamlined bug tracking.",
                    "tags": ["n8n", "DeepSeek", "Google Sheets API", "Webhooks"],
                    "image": "images/Automation/GPT to Google Sheets Automation.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Automation/GPT to Google Sheets Automation.png", "alt": "GPT to Google Sheets Automation Workflow"},
                        {"path": "images/Automation/ngrok.png", "alt": "ngrok Tunnel Configuration"},
                        {"path": "images/Automation/Test Entries for Google Sheets.png", "alt": "Test Entries for Google Sheets"}
                    ],
                    "problem": """<p>As QA testers for a Management Information System (MIS), we needed to log bug reports and issues into structured Excel sheets with specific formatting requirements. Our manual workflow involved:</p><ul><li>Identifying bugs during QA testing</li><li>Writing issue descriptions</li><li>Sending each prompt to ChatGPT to format according to our Excel template</li><li>Copying the ChatGPT output</li><li>Manually pasting formatted data into Excel/Google Sheets</li></ul><p>This repetitive manual process was time-consuming and created bottlenecks in our bug reporting workflow, delaying issue tracking and resolution.</p>""",
                    "tools": ["n8n Workflow Automation", "Custom GPT (ChatGPT)", "DeepSeek v3.2 AI Model", "Google Sheets API", "OpenRouter API", "JSON Data Processing", "OAuth 2.0 Authentication"],
                    "workflow": [
                        {"number": 1, "text": "QA tester submits raw bug description to Custom GPT via ChatGPT interface"},
                        {"number": 2, "text": "Custom GPT formats the bug report according to predefined Excel/Google Sheets template structure"},
                        {"number": 3, "text": "Formatted JSON output is sent via POST request to an <strong>ngrok</strong> tunnel, securely exposing the local n8n AI agent webhook to the internet"},
                        {"number": 4, "text": "n8n AI Agent (DeepSeek v3.2) validates and structures the data into individual fields (Issue ID, Description, Severity, Status, etc.)"},
                        {"number": 5, "text": "Structured data is mapped to Google Sheets columns and authenticated via OAuth 2.0"},
                        {"number": 6, "text": "Data is appended as a new row to the MIS bug tracking Google Sheet, eliminating manual copy-paste"}
                    ],
                    "features_title": "Error Handling",
                    "features": [
                        {"title": "Schema Validation", "text": "AI Agent verifies all required fields are present before attempting Google Sheets insertion"},
                        {"title": "OAuth Token Refresh", "text": "Automatic token renewal for Google Sheets API to prevent authentication failures"},
                        {"title": "Data Type Enforcement", "text": "Ensures numeric fields, dates, and categorical values match Google Sheets column formats"},
                        {"title": "Retry Logic", "text": "Automatically retries failed Google Sheets API calls with exponential backoff for rate limiting"}
                    ],
                    "impact": [
                        {"value": "1-2 hrs", "label": "Saved Per Day", "icon_type": "time"},
                        {"value": "100%", "label": "Accuracy Improvement", "icon_type": "trend"},
                        {"value": "Automated", "label": "Log Entry Process", "icon_type": "check"}
                    ]
                },
                {
                    "id": "n8n-modal-3",
                    "category_id": "n8n-daily-logs",
                    "title": "Daily Logs Automation",
                    "card_description": "Automated daily log tracker that pulls the day's issues, summarizes tasks and bugs, and generates a structured daily log sheet — saving at least an hour of manual work each day.",
                    "modal_description": "An n8n workflow automation that automatically populates and summarizes daily tasks and bugs into a structured Google Sheets log. It retrieves the day's issues, generates a summary via AI, and creates a new sheet tab formatted as 'Day ## (Month Day, Year)' — eliminating the need for manual copy-pasting and tracking.",
                    "tags": ["n8n", "Google Sheets API", "Gemini AI", "Automation"],
                    "image": "images/Automation/Daily Logs Automation.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Automation/Daily Logs Automation.png", "alt": "Daily Logs Automation Workflow"},
                        {"path": "images/Automation/Daily Logs Automation2.png", "alt": "Daily Logs Automation Workflow (Continued)"}
                    ],
                    "problem": """<p>At the end of each workday, the team had to manually summarize and track all the bugs found and tasks completed. This involved:</p><ul><li>Reviewing all issues logged throughout the day</li><li>Manually copying and pasting issue details into a summary sheet</li><li>Formatting the daily log with the correct date and day count</li><li>Tracking what was done for the day across the team</li></ul><p>This repetitive process consumed at least <strong>1 hour per day</strong> and was prone to missed entries and inconsistent formatting.</p>""",
                    "tools": ["n8n Workflow Automation", "Google Sheets API", "Google Gemini AI", "HTTP Requests", "JavaScript (Code Nodes)", "Schedule Trigger"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Scheduled Trigger:</strong> A schedule trigger fires automatically at the end of each workday to initiate the daily log generation."},
                        {"number": 2, "text": "<strong>Duplicate Template Tab:</strong> An HTTP request duplicates the template sheet tab in Google Sheets, creating a new sheet named with the format 'Day ## (Month Day, Year)'."},
                        {"number": 3, "text": "<strong>Obtain Day's Issues:</strong> The workflow fetches all issues and tasks logged for that day via HTTP requests and the Google Sheets API."},
                        {"number": 4, "text": "<strong>AI Summarization:</strong> The collected issues are passed to a Google Gemini AI agent which summarizes the day's bugs and tasks into a structured daily log format."},
                        {"number": 5, "text": "<strong>Store & Append:</strong> The AI-generated summaries are stored as structured JSON arrays and appended as rows into the newly created daily log sheet."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Fully Automated", "text": "Runs on a schedule trigger with zero manual intervention — the entire log is created end-to-end automatically."},
                        {"title": "AI-Powered Summaries", "text": "Uses Google Gemini to intelligently summarize issues and tasks into concise, readable daily log entries."},
                        {"title": "Dynamic Sheet Creation", "text": "Automatically duplicates a template tab and names it with the correct day number and date format."},
                        {"title": "Memory-Enabled AI Agent", "text": "The AI agent uses Simple Memory to maintain context across daily log generations for consistent formatting."}
                    ],
                    "impact": [
                        {"value": "1+ hr", "label": "Saved Per Day", "icon_type": "time"},
                        {"value": "100%", "label": "Automated", "icon_type": "trend"},
                        {"value": "0", "label": "Manual Steps", "icon_type": "lightning"}
                    ]
                }
            ]
        },
        {
            "category": "Data Visualization",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 20V10M12 20V4M6 20v-6"/></svg>""",
            "projects": [
                {
                    "id": "dv-modal-proj",
                    "category_id": "data-viz-proj",
                    "title": "Client Thesis Data Visualization",
                    "card_description": "Commissioned biological research visualization project involving rigorous statistical analysis and data visualization for NH3 and NO2 concentrations using Python.",
                    "modal_description": "Commissioned for a thesis utilizing empirical data, this project entailed rigorous statistical analysis and data visualization to interpret the results of a complex biological experiment.",
                    "tags": ["Python", "Matplotlib", "Seaborn"],
                    "image": "images/Visualization Images/NH3 Media.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Visualization Images/NH3 Media.png", "alt": "NH3 Media Analysis"},
                        {"path": "images/Visualization Images/NH3 Shrimp.png", "alt": "NH3 Shrimp Analysis"},
                        {"path": "images/Visualization Images/NH3 WW.png", "alt": "NH3 WW Analysis"},
                        {"path": "images/Visualization Images/NH3 in Vitro.png", "alt": "NH3 in Vitro Analysis"},
                        {"path": "images/Visualization Images/NO2 Media.png", "alt": "NO2 Media Analysis"},
                        {"path": "images/Visualization Images/NO2 Shrimp.png", "alt": "NO2 Shrimp Analysis"},
                        {"path": "images/Visualization Images/NO2 WW.png", "alt": "NO2 WW Analysis"},
                        {"path": "images/Visualization Images/NO2 in Vitro.png", "alt": "NO2 in Vitro Analysis"}
                    ],
                    "problem": """<p>The client was manually analyzing complex biological data for her thesis, causing significant delays and potential for error. The challenge was to automate the statistical analysis of numerous Excel files, determining the appropriate tests (parametric vs. non-parametric) and generating publication-ready visualizations.</p>""",
                    "tools": ["Python", "Matplotlib", "Seaborn", "Pandas", "NumPy", "Statistical Analysis", "Prompt Engineering"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Data Pre-processing:</strong> Automated the ingestion of Excel files, first identifying whether the dataset required parametric or non-parametric analysis based on distribution characteristics."},
                        {"number": 2, "text": "<strong>Custom Statistical Function:</strong> Determined that ART (Aligned Rank Transform) ANOVA was the optimal statistical test. Since no direct Python implementation existed, I utilized <strong>Prompt Engineering</strong> to generate a custom ART ANOVA function via an LLM."},
                        {"number": 3, "text": "<strong>Automated Analysis & Output:</strong> The script executed the ART ANOVA and post-hoc analysis for each file, automatically generating comprehensive results tables and corresponding visualizations."}
                    ],
                    "features_title": "Analysis Methods",
                    "features": [
                        {"title": "Assumption Testing", "text": "Automated Shapiro-Wilk and Levene's tests to determine if data met parametric assumptions, dynamically selecting the appropriate statistical method."},
                        {"title": "ART ANOVA Application", "text": "Applied Aligned Rank Transform (ART) ANOVA for non-parametric factorial analysis, enabling robust interaction effect assessment on skewed biological data."},
                        {"title": "Post-hoc Analysis & Viz", "text": "Generated pairwise comparison tables (Tukey's HSD / Games-Howell) and automated the creation of publication-ready boxplots and interaction plots."}
                    ],
                    "impact": [
                        {"value": "50+", "label": "Charts Created", "icon_type": "image"},
                        {"value": "15k+", "label": "Data Points Analyzed", "icon_type": "trend"},
                        {"value": "100%", "label": "Client Satisfaction", "icon_type": "check"}
                    ]
                }
            ]
        },
        {
            "category": "Machine Learning",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm0 18a8 8 0 1 1 8-8 8 8 0 0 1-8 8z"/><path d="M9 12h6"/><path d="M12 9v6"/></svg>""",
            "projects": [
                {
                    "id": "proj-matrix-match",
                    "title": "MatrixMatch",
                    "card_description": "A machine learning project that compares software system features and creates detailed comparison matrices based on user input.",
                    "tags": ["Python", "Machine Learning", "Flask"],
                    "image": None,
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M4 5h16a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2v10h14V7H5zm2 2h2v2H7V9zm0 4h2v2H7v-2zm4-4h6v2h-6V9zm0 4h6v2h-6v-2z" /></svg>""",
                    "has_modal": False,
                    "link": "https://github.com/HanzDLC"
                },
                {
                    "id": "ml-reddit",
                    "title": "Reddit Scraping (PRAW)",
                    "card_description": "Automated data collection from Reddit using the PRAW API to gather community insights and sentiment data.",
                    "tags": ["Python", "PRAW", "Data Scraping"],
                    "image": "images/Machine Learning/Reddit PRAW.png",
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z" /></svg>""",
                    "has_modal": True,
                    "modal_description": "Automated data collection from Reddit using the PRAW API to gather community insights and sentiment data.",
                    "notebook_link": "https://colab.research.google.com/drive/1yZxknpAbuI1djAGUyNtsXpZd2tLAHxbn?usp=sharing",
                    "problem": """<p>Gathering large-scale community sentiment data manually is time-consuming and inefficient. This project automates the extraction of Reddit data to analyze public opinion and trends effectively.</p>""",
                    "tools": ["Python", "PRAW", "Pandas", "Matplotlib", "Seaborn"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Data Extraction:</strong> Utilized PRAW to scrape subreddit posts and comments based on keywords and timeframes."},
                        {"number": 2, "text": "<strong>Data Cleaning:</strong> Processed raw text data to remove noise, handle missing values, and standardize formats."},
                        {"number": 3, "text": "<strong>Sentiment Analysis:</strong> Applied NLP techniques to classify sentiment and visualize community trends."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Automated Scraping", "text": "<strong>PRAW API</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Efficiently handles API rate limits and pagination.</span>"},
                        {"title": "Data Visualization", "text": "<strong>Matplotlib/Seaborn</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Generates insightful charts to represent sentiment distribution.</span>"}
                    ],
                    "gallery": []
                },
                {
                    "id": "ml-eval",
                    "title": "ML Model Evaluation",
                    "card_description": "Comprehensive analysis and evaluation of machine learning models to determine optimal algorithms for specific datasets.",
                    "tags": ["Python", "Scikit-learn", "Model Analysis"],
                    "image": "images/Machine Learning/ML Model Evaluation.png",
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z" /></svg>""",
                    "has_modal": True,
                    "modal_description": "Comprehensive analysis and evaluation of machine learning models to determine optimal algorithms for specific datasets.",
                    "notebook_link": "https://colab.research.google.com/drive/1SAKjZ0P1YuQ7oliU7AXvKfwwF5pw1zmZ?usp=sharing",
                    "problem": """<p>Choosing the right machine learning model for a specific dataset is challenging. This project provides a framework for evaluating multiple models to identify the best performer based on accuracy and other metrics.</p>""",
                    "tools": ["Python", "Scikit-learn", "Pandas", "NumPy", "Matplotlib"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Data Preprocessing:</strong> Handled missing data, encoded categorical variables, and scaled features for optimal model performance."},
                        {"number": 2, "text": "<strong>Model Training:</strong> Trained various algorithms including Logistic Regression, Decision Trees, and Random Forests."},
                        {"number": 3, "text": "<strong>Evaluation:</strong> Compared models using metrics like Accuracy, Precision, Recall, and F1-Score."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Comparative Analysis", "text": "<strong>Model Selection</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Systematic comparison of multiple algorithms.</span>"},
                        {"title": "Performance Metrics", "text": "<strong>Scikit-learn Metrics</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Detailed classification reports and confusion matrices.</span>"}
                    ],
                    "gallery": []
                },
                {
                    "id": "ml-segment",
                    "title": "Customer Segmentation",
                    "card_description": "Unsupervised learning project using K-Means clustering to identify distinct customer segments based on behavioral data.",
                    "tags": ["Python", "K-Means", "Clustering"],
                    "image": "images/Machine Learning/KNN Clustering.png",
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z" /></svg>""",
                    "has_modal": True,
                    "modal_description": "Unsupervised learning project using K-Means clustering to identify distinct customer segments based on behavioral data.",
                    "notebook_link": "https://colab.research.google.com/drive/1QwFY_uxqNcCzrk34NncbaI488VwBy9nt?usp=sharing",
                    "problem": """<p>Understanding customer behavior is crucial for targeted marketing. This project uses unsupervised learning to group customers into distinct segments based on their purchasing habits.</p>""",
                    "tools": ["Python", "Scikit-learn", "K-Means", "Pandas", "Seaborn"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Feature Engineering:</strong> Selected relevant features such as Annual Income and Spending Score."},
                        {"number": 2, "text": "<strong>Optimal Clusters:</strong> Used the Elbow Method to determine the optimal number of clusters (K)."},
                        {"number": 3, "text": "<strong>Clustering:</strong> Applied K-Means algorithm to segment customers and visualized the results."}
                    ],
                    "features_title": "Key Features",
                    "features": [
                        {"title": "Unsupervised Learning", "text": "<strong>K-Means Clustering</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Identifies natural groupings in unlabelled data.</span>"},
                        {"title": "Elbow Method", "text": "<strong>Optimization</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Data-driven approach to select the best K value.</span>"}
                    ],
                    "gallery": []
                }
            ]
        },
        {
            "category": "Google Sheets Mastery",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="12" y1="18" x2="12" y2="12"/><line x1="9" y1="15" x2="15" y2="15"/></svg>""",
            "projects": [
                {
                    "id": "gsheets-modal",
                    "category_id": "gsheets-mastery",
                    "title": "VLOOKUP and QUERY",
                    "card_description": "Advanced Google Sheets system leveraging VLOOKUP, QUERY functions, and complex formulas for efficient data management, analysis, and automated reporting workflows.",
                    "modal_description": "Comprehensive data management and analytics system leveraging advanced Google Sheets functions, Apps Script automation, and custom formulas for real-time business intelligence and reporting.",
                    "tags": ["Google Sheets", "Apps Script", "Data Analysis", "Automation"],
                    "image": "images/Spreadsheet/LookUp.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Spreadsheet/Query.png", "alt": "VLOOKUP and QUERY Dashboard"},
                        {"path": "images/Spreadsheet/LookUp.png", "alt": "VLOOKUP Lookup View"}
                    ],
                    "problem": """<p>Managing large datasets of student records manually was inefficient and prone to errors. The challenge was to create a dynamic system that allows for instant retrieval of individual student details by ID and automated generation of filtered class lists without manual copy-pasting.</p>""",
                    "tools": ["Google Sheets", "Apps Script (JavaScript)", "Google Workspace API", "Advanced Formulas", "Pivot Tables", "Conditional Formatting", "Data Validation"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Dynamic Lookup System:</strong> Implemented <code>VLOOKUP</code> with absolute references to search a master <code>studentList</code> named range, instantly returning specific details (Result, Degree) based on a unique Student ID input."},
                        {"number": 2, "text": "<strong>Automated Reporting:</strong> Utilized the <code>QUERY</code> function to extract specific columns (Name, Postcode, Result, Degree) from the master dataset, creating auto-updating class performance lists."},
                        {"number": 3, "text": "<strong>Data Structuring:</strong> Established Named Ranges for scalable data management, ensuring formulas remain robust even as new student records are added to the database."}
                    ],
                    "features_title": "Key Functions & Formulas",
                    "features": [
                        {"title": "VLOOKUP Formula", "text": "<code>=VLOOKUP($B$2,studentList,12,FALSE)</code><br><span style='font-size: 0.85em; opacity: 0.8;'>Retrieves specific record details based on unique ID lookup.</span>"},
                        {"title": "QUERY Formula", "text": "<code>=QUERY(studentList,\"select B,C,G,L,M\",1)</code><br><span style='font-size: 0.85em; opacity: 0.8;'>Dynamically selects and displays specific columns for reporting.</span>"},
                        {"title": "Named Ranges", "text": "<strong>Named Ranges</strong><br><span style='font-size: 0.85em; opacity: 0.8;'>Utilized 'studentList' range for cleaner, more maintainable formulas.</span>"}
                    ],
                    "sheet_link": "https://docs.google.com/spreadsheets/d/1nHLe3EgyBqxjKtO1FdYFaQbFSzSxvnpsF4z1tDfYr_w/edit?usp=sharing"
                },
                {
                    "id": "excel-modal-2",
                    "category_id": "excel-mastery-2",
                    "title": "QA Bug Logs Structure",
                    "card_description": "Structured Excel-based QA bug tracking system with automated logging, categorization, and reporting features for efficient issue management and quality assurance workflows.",
                    "modal_description": "Advanced Excel-based data analytics and reporting system featuring complex formulas, VBA macros, Power Query automation, and dynamic dashboards for comprehensive business metrics tracking and visualization.",
                    "tags": ["Microsoft Excel", "VBA", "Power Query", "Pivot Tables"],
                    "image": "images/Spreadsheet/QA Log Structure.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Spreadsheet/QA Log Structure.png", "alt": "QA Bug Logs Structure"}
                    ],
                    "problem": """<p><em>[Placeholder: Describe the business challenge or data management problem this Excel system solves]</em></p>""",
                    "tools": ["Google Sheets", "Pivot Tables & Charts", "Advanced Formulas", "Data Validation", "Conditional Formatting"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Dynamic Lookup System:</strong> Implemented <code>VLOOKUP</code> with absolute references to search a master <code>studentList</code> named range, instantly returning specific details (Result, Degree) based on a unique Student ID input."},
                        {"number": 2, "text": "<strong>Automated Reporting:</strong> Utilized the <code>QUERY</code> function to extract specific columns (Name, Postcode, Result, Degree) from the master dataset, creating auto-updating class performance lists."},
                        {"number": 3, "text": "<strong>Data Structuring:</strong> Established Named Ranges for scalable data management, ensuring formulas remain robust even as new student records are added to the database."}
                    ],
                    "features_title": "Features & Implementation",
                    "features": [],
                    "sheet_link": "https://docs.google.com/spreadsheets/d/1dzfcWt7wnZmojssD76lOyCIr3W2dlEuwhAfNmpGFTRk/edit?usp=sharing"
                }
            ]
        },
        {
            "category": "Other Projects",
            "icon_svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"/></svg>""",
            "projects": [
                # Matrix Match moved to Machine Learning

                {
                    "id": "proj-cronjob",
                    "category_id": "other-cronjob",
                    "title": "Render Services Keep-Alive",
                    "card_description": "A scheduled cron job implemented to prevent two Render web services from spinning down when idling.",
                    "modal_description": "A scheduled cron job to continuously ping two Render web services, preventing them from spinning down during periods of inactivity and avoiding cold starts for users.",
                    "tags": ["Cron", "Automation", "Web Services"],
                    "image": "images/Cronjob/Cronjob1.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Cronjob/Cronjob1.png", "alt": "Render Keep-Alive Cronjob"}
                    ],
                    "problem": "<p>Render's free tier web services spin down after a period of inactivity, causing significant delays (cold starts) for the next user who tries to access them. To provide a better user experience, the services needed a way to stay awake passively.</p>",
                    "tools": ["Cron", "Automation", "HTTP Requests"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Identify Endpoints:</strong> Gathered the active URLs for both Render web services that needed to be kept alive."},
                        {"number": 2, "text": "<strong>Schedule Pings:</strong> Set up a cron job to send regular HTTP requests to these endpoints before the inactivity timeout is reached."},
                        {"number": 3, "text": "<strong>Monitor Uptime:</strong> Verified that the services maintain their active state and respond instantly to real user requests without cold starts."}
                    ],
                    "features_title": "Project Highlights",
                    "features": [
                        {"title": "Automated Keep-Alive", "text": "Prevents web services from entering sleep mode by simulating traffic."},
                        {"title": "Performance Optimization", "text": "Eliminates annoying cold start load times for end-users."}
                    ],
                    "impact": [
                        {"value": "Active", "label": "Service Status", "icon_type": "check"},
                        {"value": "0s", "label": "Cold Start Delay", "icon_type": "lightning"}
                    ]
                },
                {
                    "id": "proj-postgres",
                    "category_id": "other-postgres",
                    "title": "Postgres/Supabase Workflow Storage",
                    "card_description": "Cloud-hosted Postgres database powered by Supabase used for storing and managing automation workflows.",
                    "modal_description": "Implemented a scalable, cloud-hosted PostgreSQL database using Supabase to store, track, and manage web-hosted automation workflows, providing a reliable backend for continuous data operation.",
                    "tags": ["PostgreSQL", "Supabase", "Database", "Automation"],
                    "image": "images/Postgres/supabase.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Postgres/supabase.png", "alt": "Supabase Workflow Database"}
                    ],
                    "problem": "<p>Automation workflows and their historical execution data needed a reliable, accessible, and structured cloud storage solution. Storing them locally or in unstructured formats led to data silos and difficulties in scaling or retrieving logs.</p>",
                    "tools": ["PostgreSQL", "Supabase", "Database Design", "Cloud Hosting"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Database Design:</strong> Structured tables in PostgreSQL to efficiently relationalize workflow configs and logs."},
                        {"number": 2, "text": "<strong>Supabase Integration:</strong> Connected automation tools to the Supabase backend via secure API endpoints."},
                        {"number": 3, "text": "<strong>Data Management:</strong> Enabled real-time storage and easy retrieval of execution states and workflow metadata."}
                    ],
                    "features_title": "Database Capabilities",
                    "features": [
                        {"title": "Cloud Reliability", "text": "Robust Postgres hosting with high availability, accessible from any web service."},
                        {"title": "Structured Data", "text": "Easily queryable formats ensuring fast data ingestion and extraction."}
                    ],
                    "impact": [
                        {"value": "Cloud", "label": "Hosting", "icon_type": "check"},
                        {"value": "Structured", "label": "Data Format", "icon_type": "trend"}
                    ]
                },
                {
                    "id": "proj-docker",
                    "category_id": "other-docker",
                    "title": "Local Docker Environment",
                    "card_description": "Local development setup consisting of multi-container Docker deployments for various services.",
                    "modal_description": "Implemented a local development environment leveraging Docker to containerize and manage multiple services. This setup ensures consistency across development environments and simplifies the deployment process of local applications.",
                    "tags": ["Docker", "Containerization", "Local Env"],
                    "image": "images/Docker Setup/containers.png",
                    "has_modal": True,
                    "gallery": [
                        {"path": "images/Docker Setup/containers.png", "alt": "Docker Containers Interface"}
                    ],
                    "problem": "<p>Running multiple tools locally requires managing various dependencies and environments, which can lead to configuration conflicts (the 'it works on my machine' problem). Containerizing these applications provides a clean and isolated way to run them.</p>",
                    "tools": ["Docker", "Docker Desktop", "Container Management"],
                    "workflow": [
                        {"number": 1, "text": "<strong>Container Config:</strong> Pulled necessary Docker images and set up the corresponding configurations for the desired services."},
                        {"number": 2, "text": "<strong>Environment Execution:</strong> Ran the containers to create an isolated, reproducible local environment."},
                        {"number": 3, "text": "<strong>Local Service Management:</strong> Monitored container health and managed their execution lifecycle using Docker Desktop."}
                    ],
                    "features_title": "Setup Capabilities",
                    "features": [
                        {"title": "Isolated Instances", "text": "Services run in separate containers, preventing dependency conflicts."},
                        {"title": "Reproducible Environments", "text": "Consistent environment setup that can be easily recreated or moved."}
                    ],
                    "impact": [
                        {"value": "Isolated", "label": "Environment", "icon_type": "check"},
                        {"value": "Containerized", "label": "Deployment", "icon_type": "trend"}
                    ]
                },
                {
                    "id": "proj-portfolio",
                    "title": "Portfolio Website",
                    "card_description": "This responsive Flask-based portfolio website featuring modern design, smooth animations, and horizontal scroll certifications.",
                    "tags": ["Flask", "CSS", "JavaScript"],
                    "image": None,
                    "placeholder_icon": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z" /></svg>""",
                    "has_modal": False,
                    "container_link": "/",
                    "link": "https://github.com/HanzDLC"
                }
            ]
        }
    ]
