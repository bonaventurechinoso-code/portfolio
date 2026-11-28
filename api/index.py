import os
import sys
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

    When Vercel rewrites routes to /api/index?__vercel_route=/<path>, the WSGI
    PATH_INFO is passed as '/api/index'. This middleware:
    1. Extracts the true requested path from __vercel_route query param or
       Vercel's rewrite headers (HTTP_X_MATCHED_PATH, HTTP_X_FORWARDED_URI, etc.).
    2. Rewrites PATH_INFO to the actual user-requested path (e.g. /, /resume, /api/contact).
    3. Cleans __vercel_route from QUERY_STRING so it doesn't pollute application args.
    4. Strips '/api/index' prefix when subpaths are forwarded.
    """

    def __init__(self, wsgi_app):
        self.wsgi_app = wsgi_app

    def __call__(self, environ, start_response):
        path_info = environ.get("PATH_INFO", "")
        qs = environ.get("QUERY_STRING", "")

        target_route = None

        # 1. Extract target route from __vercel_route in query string
        if "__vercel_route=" in qs:
            from urllib.parse import parse_qs, unquote
            parsed = parse_qs(qs, keep_blank_values=True)
            if "__vercel_route" in parsed and parsed["__vercel_route"]:
                raw_target = unquote(parsed["__vercel_route"][0])
                target_route = raw_target
                # Clean __vercel_route from QUERY_STRING
                remaining_params = [
                    param for param in qs.split("&")
                    if param and not param.startswith("__vercel_route=")
                ]
                environ["QUERY_STRING"] = "&".join(remaining_params)

        # 2. Fall back to Vercel headers if __vercel_route was not present
        if not target_route or target_route in ("/api/index", "/api/index/"):
            for header_key in (
                "HTTP_X_MATCHED_PATH",
                "HTTP_X_FORWARDED_URI",
                "HTTP_X_ORIGINAL_URL",
                "HTTP_X_NOW_ROUTE_MATCHES",
                "HTTP_X_VERCEL_MATCHED_PATH",
            ):
                val = environ.get(header_key)
                if val and val not in ("/api/index", "/api/index/"):
                    target_route = val
                    break

        # 3. Apply target route if path_info is /api/index
        if path_info in ("/api/index", "/api/index/"):
            if target_route and target_route not in ("/api/index", "/api/index/"):
                raw_path = target_route
            else:
                raw_path = "/"

            if not raw_path.startswith("/"):
                raw_path = "/" + raw_path

            # Clean duplicate slashes
            while raw_path.startswith("//"):
                raw_path = raw_path[1:]

            if "?" in raw_path:
                p, extra_qs = raw_path.split("?", 1)
                environ["PATH_INFO"] = p
                cur_qs = environ.get("QUERY_STRING", "")
                environ["QUERY_STRING"] = f"{cur_qs}&{extra_qs}" if cur_qs else extra_qs
            else:
                environ["PATH_INFO"] = raw_path

        # 4. Handle subpaths forwarded as /api/index/<path>
        elif path_info.startswith("/api/index/"):
            rest = path_info[len("/api/index"):]
            environ["PATH_INFO"] = rest if rest.startswith("/") else f"/{rest}"

        return self.wsgi_app(environ, start_response)


# Apply WSGI path fix middleware for Vercel Serverless Function execution
app.wsgi_app = VercelPathFixMiddleware(app.wsgi_app)
