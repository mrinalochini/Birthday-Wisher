import os
import pandas as pd
import smtplib
import random
from pathlib import Path
import datetime as dt

MY_EMAIL = os.environ.get("MY_EMAIL").strip()
PASSWORD = os.environ.get("MY_PASSWORD").strip()

df = pd.read_csv("birthdays.csv")
bday_dict = {(row["month"], row["day"]): row for _, row in df.iterrows()}

now = dt.datetime.now()
today = (now.month, now.day)

if today in bday_dict:
    bday_person = bday_dict[today]
    folder = Path("letter_templates")
    txt_files = random.choice(list(folder.glob("*.txt")))

    with open(txt_files, "r") as f:
        content = f.read()
        content = content.replace("[NAME]", bday_person["name"])

    with smtplib.SMTP("smtp.gmail.com", port= 587, timeout= 30) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=bday_person["email"],
            msg=content
        )
