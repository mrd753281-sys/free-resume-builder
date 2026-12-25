from flask import Flask, render_template, request, redirect, url_for, session, flash

import os

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY", "local-development-key")


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# CREATE RESUME
@app.route("/resume", methods=["POST"])
def create_resume():

    try:
        # Get all form data
        data = request.form.to_dict()

        # Check required fields
        if not data.get("name") or not data.get("email"):
            return "Name and Email are required. Please go back and fill the form.", 400

        # Save resume data in session
        session["resume_data"] = data

        # Redirect to preview page
        return redirect(url_for("resume_preview"))

    except Exception as e:
        app.logger.exception("Resume creation failed")
        return "Unable to create resume. Please check the server error.", 500


# RESUME PREVIEW
@app.route("/resume-preview", methods=["GET"])
def resume_preview():

    data = session.get("resume_data")

    if not data:
        return redirect(url_for("home"))

    return render_template("resume.html", data=data)


# CLEAR RESUME DATA
@app.route("/clear-resume", methods=["POST"])
def clear_resume():

    session.pop("resume_data", None)

    return redirect(url_for("home"))


# ERROR HANDLING
@app.errorhandler(404)
def page_not_found(error):
    return "Page not found. Please check the URL.", 404


@app.errorhandler(500)
def internal_error(error):
    return "Something went wrong. Please check the Flask terminal.", 500


# RUN APPLICATION
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )