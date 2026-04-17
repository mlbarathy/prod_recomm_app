import importlib.util
import sys
from pathlib import Path

# Get root directory
ROOT = Path(__file__).resolve().parent.parent

# Path to app.py
app_path = ROOT / "app.py"

spec = importlib.util.spec_from_file_location("app_module", app_path)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

app = module.app