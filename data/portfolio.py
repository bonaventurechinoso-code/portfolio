"""
Portfolio Data Source
Bonaventure Chinonso Mabia - Full-Stack Software Engineer
"""

PROFILE = {
    "name": "Bonaventure Chinonso Mabia",
    "name_caps": "BONAVENTURE CHINONSO MABIA",
    "title": "Full-Stack Software Engineer",
    "avatar": "images/bonaventure-passport.jpg",
    "location": "Awka, Nigeria (GMT+1) | Open to Remote Worldwide",
    "phone": "+234 810 703 8909",
    "email": "bonaventure.chinoso@gmail.com",
    "portfolio_url": "https://portfolio.bonaveeict.com.ng",
    "linkedin": "https://linkedin.com/in/bonaventure-mabia-b82183177",
    "website": "https://bonaveeict.com.ng",
    "github": "https://github.com/bonaventurechinoso-code",
    "github_username": "bonaventurechinoso-code",
    "availability_status": "AVAILABLE FOR HIGH-IMPACT SOFTWARE ENGINEERING ROLES",
    "availability_badge": "READY FOR HIRE",
    "hero_bio": (
        "Software Engineer with experience building and operating full-stack, multi-tenant web applications from design to deployment. "
        "Strong in backend development, relational and caching databases, and cloud deployments. "
        "Builder of School ERP, a production multi-tenant platform now onboarded across 5 institutions, deployed on Render."
    ),
    "summary": (
        "Software Engineer with experience building and operating full-stack, multi-tenant web applications from design to deployment. "
        "Strong in backend development, relational and caching databases, and cloud deployments. "
        "Builder of School ERP, a production multi-tenant platform now onboarded across 5 institutions, deployed on Render."
    ),
    "timezone": "WAT / UTC+1 · Flexible Remote Overlap",
    "availability_description": (
        "Available for full-time and remote software engineering roles. Based in Awka, Nigeria (GMT+1)."
    ),
    "architecture_highlights": [
        {
            "tag": "ARCHITECTURE",
            "title": "Multi-Tenant Systems",
            "subtitle": "Tenant Isolation & RBAC",
            "icon": "verified",
            "status_icon": "check_circle"
        },
        {
            "tag": "CORE STACK",
            "title": "Full-Stack Polyglot",
            "subtitle": "TypeScript, Next.js, Python, Flask",
            "icon": "terminal",
            "status_icon": "integration_instructions"
        },
        {
            "tag": "INFRASTRUCTURE",
            "title": "DevOps & Cloud",
            "subtitle": "Docker, Linux, Render, Vercel",
            "icon": "deployed_code",
            "status_icon": "published_with_changes"
        }
    ]
}

SKILLS_CATEGORIZED = [
    {
        "category": "Languages",
        "skills": ["TypeScript", "JavaScript", "Python", "Java", "HTML", "CSS", "SQL"]
    },
    {
        "category": "Frontend & Web",
        "skills": ["React", "Next.js", "Tailwind CSS", "PWA", "Responsive Web Design"]
    },
    {
        "category": "Backend & Frameworks",
        "skills": ["Node.js", "Express.js", "Prisma ORM", "NextAuth", "Django", "Flask"]
    },
    {
        "category": "Databases & Caching",
        "skills": ["PostgreSQL", "Redis"]
    },
    {
        "category": "DevOps & Tools",
        "skills": ["Docker", "Git", "GitHub", "Linux", "Render", "Vercel", "Nginx", "CI/CD"]
    }
]

CORE_SKILLS = [
    "TypeScript", "JavaScript", "Python", "Java", "HTML", "CSS", "SQL",
    "React", "Next.js", "Tailwind CSS", "PWA", "Responsive Web Design",
    "Node.js", "Express.js", "Prisma ORM", "NextAuth", "Django", "Flask",
    "PostgreSQL", "Redis",
    "Docker", "Git", "GitHub", "Linux", "Render", "Vercel", "Nginx", "CI/CD"
]

SKILLS = [
    {
        "id": "frontend",
        "category": "Frontend & Web",
        "subtitle": "Client Architecture & Responsive UI",
        "badge": "FRONTEND",
        "icon": "web",
        "skills": [
            "React",
            "Next.js",
            "TypeScript",
            "JavaScript",
            "Tailwind CSS",
            "PWA",
            "Responsive Web Design",
            "HTML",
            "CSS"
        ]
    },
    {
        "id": "backend",
        "category": "Backend & Frameworks",
        "subtitle": "Services, APIs & Data Stores",
        "badge": "BACKEND",
        "icon": "dns",
        "skills": [
            "Python",
            "Django",
            "Flask",
            "Node.js",
            "Express.js",
            "Prisma ORM",
            "NextAuth",
            "Java",
            "PostgreSQL",
            "SQL",
            "Redis"
        ]
    },
    {
        "id": "devops",
        "category": "DevOps & Tools",
        "subtitle": "Containers, Cloud & Deployment Automation",
        "badge": "DEVOPS",
        "icon": "settings_suggest",
        "skills": [
            "Docker",
            "Git",
            "GitHub",
            "Linux",
            "Render",
            "Vercel",
            "Nginx",
            "CI/CD"
        ]
    }
]

WORK_EXPERIENCE = [
    {
        "id": "bonaveeict",
        "role": "Founder & Full-Stack Software Engineer",
        "company": "BonaveeICT",
        "location": "Awka",
        "period": "2023 – Present",
        "title": "Founder & Full-Stack Software Engineer — BonaveeICT | Awka | 2023 – Present",
        "description": "Founder and software engineer directing end-to-end product architecture and operations for multi-tenant educational platforms.",
        "highlights": [
            "Design and build School ERP, a multi-tenant platform now onboarded across 5 institutions for staff and student lifecycle management",
            "Architect multi-tenant data isolation and role-based access control to keep each institution's data separate and secure",
            "Build core modules: admissions, enrollment, courses, attendance, grading, billing / payments via bank transfer, notifications, staff records, and reports",
            "Automate results computation to reduce manual processing and grading errors for schools",
            "Build full-stack features across TypeScript and Next.js / React with Node.js, Prisma ORM, PostgreSQL, and Redis",
            "Deploy and maintain the live production system on Render at https://schoolerp.bonaveeict.com.ng",
            "Own product requirements, system design, development, testing, and production support end-to-end"
        ]
    },
    {
        "id": "airs",
        "role": "IT Assistant",
        "company": "Anambra State Internal Revenue Service (AIRS)",
        "company_short": "AIRS",
        "location": "Awka",
        "period": "2019 - Present",
        "title": "IT Assistant — Anambra State Internal Revenue Service (AIRS) | Awka | 2019 - Present",
        "description": "IT support, database administration assistance, and technical infrastructure operations for taxpayer and revenue workflows.",
        "highlights": [
            "Support internal systems, databases, and records used for revenue operations and taxpayer workflows",
            "Troubleshoot hardware, software, network, and account issues for internal users and escalate systemic issues",
            "Maintain data accuracy and documentation for internal processes, systems, and user workflows",
            "Assist with system setup, user onboarding, and day-to-day IT operations across departments"
        ]
    }
]

PROJECTS = [
    {
        "id": "school-erp",
        "badge": "5 Institutions Onboarded",
        "title": "School ERP",
        "subtitle": "Founder & Lead Developer | 2023 – Present | 5 Institutions Onboarded",
        "url": "https://schoolerp.bonaveeict.com.ng",
        "description": (
            "Built a multi-tenant School ERP covering admission, enrollment, courses, attendance, grading, "
            "billing / payments via bank transfer, notifications, and staff records now onboarded across 5 institutions."
        ),
        "highlights": [
            "Built a multi-tenant School ERP covering admission, enrollment, courses, attendance, grading, billing / payments via bank transfer, notifications, and staff records",
            "Implemented automated results computation and reporting to replace manual grading workflows",
            "Implemented tenant isolation and role-based access for administrators, staff, and students",
            "Delivered a production PWA with responsive UI for desktop and mobile use in low-bandwidth environments",
            "Stack: TypeScript, Next.js, React, Node.js, Prisma ORM, PostgreSQL, Redis, NextAuth, Tailwind CSS, Render"
        ],
        "image": "images/project-portal.jpg",
        "stack": "TypeScript, Next.js, React, Node.js, Prisma ORM, PostgreSQL, Redis, NextAuth, Tailwind CSS, Render",
        "specs": [
            {"label": "App Architecture", "value": "TypeScript, Next.js 15 (App Router), React 19, Tailwind CSS"},
            {"label": "Data & Backend", "value": "Node.js 20, Prisma ORM, PostgreSQL, Redis (ioredis)"},
            {"label": "Auth & Hosting", "value": "NextAuth.js, Render Managed Cloud (schoolerp.bonaveeict.com.ng)"}
        ],
        "demo_url": "https://schoolerp.bonaveeict.com.ng",
        "demo_label": "LIVE SYSTEM"
    },
    {
        "id": "assomate",
        "badge": "Live SaaS Platform",
        "title": "AssoMate",
        "subtitle": "Founder & Lead Developer | 2026 - Present | Live SaaS Platform",
        "url": "https://assomate.bonaveeict.com.ng",
        "description": (
            "Multi-tenant association management platform for town unions, churches, alumni bodies, cooperatives, and professional bodies worldwide. "
            "Handles member onboarding, dues and finance tracking, meetings, real-time chat, and secure electronic elections, "
            "with executive role templates tailored to each association type."
        ),
        "highlights": [
            "95 API routes across a 32-table PostgreSQL schema (25 per-tenant tables + 7 shared tables) isolating tenant data per association",
            "Electronic elections with dual-layer double-vote prevention: Redis atomic locks plus database unique constraints, with live result polling",
            "Invite-link and bulk Excel/CSV member onboarding, manual dues payment with receipt upload and treasurer approval, and association-type executive templates",
            "Video meetings powered by Jitsi with automatic attendance tracking on join and leave, plus real-time DM/group chat via Socket.io",
            "Stack: Next.js 14, TypeScript, React 18, Tailwind CSS, PostgreSQL, Redis, Socket.io, Jitsi, Resend, UploadThing, Render"
        ],
        "image": "images/project-assomate.jpg",
        "stack": "Next.js 14, TypeScript, React 18, Tailwind CSS, PostgreSQL, Redis, Socket.io, Jitsi, Resend, UploadThing, Render",
        "specs": [
            {"label": "App Architecture", "value": "Next.js, TypeScript, Tailwind CSS, Socket.io, Jitsi"},
            {"label": "Data & Backend", "value": "PostgreSQL (32 tables: 25 per-tenant + 7 shared), Redis"},
            {"label": "Auth & Hosting", "value": "JWT, bcrypt, OTP 2FA, Render (assomate.bonaveeict.com.ng)"}
        ],
        "demo_url": "https://assomate.bonaveeict.com.ng",
        "demo_label": "LIVE SYSTEM",
        "source_url": None
    },
    {
        "id": "bcm-portfolio",
        "badge": "Personal Project",
        "title": "Portfolio",
        "subtitle": "Personal Project",
        "url": "https://portfolio.bonaveeict.com.ng",
        "description": (
            "Built a Docker-ready personal portfolio website showcasing engineering projects, interactive architecture, and technical competencies."
        ),
        "highlights": [
            "Built a personal portfolio website showcasing engineering projects, interactive architecture, and technical competencies",
            "Designed a responsive, PWA-ready frontend with clear project documentation and links to live systems and source code",
            "Containerized the application with Docker for reproducible local development; deployed production hosting on Vercel.",
            "Stack: Python, Flask, React 18, AJAX, Redis, Tailwind CSS, Jinja2, Docker, Vercel"
        ],
        "image": "images/project-erp.jpg",
        "stack": "Python, Flask, React 18, AJAX, Redis, Tailwind CSS, Jinja2, Docker, Vercel",
        "specs": [
            {"label": "Core Engine", "value": "Python 3, Flask (WSGI), Jinja2 Templates"},
            {"label": "Dynamic Client UI", "value": "React 18, AJAX (Asynchronous Fetch), Tailwind CSS"},
            {"label": "Caching & Deploy", "value": "Redis (In-Memory Telemetry & Rate-Limiting), Docker, Vercel"}
        ],
        "demo_url": "https://portfolio.bonaveeict.com.ng",
        "demo_label": "LIVE DEMO",
        "source_url": "https://github.com/bonaventurechinoso-code/portfolio"
    }
]

EDUCATION = [
    {
        "id": "hnd",
        "badge": "HIGHER NATIONAL DIPLOMA",
        "badge_style": "border-primary/40 text-primary bg-primary/10",
        "status": "Computer Science",
        "year": "2022",
        "title": "Higher National Diploma (HND), Computer Science",
        "institution": "Federal Polytechnic Oko",
        "line": "Higher National Diploma (HND), Computer Science — Federal Polytechnic Oko (2022)",
        "description": (
            "Advanced coursework in software engineering, database management systems, "
            "systems analysis, algorithms, and distributed computing."
        ),
        "tags": ["Systems Analysis", "Database Systems", "Algorithms", "Software Engineering"]
    },
    {
        "id": "nd",
        "badge": "NATIONAL DIPLOMA",
        "badge_style": "border-secondary/40 text-secondary bg-secondary/10",
        "status": "Computer Science",
        "year": "2018",
        "title": "National Diploma (ND), Computer Science",
        "institution": "Federal Polytechnic Oko",
        "line": "National Diploma (ND), Computer Science — Federal Polytechnic Oko (2018)",
        "description": (
            "Comprehensive foundation in computer programming, computational logic, "
            "data structures, and computer architecture."
        ),
        "tags": ["Programming", "Data Structures", "Computer Logic", "Operating Systems"]
    },
    {
        "id": "diploma",
        "badge": "PROFESSIONAL DIPLOMA",
        "badge_style": "border-tertiary/40 text-tertiary bg-tertiary/10",
        "status": "Software Engineering",
        "year": "2026",
        "title": "Diploma, Software Engineering",
        "institution": "SEDI, Nwafor Orizu College of Education, Nsugbe",
        "line": "Diploma, Software Engineering — SEDI, Nwafor Orizu College of Education, Nsugbe (2026)",
        "description": (
            "Intensive hands-on professional immersion in full-stack software development, modern application architecture, "
            "and production coding standards."
        ),
        "tags": ["Software Engineering", "Full-Stack Development", "Application Design"]
    }
]

SOCIAL_LINKS = [
    {
        "id": "email",
        "title": "Official Email",
        "value": "bonaventure.chinoso@gmail.com",
        "href": "mailto:bonaventure.chinoso@gmail.com",
        "icon": "mail",
        "icon_bg": "bg-primary-container/10 text-primary-container",
        "action_icon": "arrow_forward"
    },
    {
        "id": "phone",
        "title": "Phone / WhatsApp",
        "value": "+234 810 703 8909",
        "href": "tel:+2348107038909",
        "icon": "call",
        "icon_bg": "bg-[#0bda57]/10 text-[#0bda57]",
        "action_icon": "call"
    },
    {
        "id": "linkedin",
        "title": "LinkedIn Profile",
        "value": "bonaventure-mabia-b82183177",
        "href": "https://linkedin.com/in/bonaventure-mabia-b82183177",
        "icon": "badge",
        "icon_bg": "bg-primary-container/10 text-primary-container",
        "action_icon": "open_in_new"
    },
    {
        "id": "github",
        "title": "GitHub Profile",
        "value": "@bonaventurechinoso-code",
        "href": "https://github.com/bonaventurechinoso-code",
        "icon": "terminal",
        "icon_bg": "bg-surface-container-highest text-white",
        "action_icon": "open_in_new"
    },
    {
        "id": "website",
        "title": "School ERP (Live Product)",
        "value": "schoolerp.bonaveeict.com.ng",
        "href": "https://schoolerp.bonaveeict.com.ng",
        "icon": "language",
        "icon_bg": "bg-primary-container/10 text-primary-container",
        "action_icon": "open_in_new"
    }
]
