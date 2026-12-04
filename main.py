from pathlib import Path
from zoneinfo import ZoneInfo
import datetime as dt
import os
import random
import smtplib
import pandas as pd

MY_EMAIL = os.environ.get("MY_EMAIL", "").strip()
PASSWORD = os.environ.get("MY_PASSWORD", "").strip()

if not MY_EMAIL or not PASSWORD:
    raise ValueError(
        "Missing MY_EMAIL or MY_PASSWORD in environment variables! Check your workflow YAML and GitHub Secrets."
    )

df = pd.read_csv("birthdays.csv")
bday_dict = {(row["month"], row["day"]): row for _, row in df.iterrows()}

now = dt.datetime.now(ZoneInfo("Asia/Kolkata"))
today = (now.month, now.day)

if today in bday_dict:
    bday_person = bday_dict[today]
    folder = Path("letter_templates")
    txt_file = random.choice(list(folder.glob("*.txt")))

    with open(txt_file, "r", encoding="utf-8") as f:
        content = f.read().replace("[NAME]", bday_person["name"])

    with smtplib.SMTP_SSL("https://gmail.com", port=465, timeout=30) as connection:
        connection.login(user=MY_EMAIL, password=PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=bday_person["email"],
            msg=f"Subject:Happy Birthday!\n\n{content}",
        )
