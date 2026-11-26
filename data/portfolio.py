"""
Portfolio Data Source
Bonaventure Chinonso Mabia - Full-Stack Software Engineer
"""

PROFILE = {
    "name": "Bonaventure Chinonso Mabia",
    "name_caps": "BONAVENTURE CHINONSO MABIA",
    "title": "Full-Stack Software Engineer",
    "avatar": "images/bonaventure-passport.jpg",
    "location": "Awka, Anambra State, Nigeria",
    "phone": "+234 810 703 8909",
    "email": "bonaventure.chinoso@gmail.com",
    "linkedin": "http://linkedin.com/in/bonaventure-mabia-b82183177",
    "website": "http://bonaveeict.com.ng",
    "github": "http://github.com/bonaventurechinoso-code",
    "github_username": "bonaventurechinoso-code",
    "availability_status": "AVAILABLE FOR HIGH-IMPACT SOFTWARE ENGINEERING ROLES",
    "availability_badge": "READY FOR HIRE",
    "hero_bio": (
        "Software Engineer based in Awka. IT Assistant at AIRS since 2019 and Founder of BonaveeICT. "
        "Builder of School ERP — multi-tenant platform for staff and student lifecycle management."
    ),
    "summary": (
        "Software Engineer based in Awka. IT Assistant at AIRS since 2019 and Founder of BonaveeICT. "
        "Builder of School ERP — multi-tenant platform for staff and student lifecycle management."
    ),
    "timezone": "WAT / UTC+1 · Flexible Remote Overlap",
    "availability_description": (
        "Available for full-time engineering roles, high-impact remote distributed teams, "
        "and software engineering engagements with full timezone overlap adaptability."
    ),
    "architecture_highlights": [
        {
            "tag": "ARCHITECTURE",
            "title": "100% SOLID",
            "subtitle": "Clean Code & Domain Design",
            "icon": "verified",
            "status_icon": "check_circle"
        },
        {
            "tag": "CORE STACK",
            "title": "Full-Stack Polyglot",
            "subtitle": "TypeScript, Python, Java, React",
            "icon": "terminal",
            "status_icon": "integration_instructions"
        },
        {
            "tag": "INFRASTRUCTURE",
            "title": "DevOps & Cloud",
            "subtitle": "Docker, Linux & Redis Pipelines",
            "icon": "deployed_code",
            "status_icon": "published_with_changes"
        }
    ]
}

WORK_EXPERIENCE = [
    {
        "id": "bonaveeict",
        "role": "Founder & Software Engineer",
        "company": "BonaveeICT",
        "location": "Awka",
        "period": "2023 — Present",
        "title": "Founder & Software Engineer — BonaveeICT | Awka | 2023 — Present",
        "description": "Founder and software engineer. Lead architecture and development of enterprise web applications and builder of School ERP — multi-tenant platform for staff and student lifecycle management."
    },
    {
        "id": "airs",
        "role": "IT Assistant",
        "company": "AIRS",
        "location": "Awka",
        "period": "2019 — 2026",
        "title": "IT Assistant — AIRS | Awka | 2019 — 2026",
        "description": "IT support, enterprise systems assistance, database records maintenance, and technical infrastructure operations."
    }
]

CORE_SKILLS = [
    "TypeScript",
    "JavaScript",
    "Python",
    "Java",
    "HTML",
    "CSS",
    "React",
    "Next.js",
    "Django",
    "Flask",
    "Node.js",
    "Express.js",
    "PostgreSQL",
    "SQL",
    "Redis",
    "Docker",
    "Git",
    "Linux",
    "PWA"
]

SKILLS = [
    {
        "id": "frontend",
        "category": "Front-End",
        "subtitle": "Client Architecture & Modern UI",
        "badge": "FRONTEND",
        "icon": "web",
        "skills": [
            "TypeScript",
            "JavaScript",
            "React",
            "Next.js",
            "HTML",
            "CSS",
            "PWA"
        ]
    },
    {
        "id": "backend",
        "category": "Back-End & Databases",
        "subtitle": "APIs, Frameworks & Data Stores",
        "badge": "BACKEND",
        "icon": "dns",
        "skills": [
            "Python",
            "Java",
            "Django",
            "Flask",
            "Node.js",
            "Express.js",
            "PostgreSQL",
            "SQL",
            "Redis"
        ]
    },
    {
        "id": "devops",
        "category": "DevOps & Systems",
        "subtitle": "Containers, VCS & OS",
        "badge": "DEVOPS",
        "icon": "settings_suggest",
        "skills": [
            "Docker",
            "Git",
            "Linux"
        ]
    }
]

PROJECTS = [
    {
        "id": "school-erp",
        "badge": "Multi-Tenant Platform",
        "title": "School ERP (bonaveeict.com.ng)",
        "description": (
            "Multi-tenant platform for staff and student lifecycle management. "
            "Handles student admission and enrollment, course registry, grading and GPA, "
            "and staff records across multiple institutions."
        ),
        "image": "images/project-portal.jpg",
        "specs": [
            {"label": "Architecture", "value": "Multi-tenant, Multi-tier"},
            {"label": "Back-End", "value": "Java, Python, SQL"},
            {"label": "Front-End", "value": "React, PWA, HTML/CSS"}
        ],
        "demo_url": "http://bonaveeict.com.ng",
        "demo_label": "LIVE DEMO"
    },
    {
        "id": "bcm-portfolio",
        "badge": "Portfolio & Systems",
        "title": "Portfolio",
        "description": (
            "Personal portfolio website engineered with Python/Flask backend, React 18 interactive components, "
            "asynchronous AJAX data pipelines, and Redis caching."
        ),
        "image": "images/project-erp.jpg",
        "specs": [
            {"label": "Back-End", "value": "Python, Flask, Redis"},
            {"label": "Front-End", "value": "React 18, AJAX, HTML, CSS"}
        ],
        "demo_url": "/",
        "demo_label": "LIVE DEMO",
        "source_url": "http://github.com/bonaventurechinoso-code/portfolio"
    }
]

EDUCATION = [
    {
        "id": "hnd",
        "badge": "HIGHER NATIONAL DIPLOMA",
        "badge_style": "border-primary/40 text-primary bg-primary/10",
        "status": "Second Class Lower",
        "title": "HND Computer Science",
        "institution": "Federal Polytechnic Oko",
        "grade": "Second Class Lower",
        "line": "HND Computer Science — Federal Polytechnic Oko | Second Class Lower",
        "description": (
            "Advanced coursework in software engineering, database management systems, "
            "systems analysis, algorithms, and networking."
        ),
        "tags": ["Systems Analysis", "Database Systems", "Algorithms", "Software Engineering"]
    },
    {
        "id": "nd",
        "badge": "NATIONAL DIPLOMA",
        "badge_style": "border-secondary/40 text-secondary bg-secondary/10",
        "status": "Completed",
        "title": "ND Computer Science",
        "institution": "Federal Polytechnic Oko",
        "line": "ND Computer Science — Federal Polytechnic Oko",
        "description": (
            "Comprehensive foundation in computer programming, computational logic, "
            "data structures, and computer systems."
        ),
        "tags": ["Programming", "Data Structures", "Computer Logic", "Operating Systems"]
    },
    {
        "id": "diploma",
        "badge": "PROFESSIONAL DIPLOMA",
        "badge_style": "border-tertiary/40 text-tertiary bg-tertiary/10",
        "status": "Completed",
        "title": "Diploma Software Engineering",
        "institution": "SEDI, Nwafor Orizu College of Education, Nsugbe",
        "line": "Diploma Software Engineering — SEDI, Nwafor Orizu College of Education, Nsugbe",
        "description": (
            "Hands-on professional immersion in full-stack software development, modern application architecture, "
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
        "href": "http://linkedin.com/in/bonaventure-mabia-b82183177",
        "icon": "badge",
        "icon_bg": "bg-primary-container/10 text-primary-container",
        "action_icon": "open_in_new"
    },
    {
        "id": "github",
        "title": "GitHub Profile",
        "value": "@bonaventurechinoso-code",
        "href": "http://github.com/bonaventurechinoso-code",
        "icon": "terminal",
        "icon_bg": "bg-surface-container-highest text-white",
        "action_icon": "open_in_new"
    },
    {
        "id": "website",
        "title": "Official Website",
        "value": "bonaveeict.com.ng",
        "href": "http://bonaveeict.com.ng",
        "icon": "language",
        "icon_bg": "bg-primary-container/10 text-primary-container",
        "action_icon": "open_in_new"
    }
]
