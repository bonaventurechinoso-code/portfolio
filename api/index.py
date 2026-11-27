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
