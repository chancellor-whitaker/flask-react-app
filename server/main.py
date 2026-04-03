from flask import Flask, Response, send_from_directory, jsonify
from flask_cors import CORS
import requests


app = Flask(__name__, static_folder="../client/dist", static_url_path="/")
cors = CORS(app, origins="*")


@app.route("/gh/<path:path>")
def proxy(path):
    url = "https://raw.githubusercontent.com/" + path
    r = requests.get(url)
    if r.status_code != 200:
        return ("Error fetching file", r.status_code)
    # Set correct content type
    if url.endswith(".js"):
        content_type = "application/javascript"
    elif url.endswith(".json"):
        content_type = "application/json"
    elif url.endswith(".wasm"):
        content_type = "application/wasm"
    else:
        content_type = "text/plain"
    return Response(
        r.content,
        headers={
            "Content-Type": content_type,
            "Access-Control-Allow-Origin": "*",
            "Cache-Control": "no-store",
        },
    )


@app.route("/api/users", methods=["GET"])
def users():
    return jsonify({"users": ["chad", "chance", "ethan", "evan"]})


@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


if __name__ == "__main__":
    app.run(port=3000, debug=True)
