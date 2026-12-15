# Cashmere Money Lending — Desktop Enterprise Edition

**Developed by Savvy-soft Technologies (Seeta, Uganda)**  
Support & Licensing: **+256 770 960 837 / +256 702 788 215**

---

## Key Features
* **Complete Loan & Client Management:** Tracks borrowers, NINs, guarantors, collateral, interest calculations, and repayments.
* **Built-in Borrower Credit Scoring:** Automatically scores clients (`NEW`, `TRUSTED`, `CAREFUL`, `RISKY`) based on repayment history and overdue days.
* **Cashbook, Profit & Excel Reports:** Live running cash balance (`Cash`, `Mobile Money`, `Bank`), overdue WhatsApp reminders, and one-click `.csv` Excel exports.
* **SQLite Database + Auto Backups:** Stores all records in `%APPDATA%\SavvySoft\CASHMERE\cashmere.db`, saves automatic daily backups to `Documents\Cashmere_Backups\`, and syncs silently to a Flask or Google Drive webhook when online.
* **Hardware-Locked Licensing & Crash Guard:** Protected by `savvy_license.py` (`SAVVY-CASHMERE-...`) and `savvy_guard.py`.

---

## Repository Structure
* `main.py` — PyWebView desktop launcher, Windows file-save dialogs, and license bridge.
* `index.html` — Cashmere user interface, credit scoring engine, and reporting views.
* `database.py` — SQLite persistence, local folder auto-backup, and cloud webhook sync.
* `savvy_license.py` — Offline HMAC-SHA256 activation (`PRODUCT_CODE = "CASHMERE"`).
* `savvy_guard.py` — Global crash catcher and error logger (`~/SavvySoft_Logs/`).
* `cashmere_icon.png` — Application & installer shield icon.
* `installer.iss` — Inno Setup script that builds `Cashmere_Setup.exe` with an automatic Desktop shortcut.
* `.github/workflows/build.yml` — Automated Windows build and permanent GitHub Release publisher.

---

## Building the Windows Installer (`Cashmere_Setup.exe`)
1. Go to **Settings → Secrets and variables → Actions** in this repository.
2. Add a repository secret named **`MASTER_SECRET`** matching your `savvy_keygen.html` secret.
3. Push to `main` (or trigger **Build Cashmere Windows Installer** under the **Actions** tab).
4. Download the permanent **`Cashmere_Setup.exe`** installer from the **Releases** section on the right side of the repository.

---

## Client Installation & Activation
1. Run **`Cashmere_Setup.exe`** on the client's Windows PC (automatically creates a Desktop shortcut).
2. Open Cashmere to view the 12-character **Machine ID** (starts with a 14-day free trial).
3. Generate an activation key in **`savvy_keygen.html`** under **Cashmere (Money Lending)** and paste it into the license screen.
4. 
