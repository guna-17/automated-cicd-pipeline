from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return "My Automated CI/CD Pipeline is Working Successfully!"   


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
