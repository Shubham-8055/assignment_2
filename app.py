from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello World "

@app.route("/data")
def data():
    return jsonify({
        "name": "Shubham",
        "role": "Data Scientist",
        "message": "Sample JSON response"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)