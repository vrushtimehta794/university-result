from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "University Result Portal is Running!"

@app.route("/result")
def result():

    student = {
        "name": "Vrushti Mehta",
        "roll_no": 101,
        "subject": "Big Data Engineering",
        "marks": 85,
        "status": "Pass"
    }

    return jsonify(student)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)