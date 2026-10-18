
import os
import sqlite3
import smtplib
from pathlib import Path
from datetime import date, datetime
from email.message import EmailMessage

from dotenv import load_dotenv
from flask import Flask, render_template, request, redirect, url_for, flash
from apscheduler.schedulers.background import BackgroundScheduler
from twilio.rest import Client

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "local-demo-only")

DB_PATH = Path(__file__).with_name("capsules.db")


def get_db():
    db = sqlite3.connect(DB_PATH, timeout=10)
    db.row_factory = sqlite3.Row
    return db


def initialize_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS capsules (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                message TEXT NOT NULL,
                unlock_date TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        columns = {
            row["name"]
            for row in db.execute("PRAGMA table_info(capsules)")
        }

        additions = {
            "email": "TEXT",
            "phone": "TEXT",
            "email_sent": "INTEGER NOT NULL DEFAULT 0",
            "sms_sent": "INTEGER NOT NULL DEFAULT 0",
        }

        for name, definition in additions.items():
            if name not in columns:
                db.execute(
                    f"ALTER TABLE capsules ADD COLUMN {name} {definition}"
                )


def send_email(recipient, title):
    username = os.getenv("MAIL_USERNAME")
    password = os.getenv("MAIL_PASSWORD")
    sender = os.getenv("MAIL_DEFAULT_SENDER") or username

    if not all([username, password, sender]):
        raise RuntimeError("Email credentials are not configured.")

    email = EmailMessage()
    email["Subject"] = f"Your TimeCapsule is ready: {title}"
    email["From"] = sender
    email["To"] = recipient
    email.set_content(
        f"Your capsule '{title}' is ready to open. "
        "Visit your TimeCapsule application to read your message."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as smtp:
        smtp.login(username, password)
        smtp.send_message(email)


def send_sms(recipient, title):
    sid = os.getenv("TWILIO_ACCOUNT_SID")
    token = os.getenv("TWILIO_AUTH_TOKEN")
    sender = os.getenv("TWILIO_PHONE_NUMBER")

    if not all([sid, token, sender]):
        raise RuntimeError("Twilio credentials are not configured.")

    Client(sid, token).messages.create(
        to=recipient,
        from_=sender,
        body=f"TimeCapsule: '{title}' is ready to open!"
    )


def check_due_capsules():
    with get_db() as db:
        rows = db.execute("""
            SELECT * FROM capsules
            WHERE unlock_date <= ?
        """, (date.today().isoformat(),)).fetchall()

        for row in rows:
            if row["email"] and not row["email_sent"]:
                try:
                    send_email(row["email"], row["title"])
                    db.execute(
                        "UPDATE capsules SET email_sent=1 WHERE id=?",
                        (row["id"],)
                    )
                except Exception as exc:
                    print(f"Email failed for capsule {row['id']}: {exc}")

            if row["phone"] and not row["sms_sent"]:
                try:
                    send_sms(row["phone"], row["title"])
                    db.execute(
                        "UPDATE capsules SET sms_sent=1 WHERE id=?",
                        (row["id"],)
                    )
                except Exception as exc:
                    print(f"SMS failed for capsule {row['id']}: {exc}")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        message = request.form.get("message", "").strip()
        unlock_date = request.form.get("unlock_date", "").strip()
        email = request.form.get("email", "").strip() or None
        phone = request.form.get("phone", "").strip() or None

        try:
            target_date = date.fromisoformat(unlock_date)

            if not title or not message:
                raise ValueError

            if target_date < date.today():
                flash("Choose today or a future date.", "error")
            elif not email and not phone:
                flash(
                    "Enter an email address or phone number for reminders.",
                    "error"
                )
            else:
                with get_db() as db:
                    db.execute("""
                        INSERT INTO capsules
                        (title, message, unlock_date, created_at, email, phone)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (
                        title,
                        message,
                        unlock_date,
                        datetime.now().isoformat(timespec="seconds"),
                        email,
                        phone
                    ))

                flash("Your time capsule has been sealed!", "success")
                return redirect(url_for("index"))

        except ValueError:
            flash("Enter a title, message, and valid date.", "error")

    with get_db() as db:
        rows = db.execute(
            "SELECT * FROM capsules ORDER BY unlock_date, id DESC"
        ).fetchall()

    capsules = []

    for row in rows:
        item = dict(row)
        unlock = date.fromisoformat(item["unlock_date"])
        item["unlocked"] = unlock <= date.today()
        item["days_left"] = max((unlock - date.today()).days, 0)
        capsules.append(item)

    return render_template(
        "index.html",
        capsules=capsules,
        today=date.today().isoformat()
    )


@app.route("/delete/<int:capsule_id>", methods=["POST"])
def delete_capsule(capsule_id):
    with get_db() as db:
        result = db.execute(
            "DELETE FROM capsules WHERE id = ?",
            (capsule_id,)
        )

        if result.rowcount:
            flash("Capsule deleted successfully.", "success")
        else:
            flash("Capsule not found.", "error")

    return redirect(url_for("index"))


if __name__ == "__main__":
    initialize_db()

    scheduler = BackgroundScheduler()
    scheduler.add_job(
        check_due_capsules,
        "interval",
        minutes=1,
        id="capsule_notifications",
        max_instances=1,
        coalesce=True
    )
    scheduler.start()

    try:
        app.run(debug=False, use_reloader=False)
    finally:
        scheduler.shutdown(wait=False)
