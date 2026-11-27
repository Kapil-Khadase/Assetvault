import importlib.util
import os
import site
import sys


def _ensure_project_venv(root_dir: str) -> None:
    """Attach the project .venv site-packages when invoked from a compatible system Python."""
    if sys.prefix != sys.base_prefix:
        return
    if importlib.util.find_spec("flask") and importlib.util.find_spec("jwt"):
        return

    venv_dir = os.path.join(root_dir, ".venv")
    pyvenv_cfg = os.path.join(venv_dir, "pyvenv.cfg")
    expected_minor = [str(sys.version_info.major), str(sys.version_info.minor)]
    if os.path.isfile(pyvenv_cfg):
        with open(pyvenv_cfg, "r", encoding="utf-8", errors="ignore") as cfg:
            for line in cfg:
                key, sep, ver = line.partition("=")
                if sep and key.strip() in {"version", "version_info"}:
                    if ver.strip() and ver.strip().split(".")[:2] != expected_minor:
                        return
                    break

    minor_str = ".".join(expected_minor)
    candidates = [
        os.path.join(venv_dir, "Lib", "site-packages"),
        os.path.join(venv_dir, "lib", f"python{minor_str}", "site-packages"),
    ]
    for site_dir in candidates:
        if os.path.isdir(site_dir) and site_dir not in sys.path:
            site.addsitedir(site_dir)
            break


# Ensure backend directory and project dependencies are on python search path
current_dir = os.path.abspath(os.path.dirname(__file__))
_ensure_project_venv(current_dir)
backend_dir = os.path.join(current_dir, "backend")
sys.path.insert(0, backend_dir)

from database import init_db
from seed_data import seed_database
from services.market_data_service import sync_live_market_rates
from app import app

if __name__ == "__main__":
    print("==================================================")
    print("  [*] AssetVault - Physical Asset Valuation System  ")
    print("==================================================")
    print("Initializing SQLite Relational Database...")
    init_db()
    print("Seeding initial database state & sample holdings...")
    seed_database()
    print("Synchronizing real-time market spot rates...")
    try:
        synced = sync_live_market_rates()
        if synced:
            print(f"  [OK] Live rates ready (Gold 24K: INR {synced.get('GOLD_24K', 'N/A')}/g)")
    except Exception as e:
        print(f"  [!] Live rate sync fallback to cache: {e}")
    print("\nStarting AssetVault Web Server on http://127.0.0.1:5000")
    print("Press CTRL+C to terminate.")
    print("==================================================")
    app.run(host="127.0.0.1", port=5000, debug=True)