# Bonaventure Chinonso Mabia — Python Portfolio Engine

A modern, high-performance Full-Stack Software & DevOps Engineering portfolio built on **Python, Flask, React 18, AJAX, and Redis**. This project combines server-side reliability with interactive client-side React components, real-time AJAX data pipelines, and high-throughput Redis caching for page view analytics, rate-limiting, and inquiries caching.

---

## 🌐 Live Demo & Production Links

* **Live Production Server (School ERP):** [https://schoolerp.bonaveeict.com.ng](https://schoolerp.bonaveeict.com.ng)
* **GitHub Profile:** [https://github.com/bonaventurechinoso-code](https://github.com/bonaventurechinoso-code)
* **Local Development Engine:** [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## ⚡ Tech Stack Architecture

* **Back-End:** Python 3, Flask, Gunicorn
* **In-Memory Cache & State:** Redis (Page views tracking, contact rate-limiting, and cached portfolio API)
* **Front-End:** React 18 (Interactive Project Explorer, Live Redis Telemetry, Asynchronous Contact Form), Tailwind CSS
* **Asynchronous Communication:** AJAX (Fetch API) with JSON payloads and real-time state feedback
* **Document Engine:** ATS-compliant PDF generation via Chrome Headless

---

## 📁 Project Structure

```
Portfolio/
├── app.py                  # Main Flask application & factory (create_app)
├── cache.py                # Redis caching service with fallback tolerance
├── config.py               # Application configuration (HOST, PORT, SECRET_KEY)
├── requirements.txt        # Pinned Python dependencies (Flask, redis, python-dotenv)
├── README.md               # Setup and architecture documentation
├── .gitignore              # Ignores venv/, __pycache__/, .env, messages.txt, .mypy_cache/
├── .env.example            # Environment variables template
├── data/
│   ├── __init__.py         # Package initialization
│   └── portfolio.py        # Centralized Python data dictionary (profile, skills, projects, education)
├── templates/
│   ├── base.html           # Master layout (React 18 scripts, nav, footer, active section observer)
│   ├── index.html          # Portfolio view with React mount roots & SSR fallbacks
│   ├── resume.html         # Interactive resume preview with PDF download, print & share
│   ├── resume_pdf.html     # ATS-compliant A4 resume template
│   ├── messages.html       # Internal admin console displaying inquiries with Redis telemetry
│   └── 404.html            # Custom dark-theme 404 error page
├── static/
│   ├── css/                # Custom CSS styling
│   ├── js/                 # Custom client-side scripts & React components
│   │   ├── app-react.js    # React 18 interactive components (Telemetry, Search, AJAX Form)
│   │   └── vendor/         # Bundled React 18 & ReactDOM production files
│   ├── docs/               # Official PDF documents (Bonaventure_Chinonso_Mabia_Resume.pdf)
│   └── images/             # Profile passport and project architecture images
└── messages.txt            # Auto-generated log of contact form inquiries (not committed)
```

---

## 🚀 Setup & Execution Guide (Windows)

### 1. Create the Virtual Environment
Open PowerShell in the project directory and create an isolated virtual environment:
```powershell
python -m venv venv
```

### 2. Activate the Virtual Environment
```powershell
.\venv\Scripts\activate
```
*(If script execution is restricted in PowerShell, you can run directly with `.\venv\Scripts\python.exe`)*

### 3. Install Dependencies
Install all required packages strictly inside the virtual environment:
```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables (Optional)
Copy `.env.example` to `.env`:
```powershell
Copy-Item .env.example .env
```
Default configuration binds strictly to `127.0.0.1:5000`.

### 5. Run the Python Engine
```powershell
python app.py
```
Or using the virtual environment directly:
```powershell
.\venv\Scripts\python.exe app.py
```

### 6. Access in Browser
* **Portfolio Home:** [http://127.0.0.1:5000](http://127.0.0.1:5000)
* **Resume Preview & PDF:** [http://127.0.0.1:5000/resume](http://127.0.0.1:5000/resume)
* **Direct PDF View:** [http://127.0.0.1:5000/resume/pdf](http://127.0.0.1:5000/resume/pdf)
* **Health Check API:** [http://127.0.0.1:5000/health](http://127.0.0.1:5000/health)
* **Inquiries Admin Log:** [http://127.0.0.1:5000/messages](http://127.0.0.1:5000/messages)

---

## 🛠️ Routes & Capabilities

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves portfolio with dynamic data, mounted React components, and initial state. |
| `GET` | `/api/stats` | **AJAX / Redis**: Live page views, Redis connection state, and telemetry. |
| `GET` | `/api/portfolio` | **AJAX / Redis**: Cached portfolio data in JSON format (profile, skills, projects). |
| `POST` | `/api/contact` | **AJAX / Redis**: Asynchronous contact submission with Redis IP rate-limiting. |
| `GET` | `/api/messages` | **AJAX / Redis**: Live inquiries feed stored in Redis list. |
| `GET` | `/resume` | Interactive resume preview page with PDF download, link sharing, and print options. |
| `GET` | `/resume/pdf` | ATS-compliant inline PDF resume (pure white `#FFFFFF`, black text `#111111`). |
| `GET` | `/download-resume` | Serves the official vector PDF resume as an attachment download (`Bonaventure_Chinonso_Mabia_Resume.pdf`). |
| `GET` | `/health` | JSON service monitor returning `{"status": "ok", "redis": true}`. |
| `GET` | `/favicon.ico` | Serves favicon icon preventing browser 404 resource errors. |
| `POST` | `/contact` | Validates submitted Name, Email, and Message, appends to `messages.txt` and Redis. |
| `GET` | `/messages` | Private internal admin console displaying inquiries with live Redis status. |
| `*` | `404 Handler` | Catches non-existent routes and renders the dark-theme `404.html`. |

---

## 📝 How to Edit Content (`data/portfolio.py`)

All site content is decoupled from HTML into clean Python data structures in [`data/portfolio.py`](file:///c:/Users/DELL/Desktop/Portfolio/data/portfolio.py):

* **Developer Profile (`PROFILE`):** Change `name`, `title`, `avatar` (`images/bonaventure-passport.jpg`), `hero_bio`, `availability_status`, `email`, and timezone.
* **Skills Matrix (`SKILLS`):** Modify tier categories (`Front-End Tier`, `Back-End & Data`, `DevOps & Infra`) and clean technology skill badges.
* **Featured Projects (`PROJECTS`):** Add, update, or reorder systems (e.g. School ERP, BCM Portfolio), including labels, specs, and repository URLs.
* **Education & Credentials (`EDUCATION`):** Update degrees, institutions, and coursework highlights.
* **Direct Channels (`SOCIAL_LINKS`):** Change links and contact handles for Email, GitHub, and Portfolio.
