from flask import Flask, render_template, jsonify

app = Flask(__name__)

flights = [
    {
        "flight": "AB102",
        "airline": "Aurora Air",
        "origin": "Tokyo",
        "destination": "Aurora Bay",
        "time": "08:45",
        "status": "Landed",
        "gate": "A1"
    },
    {
        "flight": "SK221",
        "airline": "SkyJet",
        "origin": "Singapore",
        "destination": "Aurora Bay",
        "time": "09:20",
        "status": "Delayed",
        "gate": "B4"
    },
    {
        "flight": "NX771",
        "airline": "NorthX",
        "origin": "Dubai",
        "destination": "Aurora Bay",
        "time": "10:10",
        "status": "Boarding",
        "gate": "C2"
    }
]

@app.route("/")
def home():
    return render_template("index.html", flights=flights)

@app.route("/api/flights")
def api():
    return jsonify(flights)

if __name__ == "__main__":
    app.run(debug=True)