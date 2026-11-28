#!/usr/bin/env python3
"""
Update index.html portfolio to reflect Bhavesh Pandey's resume data.
"""
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ===========================================================================
# 1. TITLE & META TAGS
# ===========================================================================
html = html.replace(
    'Jishnu Mondal — Full Stack Developer & System Architect',
    'Bhavesh Pandey — Full Stack Developer & AI/ML Engineer'
)
html = html.replace(
    'Portfolio of Jishnu Mondal — Full Stack Developer & System Architect. Building scalable distributed systems, cloud architectures, and fluid interactive web applications.',
    'Portfolio of Bhavesh Pandey — Full Stack Developer & AI/ML Engineer. Building full-stack web applications, REST APIs, and intelligent systems with React, Node.js, FastAPI, and Python.'
)

# ===========================================================================
# 2. NAV BAR — name + badge
# ===========================================================================
html = html.replace(
    "JISHNU\n            MONDAL",
    "BHAVESH\n            PANDEY"
)
# Also handle single-line variant just in case
html = html.replace("JISHNU MONDAL", "BHAVESH PANDEY")

html = html.replace(
    ">FULL\n            STACK DEV</span>",
    ">CS (AI & ML)</span>"
)

# ===========================================================================
# 3. HERO SECTION — headline + subtitle
# ===========================================================================
html = html.replace(
    '<span class="main-he-span">Turning Ideas into</span>',
    '<span class="main-he-span">Building Full Stack</span>'
)
html = html.replace(
    '<span\n              class="main-he-span">Digital Experiences.</span>',
    '<span\n              class="main-he-span">& Intelligent Systems.</span>'
)

# Hero paragraph (if present — the original build already set it; this targets the current text)
html = html.replace(
    'Architecting resilient cloud-native backends, sub-second distributed databases, and fluid interactive user interfaces. Combining deep system design with pixel-level frontend engineering.',
    'Building full-stack web applications with React, TypeScript, Node.js, and FastAPI. Combining strong DSA foundations with hands-on AI/ML engineering and clean, well-tested code.'
)

# ===========================================================================
# 4. HERO STRIPES — tech stacks (the kinetic rows already list correct techs,
#    but update the old GSAP-era stripes if they still exist)
# ===========================================================================
html = html.replace(
    'REACT 19 • NEXT.JS 15 • TYPESCRIPT • TAILWIND CSS • GSAP',
    'REACT • NEXT.JS • TYPESCRIPT • TAILWIND CSS • FASTAPI'
)
html = html.replace(
    'NODE.JS • FASTAPI • PYTHON • GO • GRAPHQL • REST APIS',
    'NODE.JS • EXPRESS.JS • PYTHON • JAVA • C++ • REST APIS'
)
html = html.replace(
    'POSTGRESQL • REDIS • MONGODB • PRISMA • DOCKER • K8S',
    'MONGODB • POSTGRESQL • SUPABASE • SQLITE • MONGOOSE'
)
html = html.replace(
    'AWS CLOUD • TERRAFORM • CI/CD • DISTRIBUTED SYSTEMS',
    'GIT • GITHUB • VS CODE • LINUX • DOCKER • AUTOMATED TESTING'
)
html = html.replace(
    'KAFKA • WEBSOCKETS • MICROSERVICES • ZERO-TRUST',
    'DSA • OOP • LEETCODE 187+ • CODEFORCES • CODECHEF'
)

# ===========================================================================
# 5. FLIP SECTION (#flip) — "Selected Projects" items
#    (These are project cards with images and visit-site links)
# ===========================================================================
# The flip section already has "Selected Projects" heading which is fine.
# Update the visit-site links to point to Bhavesh's projects
# Project 1: Portfolio Website -> SkyGuard
html = html.replace(
    'href="https://jishnumondal.vercel.app/"',
    'href="https://github.com/Src-Bhavesh/SIH"'
)
# Project 2: Cafe Website -> Suraksha OS
html = html.replace(
    'href="https://mochaandmiso.web.app/"',
    'href="https://github.com/Src-Bhavesh/SIH_INTERNAL"'
)
# Project 3: Design Studio -> Person Management
html = html.replace(
    'href="https://echo-design-studio-ex.vercel.app/"',
    'href="https://github.com/Src-Bhavesh/Project-demo"'
)
# Project 4: Photographer Portfolio -> LeetCode profile
html = html.replace(
    'href="https://julianvance.vercel.app/"',
    'href="https://leetcode.com/u/Bhav14"'
)
# Project 5: Portfolio Design -> Codeforces
html = html.replace(
    'href="https://echooo.web.app/"',
    'href="https://codeforces.com/profile/Bhav14"'
)
# Project 6: ICHHA Brand -> CodeChef
html = html.replace(
    'href="https://ichha-shakya.web.app/"',
    'href="https://codechef.com/users/bhav14"'
)
# Project 7: Robin Sebastian -> GitHub profile
html = html.replace(
    'href="https://sencruzo.web.app/"',
    'href="https://github.com/Src-Bhavesh"'
)

# Update project image alt text
html = html.replace('alt="Portfolio Website"', 'alt="SkyGuard — Data-Trust Platform"')
html = html.replace('alt="Cafe Website"', 'alt="Suraksha OS — Disaster Preparedness"')
html = html.replace('alt="Design Studio"', 'alt="Person Management CRUD Service"')
html = html.replace('alt="Photographer Portfolio"', 'alt="LeetCode Problem Solving"')
html = html.replace('alt="Portfolio Design"', 'alt="Codeforces Competitive Programming"')
html = html.replace('alt="ICHHA Brand"', 'alt="CodeChef Contests"')
html = html.replace('alt="Robin Sebastian Portfolio"', 'alt="GitHub Profile — Src-Bhavesh"')

# ===========================================================================
# 6. JOURNEY MILESTONES (scrolltrigger / road section)
# ===========================================================================

# Milestone 1: THE BEGINNING — keep as is (generic)
html = html.replace(
    'Where the journey started.',
    'Where the coding journey began.'
)

# Milestone 2: SCHOOL / EDUCATION (2023—2024) -> School years at St. Mary's
html = html.replace('>2023 — 2024<', '>SCHOOL YEARS<')
html = html.replace(
    '<li>Built my first websites.</li>\n                      <li>Discovered my love for tech.</li>\n                      <li>Started exploring programming.</li>',
    "<li>St. Mary's Sr. Sec. School, Bazpur</li>\n                      <li>Science (PCM) — 12th &amp; 10th</li>\n                      <li>Discovered passion for programming.</li>"
)

# Milestone 3: SECOND EDUCATION / DEVELOPMENT (2024—2026) -> Learning Phase
html = html.replace('>2024 — 2026<', '>2025 — PRESENT<')
html = html.replace('>50+ PROJECTS<', '>187+ LEETCODE<')
html = html.replace(
    """<li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Started delivering freelance web development projects to clients.</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Successfully delivered 50+ freelance projects.</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Started contributing to open-source projects.</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Built small personal projects and experiments.</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Learned and expanded my full-stack technology stack.</li>""",
    """<li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Solved 187+ LeetCode problems (arrays, trees, graphs, DP).</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Active on Codeforces (941) &amp; CodeChef (1228).</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Built full-stack projects with React, Node.js, FastAPI.</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Earned GitHub Pull Shark achievement (x2).</li>
                      <li style="font-size: clamp(0.68rem, 0.78vw, 0.84rem); line-height: 1.25;">Learning AI/ML with NumPy, Pandas, Matplotlib.</li>"""
)

# Milestone 4: COLLEGE (MSIT Kolkata, 2024-2028) -> Mirai School of Tech
html = html.replace('>COLLEGE<', '>COLLEGE<')  # keep label
html = html.replace(
    ">B.Tech CSE (IoT) • MSIT, Kolkata<",
    ">B.Tech CSE (AI &amp; ML) • Mirai, Ghaziabad<"
)
html = html.replace('>2024 – 2028<', '>2025 – 2029<')
html = html.replace(
    '<li>Exploring Full-Stack, Cybersecurity & IoT</li>\n                      <li>Building real-world and security-focused projects</li>\n                      <li><strong>CGPA: 7.4 / 10.0</strong></li>',
    '<li>Studying DSA, OOP (C++), Discrete Math, Web Dev</li>\n                      <li>Building full-stack &amp; AI/ML projects</li>\n                      <li><strong>CGPA: 8.5+ / 10.0</strong></li>'
)

# Milestone 5: PROJECTS
html = html.replace(
    '<li><span class="check-box">✔</span> <span><strong>Vexore</strong> — SaaS Security Auditor</span></li>\n                      <li><span class="check-box">✔</span> <span><strong>Project SAGE</strong> — AI-Powered EDR</span></li>\n                      <li><span class="check-box">✔</span> <span><strong>KolkataJobMap</strong> — Job Discovery Platform</span></li>',
    '<li><span class="check-box">✔</span> <span><strong>SkyGuard</strong> — Weather Data-Trust Platform</span></li>\n                      <li><span class="check-box">✔</span> <span><strong>Suraksha OS</strong> — Disaster Preparedness</span></li>\n                      <li><span class="check-box">✔</span> <span><strong>Person Mgmt</strong> — RESTful CRUD Service</span></li>'
)

# Milestone 6: CREATOR & BUILDER (@echo__builds) -> OPEN SOURCE & LEARNING
html = html.replace('>CREATOR & BUILDER<', '>OPEN SOURCE & DSA<')
html = html.replace(
    '<li><strong>@echo__builds</strong> (5.5K+ followers)</li>\n                      <li>Share tech, security & AI content</li>\n                      <li>Freelance web development</li>',
    '<li><strong>GitHub Pull Shark</strong> achievement (x2)</li>\n                      <li>187+ LeetCode, Codeforces, CodeChef</li>\n                      <li>Exploring AI/ML &amp; data analysis</li>'
)

# Milestone 7: STARTUP JOURNEY (Vexore) -> GROWTH & SKILLS
html = html.replace('>STARTUP JOURNEY<', '>GROWTH & SKILLS<')
html = html.replace('>Vexore<', '>AI/ML<')
html = html.replace(
    '<li><span class="check-box dark">✔</span> <span>Building a security product for AI-built apps</span></li>\n                      <li><span class="check-box dark">✔</span> <span>Automating vulnerability checks, RLS audits & pen-testing</span></li>',
    '<li><span class="check-box dark">✔</span> <span>Building data-trust systems with anomaly detection</span></li>\n                      <li><span class="check-box dark">✔</span> <span>Learning Isolation Forest, autoencoders, edge ML</span></li>'
)

# Milestone 8: FUTURE VISION
html = html.replace(
    '<li><span class="check-box green">✔</span> <span>Build Vexore into a global security platform</span></li>\n                      <li><span class="check-box green">✔</span> <span>Work in Application Security (AppSec)</span></li>\n                      <li><span class="check-box green">✔</span> <span>Contribute to open-source & security research</span></li>\n                      <li><span class="check-box green">✔</span> <span>Build products that make the web safer</span></li>',
    '<li><span class="check-box green">✔</span> <span>Land a Software Engineer Intern role</span></li>\n                      <li><span class="check-box green">✔</span> <span>Deepen expertise in full-stack &amp; AI/ML</span></li>\n                      <li><span class="check-box green">✔</span> <span>Contribute to open-source projects</span></li>\n                      <li><span class="check-box green">✔</span> <span>Build impactful, production-grade software</span></li>'
)

# ===========================================================================
# 7. CONTACT SECTION — Social links
# ===========================================================================
# Instagram -> LeetCode
html = html.replace(
    'href="https://instagram.com/echo__builds"',
    'href="https://leetcode.com/u/Bhav14"'
)
html = html.replace('>Instagram<', '>LeetCode<')
html = html.replace('>@echo__builds<', '>Bhav14 • 187+ solved<')
# Remove Instagram gradient, replace with LeetCode orange
html = html.replace(
    'background: linear-gradient(45deg, #f09433 0%, #e6683c 25%, #dc2743 50%, #cc2366 75%, #bc1888 100%);',
    'background: #FFA116;'
)
# Replace Instagram SVG icon with a code icon
html = html.replace(
    '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect>
                  <path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path>
                  <line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line>
                </svg>''',
    '''<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                  <polyline points="16 18 22 12 16 6"></polyline>
                  <polyline points="8 6 2 12 8 18"></polyline>
                </svg>'''
)

# X (Twitter) -> Codeforces
html = html.replace(
    'href="https://x.com/jishnu09_siuu"',
    'href="https://codeforces.com/profile/Bhav14"'
)
html = html.replace('>X (Twitter)<', '>Codeforces<')
html = html.replace('>@jishnu09_siuu<', '>Bhav14 • Rating 941<')

# LinkedIn -> keep LinkedIn but update handle
html = html.replace(
    'href="https://linkedin.com/in/jishnu-mondal"',
    'href="https://linkedin.com/in/bhavesh-pandey"'
)
html = html.replace('>/in/jishnu-mondal<', '>/in/bhavesh-pandey<')

# GitHub -> update handle
html = html.replace(
    'href="https://github.com/Jishnu09-siuu"',
    'href="https://github.com/Src-Bhavesh"'
)
html = html.replace('>/Jishnu09-siuu<', '>/Src-Bhavesh<')

# ===========================================================================
# 8. FOOTER — Large name SVG + tagline
# ===========================================================================
html = html.replace(
    '>JISHNU MONDAL<',
    '>BHAVESH PANDEY<'
)
# Already handled by the global replace above, but also footer tagline:
html = html.replace(
    'Turning complex ideas into scalable, end-to-end web applications.',
    'Building full-stack apps and intelligent systems — one clean commit at a time.'
)

# ===========================================================================
# 9. COPY BUTTON CONTENT (Script section)
# ===========================================================================
html = html.replace(
    """JISHNU MONDAL // FULL STACK TECH STACK
Frontend: React 19, Next.js 15, TypeScript, Tailwind, GSAP, WebGL
Backend: Node.js, Express, Go, Python (FastAPI), REST, GraphQL, gRPC
Databases: PostgreSQL, Redis, MongoDB, Prisma ORM, Kafka
DevOps: Docker, Kubernetes, AWS, Terraform, GitHub Actions
Contact: jishnu.mondal.dev@gmail.com""",
    """BHAVESH PANDEY // FULL STACK TECH STACK
Frontend: React, Next.js, TypeScript, JavaScript, Tailwind CSS, HTML5, CSS3
Backend: Node.js, Express.js, FastAPI, REST APIs, MVC architecture
Databases: MongoDB (Mongoose), PostgreSQL, Supabase, SQLite
Languages: C++ (Proficient), Java, Python, JavaScript, TypeScript
Contact: bhaveshpandey563@gmail.com"""
)

html = html.replace(
    """SYSTEM ARCHITECTURE BLUEPRINT
Throughput: 100k+ events/sec | P99 Latency: <50ms | Uptime: 99.99%
Architecture: Microservices + Event Sourcing (Kafka) + Edge Invalidation
Security: Zero-Trust OAuth 2.0 / JWT + Cloudflare WAF
Architect: Jishnu Mondal (jishnu.mondal.dev@gmail.com)""",
    """SKYGUARD — WEATHER STATION DATA-TRUST PLATFORM
FastAPI backend with validated ingestion, idempotent delivery, duplicate detection
React + TypeScript dashboard with station maps, historical comparison, CSV export
Isolation Forest + INT8 autoencoder with portable C++ edge module
Developer: Bhavesh Pandey (bhaveshpandey563@gmail.com)"""
)

html = html.replace(
    """FEATURED FULL STACK PROJECTS — JISHNU MONDAL
1. Nexus AI Platform (Next.js 15, FastAPI, LangChain, PostgreSQL)
2. Pulse Telemetry (React, Go, ClickHouse, WebSockets)
3. DevFlow Cloud IDE (TypeScript, Docker, Kubernetes)
4. HyperSync DB (Rust WASM, IndexedDB, CRDTs)
5. Aether Commerce (Next.js, GraphQL, Stripe, Redis)
Portfolio: https://jishnumondal.dev""",
    """FEATURED PROJECTS — BHAVESH PANDEY
1. SkyGuard — Weather Data-Trust Platform (Python, FastAPI, React, TypeScript, SQL, C++)
2. Suraksha OS — Disaster Preparedness Platform (Next.js, React, TypeScript, Supabase)
3. Person Management CRUD Service (Node.js, Express.js, MongoDB, Mongoose)
GitHub: https://github.com/Src-Bhavesh"""
)

html = html.replace(
    """JISHNU MONDAL — SENIOR FULL STACK ARCHITECT
Experience: 8+ years building enterprise cloud & high-traffic web applications
Specialties: Distributed Systems, Next.js / React, Microservices, Cloud Infra
Email: jishnu.mondal.dev@gmail.com | GitHub: github.com/jishnumondal-dev""",
    """BHAVESH PANDEY — B.TECH CS (AI & ML)
Education: Mirai School of Technology, Ghaziabad | CGPA: 8.5+/10
Competitive Programming: 187+ LeetCode | Codeforces 941 | CodeChef 1228
Email: bhaveshpandey563@gmail.com | GitHub: github.com/Src-Bhavesh"""
)

# Default copy content fallback
html = html.replace(
    'Jishnu Mondal — Full Stack Developer & Architect (jishnu.mondal.dev@gmail.com)',
    'Bhavesh Pandey — Full Stack Developer & AI/ML Engineer (bhaveshpandey563@gmail.com)'
)

# Any remaining email references
html = html.replace('jishnu.mondal.dev@gmail.com', 'bhaveshpandey563@gmail.com')
html = html.replace('jishnumondal.dev', 'github.com/Src-Bhavesh')

# ===========================================================================
# 10. SERVICES SECTION — subtitle update
# ===========================================================================
# The "What I can do for you" services cards are good as-is for a portfolio.

# ===========================================================================
# 11. MARQUEE SECTION — update text
# ===========================================================================
html = html.replace(
    "TYPESCRIPT • REACT • NEXT.JS • NODE.JS • PYTHON • DOCKER • AWS • GRAPHQL • POSTGRESQL • GSAP • TAILWIND • REDIS",
    "REACT • NEXT.JS • TYPESCRIPT • NODE.JS • EXPRESS • PYTHON • FASTAPI • JAVA • C++ • MONGODB • POSTGRESQL • TAILWIND"
)
html = html.replace(
    "DISTRIBUTED SYSTEMS • MICROSERVICES • EVENT-DRIVEN KAFKA • CLOUD NATIVE • WEBSOCKETS • SYSTEM ARCHITECTURE",
    "DSA • LEETCODE • CODEFORCES • CODECHEF • GIT • GITHUB • AI/ML • DATA ANALYSIS • AUTOMATED TESTING"
)

# ===========================================================================
# 12. RESUME LINK — keep resume.html link
# ===========================================================================
# Already fine — points to resume.html

# ===========================================================================
# WRITE BACK
# ===========================================================================
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'✅ Updated index.html successfully! Length: {len(html)} chars')

# Verify key replacements
checks = [
    ('BHAVESH PANDEY' in html, 'Name in footer SVG'),
    ('bhaveshpandey563@gmail.com' in html, 'Email'),
    ('Src-Bhavesh' in html, 'GitHub handle'),
    ('SkyGuard' in html, 'SkyGuard project'),
    ('Suraksha OS' in html, 'Suraksha OS project'),
    ('Mirai' in html, 'College name'),
    ('8.5+' in html, 'CGPA'),
    ('187+' in html, 'LeetCode count'),
    ('Jishnu' not in html, 'No Jishnu references remain'),
    ('jishnu' not in html, 'No jishnu references remain'),
]

print('\n--- Verification ---')
all_pass = True
for ok, label in checks:
    status = '✅' if ok else '❌'
    if not ok:
        all_pass = False
    print(f'  {status} {label}')

if not all_pass:
    print('\n⚠️  Some checks failed — review needed.')
else:
    print('\n🎉 All checks passed!')
