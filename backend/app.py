from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask!"

@app.route("/api/assess-risk", methods=["POST"])
def assess_risk():
    data = request.get_json()
    return jsonify({"message": "Data received", "data": data})

if __name__ == "__main__":
    app.run(debug=True)
