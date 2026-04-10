from flask import Flask
import subprocess

app = Flask(__name__)

@app.route("/")
def home():
    return "Server is running"

@app.route("/run-script")
def run_script():
    subprocess.run(["python", "script.py"])
    return "script.py executed"

@app.route("/run-email")
def run_email():
    subprocess.run(["python", "weekly_email.py"])
    return "weekly_email.py executed"

if __name__ == "__main__":
    app.run()
