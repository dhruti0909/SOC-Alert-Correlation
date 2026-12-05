
import os

from flask import redirect, render_template, request, session, url_for

from backend import create_app
from backend.routes.dashboard import dashboard_bp
from backend.routes.alerts import alerts_bp
from backend.routes.investigation import investigation_bp
from backend.routes.correlation import correlation_bp
from backend.routes.manual_log import manual_log_bp

app = create_app()

# Register all project blueprints
app.register_blueprint(dashboard_bp)
app.register_blueprint(alerts_bp)
app.register_blueprint(investigation_bp)
app.register_blueprint(correlation_bp)
app.register_blueprint(manual_log_bp)


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if (
            username == os.environ["ADMIN_USERNAME"]
            and password == os.environ["ADMIN_PASSWORD"]
        ):
            session["username"] = username
            return redirect(url_for("dashboard.dashboard_page"))

        return render_template(
            "login.html",
            error="Invalid username or password"
        )

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))
