from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

iot_events = []

@app.route("/")
def dashboard():
    return render_template("dashboard.html", events=iot_events)

@app.route("/api/events", methods=["POST"])
def receive_event():
    data = request.json
    data["time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    iot_events.append(data)

    # Cloud-level alert logic
    if data["temperature"] > 40:
        print("ALERT: High temperature detected!")

    return jsonify({"status": "event received"})

if __name__ == "__main__":
    app.run(debug=True)
