from flask import Flask, render_template, request, jsonify
import json
from sensor import get_gas_level

app = Flask(__name__)
CONFIG_FILE = "config.json"

def load_config():
    try:
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    except:
        return {"threshold": 30}

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

@app.route("/")
def index():
    config = load_config()
    return render_template("index.html", threshold=config["threshold"])

@app.route("/data")
def data():
    gas_data = get_gas_level()
    config = load_config()
    threshold = config["threshold"]
    gas_data["threshold"] = threshold
    gas_data["alert"] = gas_data["gas_level"] > threshold
    return jsonify(gas_data)

@app.route("/set-threshold", methods=["POST"])
def set_threshold():
    new_threshold = request.form.get("threshold")
    if new_threshold and new_threshold.isdigit():
        config = {"threshold": int(new_threshold)}
        save_config(config)
        return jsonify({"success": True, "threshold": config["threshold"]})
    return jsonify({"success": False, "error": "Invalid input"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
