
import os
import sys
import urllib.parse
from datetime import datetime
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, Response, send_file, send_from_directory
from config import Config
from data.portfolio import PROFILE, SKILLS, PROJECTS, EDUCATION, SOCIAL_LINKS, WORK_EXPERIENCE, CORE_SKILLS, SKILLS_CATEGORIZED
import cache
from mailer import send_contact_email, is_email_provider_configured, DEFAULT_RECIPIENT

sys.dont_write_bytecode = True


def create_app(config_class=Config):
    """Application factory for the Flask Portfolio Engine."""
    base_dir = os.path.abspath(os.path.dirname(__file__))
    static_dir = os.path.join(base_dir, "static")
    templates_dir = os.path.join(base_dir, "templates")
    app = Flask(__name__, static_folder=static_dir, template_folder=templates_dir)
    app.config.from_object(config_class)

    # -------------------------------------------------------------------------
    # Route: GET /
    # -------------------------------------------------------------------------
    @app.route("/", methods=["GET"])
    def index():
        """Serve main portfolio page populated with dynamic Python data."""
        cache.increment_views()
        telemetry = cache.get_telemetry_stats()
        return render_template(
            "index.html",
            profile=PROFILE,
            skills=SKILLS,
            core_skills=CORE_SKILLS,
            work_experience=WORK_EXPERIENCE,
            projects=PROJECTS,
            education=EDUCATION,
            social_links=SOCIAL_LINKS,
            telemetry=telemetry
        )

    # -------------------------------------------------------------------------
    # Route: GET /health
    # -------------------------------------------------------------------------
    @app.route("/health", methods=["GET"])
    def health():
        """Health check endpoint for service monitoring."""
        return jsonify({
            "status": "ok",
            "redis": cache.is_redis_available(),
            "email_configured": is_email_provider_configured(),
            "telemetry": cache.get_telemetry_stats()
        })

    # -------------------------------------------------------------------------
    # Route: GET /favicon.ico
    # -------------------------------------------------------------------------
    @app.route("/favicon.ico", methods=["GET"])
    def favicon():
        """Serve favicon icon to prevent 404 in browser console."""
        return app.send_static_file("images/bonaventure-passport.jpg")

    # -------------------------------------------------------------------------
    # Route: GET /projects, /work, /about
    # -------------------------------------------------------------------------
    @app.route("/projects", methods=["GET"])
    def projects():
        """Route /projects to featured projects section on homepage."""
        return redirect(url_for("index") + "#projects")

    @app.route("/work", methods=["GET"])
    def work():
        """Route /work to featured projects section on homepage."""
        return redirect(url_for("index") + "#projects")

    @app.route("/about", methods=["GET"])
    def about():
        """Route /about to homepage profile section."""
        return redirect(url_for("index") + "#about")

    # -------------------------------------------------------------------------
    # Route: Vercel Serverless Rewrite Handlers (/api/index and /api/index/<path>)
    # -------------------------------------------------------------------------
    @app.route("/api/index", methods=["GET", "POST"])
    @app.route("/api/index/", methods=["GET", "POST"])
    def api_index_handler():
        """Handle Vercel rewrite destination /api/index seamlessly."""
        target_route = (
            request.args.get("__vercel_route")
            or request.headers.get("x-matched-path")
            or request.headers.get("x-forwarded-uri")
            or request.headers.get("x-original-url")
            or request.headers.get("x-vercel-matched-path")
        )
        if target_route and target_route not in ("/api/index", "/api/index/", "/"):
            clean_path = target_route.split("?")[0]
            if not clean_path.startswith("/"):
                clean_path = "/" + clean_path
            while clean_path.startswith("//"):
                clean_path = clean_path[1:]

            if clean_path.startswith("/static/"):
                rel_path = clean_path[len("/static/"):]
                return send_from_directory(app.static_folder, rel_path)
            try:
                adapter = app.url_map.bind("")
                endpoint, args = adapter.match(clean_path, method=request.method)
                if endpoint in app.view_functions and endpoint not in ("api_index_handler", "api_index_subpath_handler"):
                    return app.view_functions[endpoint](**args)
            except Exception:
                pass
        return index()

    @app.route("/api/index/<path:subpath>", methods=["GET", "POST"])
    def api_index_subpath_handler(subpath):
        """Handle Vercel rewrite with subpath forwarding."""
        if subpath.startswith("static/"):
            rel_path = subpath[len("static/"):]
            return send_from_directory(app.static_folder, rel_path)
        target = f"/{subpath}"
        try:
            adapter = app.url_map.bind("")
            endpoint, args = adapter.match(target, method=request.method)
            if endpoint in app.view_functions and endpoint not in ("api_index_handler", "api_index_subpath_handler"):
                return app.view_functions[endpoint](**args)
        except Exception:
            pass
        return index()

    # -------------------------------------------------------------------------
    # AJAX Route: GET /api/stats (Redis Telemetry & Page Views)
    # -------------------------------------------------------------------------
    @app.route("/api/stats", methods=["GET"])
    def api_stats():
        """AJAX endpoint: live Redis-backed visitor count & health telemetry."""
        return jsonify(cache.get_telemetry_stats())

    # -------------------------------------------------------------------------
    # AJAX Route: GET /api/portfolio (Cached Portfolio JSON)
    # -------------------------------------------------------------------------
    @app.route("/api/portfolio", methods=["GET"])
    def api_portfolio():
        """AJAX endpoint: cached portfolio data from Redis."""
        cached_data = cache.cache_get("portfolio_data")
        if cached_data:
            return jsonify(cached_data)

        data = {
            "profile": PROFILE,
            "skills": SKILLS,
            "core_skills": CORE_SKILLS,
            "work_experience": WORK_EXPERIENCE,
            "projects": PROJECTS,
            "education": EDUCATION,
            "social_links": SOCIAL_LINKS,
            "stats": cache.get_telemetry_stats()
        }
        cache.cache_set("portfolio_data", data, timeout=300)
        return jsonify(data)

    # -------------------------------------------------------------------------
    # AJAX Route: POST /api/contact (Asynchronous Contact with Redis Rate-Limit)
    # -------------------------------------------------------------------------
    @app.route("/api/contact", methods=["POST"])
    def api_contact():
        """
        AJAX endpoint for asynchronous contact form submission.
        - Redis rate-limiting (max 5 submissions per 60s per IP)
        - Strict validation
        - Appends to messages.txt & pushes to Redis list
        - Returns structured JSON response
        """
        client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "127.0.0.1").split(",")[0].strip()
        allowed, _remaining = cache.check_rate_limit(client_ip, max_requests=5, window_seconds=60)
        if not allowed:
            return jsonify({
                "success": False,
                "error": "Rate limit reached. Redis protected against rapid submissions. Please wait a minute before submitting again."
            }), 429

        # Support both JSON payload and FormData
        if request.is_json:
            payload = request.get_json(silent=True) or {}
            name = payload.get("name", "").strip()
            email = payload.get("email", "").strip()
            subject = payload.get("subject", "").strip()
            message = payload.get("message", "").strip()
        else:
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            subject = request.form.get("subject", "").strip()
            message = request.form.get("message", "").strip()

        if not name or not email or not message:
            return jsonify({"success": False, "error": "All fields (Name, Email, Message) are required."}), 400

        if "@" not in email or "." not in email:
            return jsonify({"success": False, "error": "Please enter a valid email address."}), 400

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record_dict = {
            "timestamp": timestamp,
            "name": name,
            "email": email,
            "subject": subject if subject else "General Inquiry",
            "message": message,
            "ip": client_ip
        }

        # Save to messages.txt
        record = (
            f"--------------------------------------------------\n"
            f"DATE/TIME: {timestamp}\n"
            f"NAME:      {name}\n"
            f"EMAIL:     {email}\n"
            f"SUBJECT:   {subject if subject else 'N/A'}\n"
            f"MESSAGE:\n{message}\n"
        )
        messages_file = app.config.get("MESSAGES_FILE", "messages.txt")
        try:
            with open(messages_file, "a", encoding="utf-8") as f:
                f.write(record)
        except Exception as e:
            app.logger.error(f"Failed to write to {messages_file}: {e}")

        # Push to Redis recent inquiries list
        cache.record_message(record_dict)

        # Dispatch real transactional email to bonaventure.chinoso@gmail.com
        try:
            email_result = send_contact_email(
                name=name,
                email=email,
                subject=subject,
                message=message,
                client_ip=client_ip
            )
        except Exception as e:
            app.logger.error(f"Error during email dispatch: {e}")
            email_result = {"success": False, "error": str(e), "errors": [str(e)]}

        recipient_email = os.environ.get("CONTACT_RECIPIENT_EMAIL", DEFAULT_RECIPIENT)
        quoted_subject = urllib.parse.quote(f"[Portfolio Inquiry] {subject if subject else 'Message from ' + name}")
        quoted_body = urllib.parse.quote(f"From: {name} ({email})\n\n{message}")
        gmail_url = f"https://mail.google.com/mail/?view=cm&fs=1&to={recipient_email}&su={quoted_subject}&body={quoted_body}"
        mailto_url = f"mailto:{recipient_email}?subject={quoted_subject}&body={quoted_body}"

        if email_result.get("success", False):
            return jsonify({
                "success": True,
                "email_dispatched": True,
                "method": email_result.get("method"),
                "message": "Message Delivered to Inbox! Thank you for getting in touch.",
                "data": {
                    "name": name,
                    "email": email,
                    "timestamp": timestamp,
                    "email_dispatched": True
                }
            }), 200
        else:
            app.logger.warning(f"Email dispatch not completed: {email_result}")
            return jsonify({
                "success": False,
                "email_dispatched": False,
                "message": "Direct transmission required: Automated email service is pending credentials on this host.",
                "notice": email_result.get("notice") or "Email service is awaiting configuration in Vercel environment.",
                "errors": email_result.get("errors", []),
                "gmail_url": gmail_url,
                "mailto_url": mailto_url,
                "data": {
                    "name": name,
                    "email": email,
                    "subject": subject,
                    "message": message,
                    "recipient": recipient_email,
                    "email_dispatched": False
                }
            }), 200

    # -------------------------------------------------------------------------
    # AJAX Route: GET /api/messages (Recent Inquiries via Redis)
    # -------------------------------------------------------------------------
    @app.route("/api/messages", methods=["GET"])
    def api_messages():
        """AJAX endpoint: retrieve live inquiries list from Redis cache."""
        cached_msgs = cache.get_recent_messages_from_cache()
        return jsonify({
            "messages": cached_msgs,
            "count": len(cached_msgs),
            "telemetry": cache.get_telemetry_stats()
        })

    # -------------------------------------------------------------------------
    # Route: POST /contact (Traditional Fallback & AJAX Adapter)
    # -------------------------------------------------------------------------
    @app.route("/contact", methods=["POST"])
    def contact():
        """
        Handle contact submissions with support for traditional and AJAX requests.
        - Validates name, email, and message
        - Checks that email contains '@'
        - Saves submission to messages.txt and Redis
        - Flashes message and redirects or returns JSON for AJAX
        """
        is_ajax = request.is_json or request.headers.get("X-Requested-With") == "XMLHttpRequest"
        if is_ajax:
            return api_contact()

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        # Validation
        if not name or not email or not message:
            flash("All fields (Name, Email, Message) are required.", "error")
            return redirect(url_for("index") + "#contact")

        if "@" not in email or "." not in email:
            flash("Please enter a valid email address.", "error")
            return redirect(url_for("index") + "#contact")

        # Save to messages.txt
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = (
            f"--------------------------------------------------\n"
            f"DATE/TIME: {timestamp}\n"
            f"NAME:      {name}\n"
            f"EMAIL:     {email}\n"
            f"SUBJECT:   {subject if subject else 'N/A'}\n"
            f"MESSAGE:\n{message}\n"
        )

        messages_file = app.config.get("MESSAGES_FILE", "messages.txt")
        try:
            with open(messages_file, "a", encoding="utf-8") as f:
                f.write(record)
        except Exception as e:
            app.logger.error(f"Failed to write to {messages_file}: {e}")
            flash("An error occurred while saving your message. Please try again.", "error")
            return redirect(url_for("index") + "#contact")

        # Push to Redis
        client_ip = request.headers.get("X-Forwarded-For", request.remote_addr or "127.0.0.1").split(",")[0].strip()
        cache.record_message({
            "timestamp": timestamp,
            "name": name,
            "email": email,
            "subject": subject if subject else "General Inquiry",
            "message": message,
            "ip": client_ip
        })

        # Dispatch real transactional email to bonaventure.chinoso@gmail.com
        try:
            email_result = send_contact_email(
                name=name,
                email=email,
                subject=subject,
                message=message,
                client_ip=client_ip
            )
        except Exception as e:
            app.logger.error(f"Error during email dispatch: {e}")
            email_result = {"success": False, "error": str(e)}

        if email_result.get("success", False):
            flash("Message Delivered to Inbox! Thank you for getting in touch. I will get back to you shortly.", "success")
        else:
            flash(f"Inquiry logged to server memory. Note: automated email delivery is awaiting provider credentials. You can also reach Bonaventure directly at {DEFAULT_RECIPIENT}.", "warning")
        return redirect(url_for("index") + "#contact")

    # -------------------------------------------------------------------------
    # Route: GET /messages
    # -------------------------------------------------------------------------
    @app.route("/messages", methods=["GET"])
    def view_messages():
        """Admin view listing all inquiries recorded in messages.txt."""
        messages_file = app.config.get("MESSAGES_FILE", "messages.txt")
        parsed_messages = []

        if os.path.exists(messages_file):
            try:
                with open(messages_file, "r", encoding="utf-8") as f:
                    content = f.read()

                # Parse records separated by hyphens
                raw_entries = content.split("--------------------------------------------------")
                for entry in raw_entries:
                    lines = [line.strip() for line in entry.strip().splitlines() if line.strip()]
                    if not lines:
                        continue
                    
                    data = {"timestamp": "N/A", "name": "Anonymous", "email": "N/A", "subject": "", "message": ""}
                    msg_body_lines = []
                    is_reading_message = False

                    for line in lines:
                        if line.startswith("DATE/TIME:"):
                            data["timestamp"] = line.replace("DATE/TIME:", "").strip()
                        elif line.startswith("NAME:"):
                            data["name"] = line.replace("NAME:", "").strip()
                        elif line.startswith("EMAIL:"):
                            data["email"] = line.replace("EMAIL:", "").strip()
                        elif line.startswith("SUBJECT:"):
                            data["subject"] = line.replace("SUBJECT:", "").strip()
                        elif line.startswith("MESSAGE:"):
                            is_reading_message = True
                        elif is_reading_message:
                            msg_body_lines.append(line)

                    data["message"] = "\n".join(msg_body_lines)
                    parsed_messages.append(data)
            except Exception as e:
                app.logger.error(f"Error reading messages file: {e}")

        return render_template(
            "messages.html",
            profile=PROFILE,
            messages=parsed_messages,
            telemetry=cache.get_telemetry_stats()
        )

    # -------------------------------------------------------------------------
    # Route: GET /resume (Interactive Resume Preview)
    # -------------------------------------------------------------------------
    @app.route("/resume", methods=["GET"])
    def view_resume():
        """Serve the interactive resume preview page with PDF download and sharing."""
        return render_template(
            "resume.html",
            profile=PROFILE,
            skills=SKILLS,
            core_skills=CORE_SKILLS,
            skills_categorized=SKILLS_CATEGORIZED,
            work_experience=WORK_EXPERIENCE,
            projects=PROJECTS,
            education=EDUCATION,
            social_links=SOCIAL_LINKS
        )

    # -------------------------------------------------------------------------
    # Route: GET /resume/pdf (Direct PDF View / Share)
    # -------------------------------------------------------------------------
    @app.route("/resume/pdf", methods=["GET"])
    def view_resume_pdf():
        """Serve the clean ATS PDF resume inline for in-browser viewing and sharing."""
        if request.args.get("format") == "html" or request.args.get("html") == "1":
            return render_template(
                "resume_pdf.html",
                profile=PROFILE,
                skills=SKILLS,
                core_skills=CORE_SKILLS,
                skills_categorized=SKILLS_CATEGORIZED,
                work_experience=WORK_EXPERIENCE,
                projects=PROJECTS,
                education=EDUCATION,
                social_links=SOCIAL_LINKS
            )
        pdf_path = os.path.join(app.root_path, "static", "docs", "Bonaventure_Chinonso_Mabia_Resume.pdf")
        if os.path.exists(pdf_path):
            return send_file(
                pdf_path,
                mimetype="application/pdf",
                as_attachment=False
            )
        return render_template(
            "resume_pdf.html",
            profile=PROFILE,
            skills=SKILLS,
            core_skills=CORE_SKILLS,
            skills_categorized=SKILLS_CATEGORIZED,
            work_experience=WORK_EXPERIENCE,
            projects=PROJECTS,
            education=EDUCATION,
            social_links=SOCIAL_LINKS
        )

    # -------------------------------------------------------------------------
    # Route: GET /download-resume (Downloadable PDF)
    # -------------------------------------------------------------------------
    @app.route("/download-resume", methods=["GET"])
    def download_resume():
        """Serve the official PDF resume file as attachment download."""
        pdf_path = os.path.join(app.root_path, "static", "docs", "Bonaventure_Chinonso_Mabia_Resume.pdf")
        if os.path.exists(pdf_path):
            return send_file(
                pdf_path,
                mimetype="application/pdf",
                as_attachment=True,
                download_name="Bonaventure_Chinonso_Mabia_Resume.pdf"
            )

        # Fallback text format if PDF is unavailable
        resume_text = (
            f"=======================================================\n"
            f"BONAVENTURE CHINONSO MABIA\n"
            f"Full-Stack Software Engineer\n"
            f"Awka, Nigeria (GMT+1) | Open to Remote Worldwide | +234 810 703 8909 | bonaventure.chinoso@gmail.com\n"
            f"Portfolio: https://portfolio.bonaveeict.com.ng | LinkedIn: https://linkedin.com/in/bonaventure-mabia-b82183177 | GitHub: https://github.com/bonaventurechinoso-code\n"
            f"=======================================================\n\n"
            f"PROFESSIONAL SUMMARY:\n"
            f"Software Engineer with experience building and operating full-stack, multi-tenant web applications from design to deployment. "
            f"Strong in backend development, relational and caching databases, and cloud deployments. "
            f"Builder of School ERP, a production multi-tenant platform now onboarded across 5 institutions, deployed on Render.\n\n"
            f"CORE SKILLS:\n"
            f"- Languages: TypeScript, JavaScript, Python, Java, HTML, CSS, SQL\n"
            f"- Frontend & Web: React, Next.js, Tailwind CSS, PWA, Responsive Web Design\n"
            f"- Backend & Frameworks: Node.js, Express.js, Prisma ORM, NextAuth, Django, Flask\n"
            f"- Databases & Caching: PostgreSQL, Redis\n"
            f"- DevOps & Tools: Docker, Git, GitHub, Linux, Render, Vercel, Nginx, CI/CD\n\n"
            f"EXPERIENCE:\n\n"
            f"Founder & Full-Stack Software Engineer — BonaveeICT | Awka (2023 – Present)\n"
            f"- Design and build School ERP, a multi-tenant platform now onboarded across 5 institutions for staff and student lifecycle management\n"
            f"- Architect multi-tenant data isolation and role-based access control to keep each institution's data separate and secure\n"
            f"- Build core modules: admissions, enrollment, courses, attendance, grading, billing / payments via bank transfer, notifications, staff records, and reports\n"
            f"- Automate results computation to reduce manual processing and grading errors for schools\n"
            f"- Build full-stack features across TypeScript and Next.js / React with Node.js, Prisma ORM, PostgreSQL, and Redis\n"
            f"- Deploy and maintain the live production system on Render at https://schoolerp.bonaveeict.com.ng\n"
            f"- Own product requirements, system design, development, testing, and production support end-to-end\n\n"
            f"IT Assistant — Anambra State Internal Revenue Service (AIRS) | Awka (2019 - Present)\n"
            f"- Support internal systems, databases, and records used for revenue operations and taxpayer workflows\n"
            f"- Troubleshoot hardware, software, network, and account issues for internal users and escalate systemic issues\n"
            f"- Maintain data accuracy and documentation for internal processes, systems, and user workflows\n"
            f"- Assist with system setup, user onboarding, and day-to-day IT operations across departments\n\n"
            f"PROJECTS:\n\n"
            f"School ERP — https://schoolerp.bonaveeict.com.ng\n"
            f"Founder & Lead Developer | 2023 – Present | 5 Institutions Onboarded\n"
            f"- Built a multi-tenant School ERP covering admission, enrollment, courses, attendance, grading, billing / payments via bank transfer, notifications, and staff records\n"
            f"- Implemented automated results computation and reporting to replace manual grading workflows\n"
            f"- Implemented tenant isolation and role-based access for administrators, staff, and students\n"
            f"- Delivered a production PWA with responsive UI for desktop and mobile use in low-bandwidth environments\n"
            f"- Stack: TypeScript, Next.js, React, Node.js, Prisma ORM, PostgreSQL, Redis, NextAuth, Tailwind CSS, Render\n\n"
            f"AssoMate — https://assomate.bonaveeict.com.ng\n"
            f"Founder & Lead Developer | 2026 – Present | Live SaaS Platform\n"
            f"- Built a multi-tenant association management SaaS (92 API endpoints) covering members, dues/finance, meetings, announcements, and real-time DM/group chat via Socket.io\n"
            f"- Implemented PostgreSQL schema-per-tenant isolation, provisioning 22 tables per association with seeded executive role templates\n"
            f"- Built electronic elections with dual-layer double-vote prevention: Redis atomic locks plus database unique constraints, with live result polling\n"
            f"- Implemented invite-link and bulk Excel/CSV member onboarding, Jitsi video meetings with auto-attendance, and JWT auth with Super Admin OTP 2FA\n"
            f"- Stack: TypeScript, Next.js 14, React 18, Node.js, PostgreSQL, Redis, Tailwind CSS; deployed on Render\n\n"
            f"Portfolio — https://portfolio.bonaveeict.com.ng | https://github.com/bonaventurechinoso-code/portfolio\n"
            f"Personal Project\n"
            f"- Built a personal portfolio website showcasing engineering projects, interactive architecture, and technical competencies\n"
            f"- Designed a responsive, PWA-ready frontend with clear project documentation and links to live systems and source code\n"
            f"- Containerized the application with Docker for reproducible local development; deployed production hosting on Vercel.\n"
            f"- Stack: Python, Flask, React 18, AJAX, Redis, Tailwind CSS, Jinja2, Docker, Vercel\n\n"
            f"EDUCATION:\n"
            f"- Higher National Diploma (HND), Computer Science — Federal Polytechnic Oko (2022)\n"
            f"- National Diploma (ND), Computer Science — Federal Polytechnic Oko (2018)\n"
            f"- Diploma, Software Engineering — SEDI, Nwafor Orizu College of Education, Nsugbe (2026)\n"
        )
        return Response(
            resume_text,
            mimetype="text/plain",
            headers={"Content-Disposition": "attachment;filename=Bonaventure_Chinonso_Mabia_Resume.txt"}
        )

    # -------------------------------------------------------------------------
    # Error Handlers
    # -------------------------------------------------------------------------
    @app.errorhandler(404)
    def page_not_found(e):
        """Custom 404 error page matching dark theme."""
        # Fallback to index if /api/index prefix triggered an unexpected 404
        if request.path.startswith("/api/index"):
            return index()
        return render_template("404.html", profile=PROFILE), 404

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    host = os.environ.get("HOST", "0.0.0.0")
    print(f">> Python Portfolio Engine running at http://{host}:{port}")
    app.run(host=host, port=port, debug=Config.DEBUG)
