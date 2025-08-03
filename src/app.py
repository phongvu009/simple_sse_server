from flask import Flask, Response, render_template, url_for
import time
import json
import random
import os

app = Flask(__name__)

# Load tools from JSON file
# Get the directory where app.py is located
base_dir = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(base_dir, "data/tools.json")


def load_tools_name(filepath):
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File {filepath} not found.")
        return []
    # Handler JSON decoding errors
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON from {filepath}: {e}")
        return []


available_tools = load_tools_name(file_path)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/events")
def sse_handler():
    def generate():
        # first
        yield f"event: tool_availability\ndata: {json.dumps(available_tools)}\n\n"
        # keep connection alive
        while True:
            data = {
                "message": "Real-time update",
                "value": random.randint(1, 100),
                "timestamp": time.time(),
            }
            yield f"data: {json.dumps(data)}\n\n"
            time.sleep(2)

    return Response(
        generate(),
        mimetype="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # prevent buffering
        },
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082, debug=True)
