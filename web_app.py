from flask import Flask, render_template, request, redirect, session
email_enabled = True
from model import predict
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)
app.secret_key = "devops_secret"


# ✅ Email function
def send_email(message):
    global email_enabled

    if not email_enabled:
        print("🚫 Email disabled")
        return
    sender = "ramireddyjahnavi195@gmail.com"
    password = "xrxqonlxusaxofqy"
    receiver = "ramireddyjahnavi195@gmail.com"

    try:
        msg = MIMEText(message)
        msg["Subject"] = "DevOps Alert"
        msg["From"] = sender
        msg["To"] = receiver

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()

    except Exception as e:
        print("Email failed:", e)


# 🔐 LOGIN PAGE
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["user"] = username
            return redirect("/dashboard")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# 🚀 DASHBOARD
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")

    results = []
    normal_count = 0
    alert_count = 0

    try:
        with open("logs.txt", "r") as file:
            for line in file:
                log = line.strip()
                if not log:
                    continue

                result = predict(log)

                if result == 1:
                    send_email(log)
                    results.append(("ALERT", log))
                    alert_count += 1
                else:
                    results.append(("NORMAL", log))
                    normal_count += 1

    except:
        results.append(("ERROR", "logs.txt not found"))

    return render_template(
    "index.html",
    results=results,
    total=len(results),
    normal=normal_count,
    alerts=alert_count
)

# 🔓 LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

@app.route("/enable_email")
def enable_email():
    global email_enabled
    email_enabled = True
    return redirect("/dashboard")


@app.route("/disable_email")
def disable_email():
    global email_enabled
    email_enabled = False
    return redirect("/dashboard")
if __name__ == "__main__":
    app.run(debug=True)