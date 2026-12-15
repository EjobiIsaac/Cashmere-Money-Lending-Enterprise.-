import os
import sys
import json
import webbrowser
from pathlib import Path
import webview

from savvy_guard import install_crash_guard
install_crash_guard("Cashmere")

import savvy_license
import database


def _resource_path(rel_path):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel_path)


class CashmereAPI:
    def get_license(self):
        return savvy_license.check_license()

    def activate_license(self, key):
        ok = savvy_license.activate_key(key)
        return {"ok": ok, "license": savvy_license.check_license()}

    def load_data(self):
        return database.load_all()

    def save_data(self, state):
        mid = savvy_license.get_machine_id()
        return database.save_all(state, machine_id=mid)

    def open_url(self, url):
        webbrowser.open(url)
        return True

    def save_file(self, filename, content):
        try:
            downloads = Path.home() / "Downloads"
            downloads.mkdir(parents=True, exist_ok=True)
            win = webview.windows[0] if webview.windows else None
            if win:
                result = win.create_file_dialog(
                    webview.SAVE_DIALOG,
                    directory=str(downloads),
                    save_filename=filename
                )
                if result:
                    target = result[0] if isinstance(result, (list, tuple)) else result
                    Path(target).write_text(content, encoding="utf-8-sig")
                    return {"ok": True, "path": str(target)}
                return {"ok": False, "cancelled": True}
            fallback = downloads / filename
            fallback.write_text(content, encoding="utf-8-sig")
            return {"ok": True, "path": str(fallback)}
        except Exception as e:
            return {"ok": False, "error": str(e)}


if __name__ == "__main__":
    api = CashmereAPI()
    html_file = _resource_path("index.html")
    storage_dir = str(Path(os.getenv("APPDATA") or Path.home()) / "SavvySoft" / "CASHMERE" / "webcache")
    Path(storage_dir).mkdir(parents=True, exist_ok=True)

    window = webview.create_window(
        "Cashmere Money Lending — Savvy-soft Technologies",
        url=Path(html_file).as_uri(),
        js_api=api,
        width=1050,
        height=720,
        min_size=(420, 620)
    )
    webview.start(private_mode=False, storage_path=storage_dir)
      
