import os
import sys
from flask import request, redirect
from jinja2 import FileSystemLoader

# Add project root directory to sys.path
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

# Import the existing Flask app instance from root app.py
from app import app

# Ensure Flask and Jinja resolve template and static directories from project root
templates_dir = os.path.join(root_dir, "templates")
static_dir = os.path.join(root_dir, "static")

app.root_path = root_dir
app.template_folder = templates_dir
app.static_folder = static_dir

# Update Jinja template loader so Flask finds all templates seamlessly
app.jinja_loader = FileSystemLoader(templates_dir)
if hasattr(app, "jinja_env"):
    app.jinja_env.loader = FileSystemLoader(templates_dir)


class VercelPathFixMiddleware:
    """
    WSGI Middleware for Vercel Serverless Function deployment.

    When Vercel rewrites routes to /api/index, the WSGI PATH_INFO is passed as
    '/api/index', which normally causes Flask to return a 404 because no route
    matches '/api/index'.

    This middleware:
    1. Extracts the true requested URL path from Vercel's rewrite headers
       (HTTP_X_MATCHED_PATH, HTTP_X_FORWARDED_URI, HTTP_X_ORIGINAL_URL).
    2. Rewrites PATH_INFO to the actual user-requested path (e.g. /, /work, /resume).
    3. Strips '/api/index' prefix when subpaths are forwarded.
    4. Separates query parameters into QUERY_STRING if present.
    """

    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        path_info = environ.get("PATH_INFO", "")
        matched_path = (
            environ.get("HTTP_X_MATCHED_PATH")
            or environ.get("HTTP_X_FORWARDED_URI")
            or environ.get("HTTP_X_ORIGINAL_URL")
        )

        # Case 1: Vercel rewrote request to /api/index or /api/index/
        if path_info in ("/api/index", "/api/index/"):
            if matched_path and matched_path not in ("/api/index", "/api/index/"):
                raw_path = matched_path
            else:
                raw_path = "/"

            if "?" in raw_path:
                p, qs = raw_path.split("?", 1)
                environ["PATH_INFO"] = p
                if not environ.get("QUERY_STRING"):
                    environ["QUERY_STRING"] = qs
            else:
                environ["PATH_INFO"] = raw_path

        # Case 2: Subpaths forwarded as /api/index/<path>
        elif path_info.startswith("/api/index/"):
            rest = path_info[len("/api/index"):]
            environ["PATH_INFO"] = rest if rest.startswith("/") else f"/{rest}"

        return self.wsgi_app(environ, start_response)


# Apply WSGI path fix middleware
app.wsgi_app = VercelPathFixMiddleware(app.wsgi_app)


# Fallback endpoint route for /api/index in case middleware is bypassed
@app.route("/api/index", methods=["GET", "POST"])
@app.route("/api/index/", methods=["GET", "POST"])
def vercel_index_endpoint():
    """Explicit Flask route handler for /api/index to guarantee no 404."""
    matched = request.headers.get("x-matched-path")
    if matched and matched not in ("/api/index", "/api/index/", "/"):
        return redirect(matched)
    return app.view_functions["index"]()
