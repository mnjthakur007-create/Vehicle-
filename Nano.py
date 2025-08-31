from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# --- API Endpoint ---
@app.route('/vehicle', methods=['GET'])
def vehicle_lookup():
    plate = request.args.get("plate")
    region = request.args.get("region", "ind")  # Default india
    
    if not plate:
        return jsonify({"error": "plate parameter is required"}), 400

    # Call external API (your existing API)
    url = f"https://apis.4gto.in/info/rcinfo?plate={plate}&region={region}"
    try:
        response = requests.get(url, headers={"accept": "application/json"}, timeout=10)
        data = response.json()
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify(data)

# --- Server Run ---
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
