# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
from diary_db import init_db, save_entry, get_all_entries, get_mood_summary
from nlp_utils import get_mood, generate_reply, clean_text

app = Flask(__name__)
app.secret_key = "supersecretkey"  # you can change this

USER_ID = "user1"  # single user for now

# Initialize DB
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    bot_reply = None
    mood = None

    if request.method == "POST":
        diary_text = request.form.get("diary_text", "")
        diary_text = clean_text(diary_text)

        if not diary_text:
            flash("Please write something before saving ✍️", "warning")
            return redirect(url_for("index"))

        mood = get_mood(diary_text)
        bot_reply = generate_reply(mood)
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        save_entry(USER_ID, now, diary_text, mood)
        flash("Your entry has been saved successfully 💾", "success")

    return render_template("index.html", bot_reply=bot_reply, mood=mood)

@app.route("/entries")
def entries():
    entries = get_all_entries(USER_ID)
    return render_template("entries.html", entries=entries)

@app.route("/summary")
def summary():
    summary_data = get_mood_summary(USER_ID)
    total = sum(count for _, count in summary_data) if summary_data else 0
    return render_template("summary.html", summary=summary_data, total=total)

if __name__ == "__main__":
    app.run(debug=True)
