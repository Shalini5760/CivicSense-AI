from flask import Flask, render_template, request
from flask import redirect
from complaint_database import update_status_db
from complaint_intake import clean_complaint_text
from text_preprocessing import preprocess
from complaint_classifier import classify
from priority_engine import assign_priority
from complaint_formatter import format_complaint
from ml_resolution_model import predict_days
from complaint_database import init_db, save, fetch_all
from analytics import get_analytics
from notification_service import send_notification
from flask import send_file
from pdf_generator import generate_complaint_pdf
from complaint_database import fetch_by_id
import sqlite3
from flask import Flask, render_template, request, redirect, send_file, session
from notification_service import send_notification




app = Flask(__name__)
app.secret_key = "civicsense-secret"
init_db()





@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        issue = clean_complaint_text(request.form["complaint"])
        words = preprocess(issue)

        category, department = classify(words)
        priority = assign_priority(words)
        resolution_time = predict_days(priority)

        formatted = {
            "issue": issue,
            "category": category,
            "department": department,
            "priority": priority,
            "resolution_time": resolution_time
        }

        user_email = request.form.get("user_email")

        # ✅ Send email to authority + confirmation to user
        email_status = send_notification(formatted, user_email)

        # ✅ Save complaint
        save(formatted)

        return render_template(
            "result.html",
            issue=issue,
            category=category,
            department=department,
            priority=priority,
            resolution_time=resolution_time,
            email_status=email_status
        )

    return render_template("index.html")

        

        
@app.route("/analytics")
def analytics():
    complaints = fetch_all()
    priority_data, dept_data = get_analytics(complaints)

    return render_template(
        "analytics.html",
        priority_data=priority_data,
        dept_data=dept_data
    )



@app.route("/dashboard")
def dashboard():
    complaints = fetch_all()
    return render_template("dashboard.html", complaints=complaints)

@app.route("/update_status/<int:id>", methods=["POST"])
def update_status(id):
    status = request.form["status"]
    update_status_db(id, status)
    return redirect("/dashboard")

@app.route("/download/<int:id>")
def download_pdf(id):
    complaint = fetch_by_id(id)
    pdf = generate_complaint_pdf(complaint)
    return send_file(pdf, as_attachment=True)

@app.route("/map")
def heatmap():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT location FROM complaints")
    locations = [i[0] for i in c.fetchall()]
    conn.close()
    return render_template("map.html", locations=locations)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
