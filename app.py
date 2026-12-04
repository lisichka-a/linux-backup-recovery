import json
from flask import Flask,jsonify

app = Flask(__name__)


@app.route("/report", methods=["GET"])
def get_report():
    try:
        with open("reports/backup_report.json", "r") as report_file:
            report_data = json.load(report_file)

        return jsonify(report_data)

    except FileNotFoundError:
        return jsonify({"error": "Backup report not found"}), 404

    except json.JSONDecodeError:
        return jsonify({"error": "Backup report contains invalid JSON"}), 500


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "Backup Recovery API"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
