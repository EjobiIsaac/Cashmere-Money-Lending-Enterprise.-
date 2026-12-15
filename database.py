import os
import json
import socket
import sqlite3
import datetime
import threading
import urllib.request
from pathlib import Path

APP_DIR = Path(os.getenv("APPDATA") or Path.home()) / "SavvySoft" / "CASHMERE"
DB_PATH = APP_DIR / "cashmere.db"
BACKUP_DIR = Path.home() / "Documents" / "Cashmere_Backups"

DEFAULT_STATE = {
    "clients": [],
    "loans": [],
    "repays": [],
    "history": [],
    "settings": {
        "company": "CASHMERE MONEY LENDING",
        "phone": "0770960837",
        "manager": "Isaac Savvy",
        "pass": "1234",
        "cloudUrl": ""
    }
}

def _init_db():
    APP_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS app_store ("
            "store_key TEXT PRIMARY KEY, "
            "payload TEXT NOT NULL, "
            "updated_at TEXT NOT NULL)"
        )
        conn.commit()

def load_all():
    _init_db()
    state = json.loads(json.dumps(DEFAULT_STATE))
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute("SELECT store_key, payload FROM app_store").fetchall()
        for k, val in rows:
            if k in state:
                try:
                    state[k] = json.loads(val)
                except Exception:
                    pass
    return state
def _has_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2).close()
        return True
    except Exception:
        return False

def _push_cloud_backup(cloud_url, payload_dict, machine_id):
    if not cloud_url or not _has_internet():
        return
    try:
        body = json.dumps({
            "product": "CASHMERE",
            "machine_id": machine_id,
            "timestamp": datetime.datetime.now().isoformat(),
            "data": payload_dict
        }).encode("utf-8")
        req = urllib.request.Request(
            cloud_url.strip(),
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        urllib.request.urlopen(req, timeout=8).close()
    except Exception:
        pass

def save_all(state, machine_id=""):
    _init_db()
    now = datetime.datetime.now().isoformat()
    with sqlite3.connect(DB_PATH) as conn:
        for k in ["clients", "loans", "repays", "history", "settings"]:
            if k in state:
                conn.execute(
                    "INSERT OR REPLACE INTO app_store (store_key, payload, updated_at) VALUES (?, ?, ?)",
                    (k, json.dumps(state[k]), now)
                )
        conn.commit()

    # Auto-save daily + latest JSON backup to Documents\Cashmere_Backups
    try:
        today_str = datetime.date.today().isoformat()
        latest_file = BACKUP_DIR / "Cashmere_AutoBackup_LATEST.json"
        daily_file = BACKUP_DIR / f"Cashmere_AutoBackup_{today_str}.json"
        raw = json.dumps(state, indent=2)
        latest_file.write_text(raw, encoding="utf-8")
        daily_file.write_text(raw, encoding="utf-8")
    except Exception:
        pass

    # Silent cloud sync (Flask API or Google Drive Apps Script URL) when online
    cloud_url = (state.get("settings") or {}).get("cloudUrl", "")
    if cloud_url:
        t = threading.Thread(
            target=_push_cloud_backup,
            args=(cloud_url, state, machine_id),
            daemon=True
        )
        t.start()

    return True
  
