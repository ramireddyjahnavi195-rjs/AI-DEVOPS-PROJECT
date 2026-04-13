from model import predict
import smtplib
from email.mime.text import MIMEText

print("🚀 STARTING SCRIPT...\n")


# ✅ Email function (safe + working)
def send_email(message):
    sender = "ramireddyjahnavi195@gmail.com"
    password = "xrxqonlxusaxofqy"   # App password
    receiver = "ramireddyjahnavi195@gmail.com"

    try:
        msg = MIMEText(message)
        msg["Subject"] = "DevOps Alert"
        msg["From"] = sender
        msg["To"] = receiver

        # ✅ Proper SMTP setup
        server = smtplib.SMTP("smtp.gmail.com", 587, timeout=10)
        server.ehlo()
        server.starttls()
        server.ehlo()

        server.login(sender, password)
        server.sendmail(sender, receiver, msg.as_string())
        server.quit()

        print("📧 Email alert sent!")

    except Exception as e:
        print("❌ Email failed:", e)


# ✅ Read logs safely
try:
    with open("logs.txt", "r") as file:
        lines = file.readlines()

    if len(lines) == 0:
        print("⚠️ logs.txt is empty!")
    else:
        print(f"📄 Total log lines: {len(lines)}\n")

        for line in lines:
            log = line.strip()

            if not log:
                continue

            result = predict(log)

            if result == 1:
                print(f"⚠️ ALERT: {log}")
                send_email(f"ALERT: {log}")
            else:
                print(f"✅ Normal: {log}")

except FileNotFoundError:
    print("❌ logs.txt file not found! Put it in same folder as app.py")

except Exception as e:
    print("❌ Unexpected error:", e)


print("\n✅ Finished execution")