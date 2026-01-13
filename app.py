from flask import Flask, render_template, request

from complaint_intake import clean_complaint_text
from text_preprocessing import preprocess
from complaint_classifier import classify
from priority_engine import assign_priority
from complaint_formatter import format_complaint
from ml_resolution_model import predict_days
from complaint_database import init_db, save, fetch_all
from analytics import get_analytics
from notification_service import send_notification

app = Flask(__name__)
init_db()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = clean_complaint_text(request.form["complaint"])
        words = preprocess(text)

        issue = text  # FIXED

        category, department = classify(words)
        priority = assign_priority(words)
        resolution_time = predict_days(priority)

        formatted = format_complaint(
            issue,
            category,
            department,
            priority,
            resolution_time
        )

        save(formatted)
        

        return render_template(
            "result.html",
            issue=issue,
            category=category,
            department=department,
            priority=priority,
            resolution_time=resolution_time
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


if __name__ == "__main__":
    app.run(debug=True)
