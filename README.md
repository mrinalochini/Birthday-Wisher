# 🎂 Automated Birthday Wisher

An automated Python script powered by **GitHub Actions** that checks a CSV list of birthdays every day and automatically sends a personalized birthday email using randomized letter templates.

---

## ✨ Features

- **Zero-Server Automation:** Runs daily on a schedule via GitHub Actions—no need to keep your computer on or pay for cloud hosting.
- **Personalized Messages:** Randomly selects a `.txt` template from `letter_templates/` and replaces `[NAME]` with the recipient's name.
- **Timezone Aware:** Uses `Asia/Kolkata` (IST) so daily birthday checks match local calendar dates rather than UTC server time.
- **Secure Credential Handling:** Reads email credentials from GitHub Repository Secrets via environment variables without exposing passwords in code.

---

## 📁 Project Structure

```text
scheduled-tasks/
├── .github/
│   └── workflows/
│       └── main.yml           # GitHub Actions daily cron schedule & runner config
├── letter_templates/
│   ├── letter_1.txt           # Birthday message template 1 (uses [NAME] placeholder)
│   ├── letter_2.txt           # Birthday message template 2
│   └── letter_3.txt           # Birthday message template 3
├── birthdays.csv              # Contact list with names, emails, and birth dates
├── main.py                    # Core Python script
└── README.md                  # Project documentation
```

---

## 📋 Prerequisites

1. **Python 3.10+** (for `zoneinfo` support and modern `pathlib` syntax)
2. **A Gmail Account** with **2-Step Verification** enabled
3. **A Google App Password** (16-character password generated under *Google Account → Security → App passwords*)

---

## ⚙️ Setup & Configuration

### 1. Format `birthdays.csv`
Ensure your `birthdays.csv` file in the root directory follows this exact header format:

```csv
name,email,year,month,day
Alice,alice@example.com,1998,12,4
Bob,bob@example.com,1995,7,19
```

### 2. Customize `letter_templates/`
Add one or more `.txt` files inside the `letter_templates/` folder. Include the `[NAME]` placeholder wherever you want the recipient's name inserted:

```text
Dear [NAME],

Wishing you a wonderful birthday filled with happiness and great memories!

Best wishes,
Your Name
```

### 3. Configure GitHub Secrets
To keep your login credentials secure, store them as encrypted repository secrets:

1. Open your repository on GitHub and go to **Settings → Secrets and variables → Actions**.
2. Click **New repository secret** and add:
   - **`MY_EMAIL`**: Your full Gmail address (e.g., `yourname@gmail.com`)
   - **`MY_PASSWORD`**: Your 16-character Google App Password (without spaces)

### 4. GitHub Actions Workflow (`.github/workflows/main.yml`)
Ensure your workflow file is configured to install `pandas`, inject your secrets, and run on your desired schedule:

```yaml
name: Daily Birthday Wisher

on:
  schedule:
    # Runs daily at 08:00 AM IST (02:30 UTC)
    - cron: '30 2 * * *'
  workflow_dispatch: # Allows manual runs from the Actions tab

jobs:
  send-wishes:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v7

      - name: Set up Python
        uses: actions/setup-python@v7
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: pip install pandas

      - name: Run birthday script
        env:
          MY_EMAIL: \${{ secrets.MY_EMAIL }}
          MY_PASSWORD: \${{ secrets.MY_PASSWORD }}
        run: python main.py
```

---

## 💻 Running Locally (Optional)

If you want to test the script on your local machine before pushing changes:

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd scheduled-tasks
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas
   ```

3. **Set environment variables and run:**
   - **macOS / Linux:**
     ```bash
     export MY_EMAIL="yourname@gmail.com"
     export MY_PASSWORD="your16charapppassword"
     python main.py
     ```
   - **Windows (PowerShell):**
     ```powershell
     \$env:MY_EMAIL="yourname@gmail.com"
     \$env:MY_PASSWORD="your16charapppassword"
     python main.py
     ```

---

## 🛠️ Troubleshooting

| Error | Cause | Fix |
| :--- | :--- | :--- |
| `socket.gaierror: Name or service not known` | Invalid SMTP host string (e.g., including `https://`) | Use `"https://gmail.com"` without any URL prefix. |
| `smtplib.SMTPServerDisconnected` | Blank secret or regular Gmail password used | Verify `MY_EMAIL` and `MY_PASSWORD` in GitHub Secrets and use a 16-character Google App Password. |
| `ModuleNotFoundError: No module named 'pandas'` | Missing dependency step in GitHub Actions | Add `run: pip install pandas` before running `main.py`. |
| Email sends on the wrong day | GitHub runners default to UTC time | Ensure `ZoneInfo("Asia/Kolkata")` is used when fetching the current date. |

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
