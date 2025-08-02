from flask import Flask, Response, render_template, url_for
import time

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/events")
def sse_handler():
    def generate():
        paragraph = [
            "hello, this is the first line",
            "this is second line",
        ]

        for sentence in paragraph:
            yield f"data: {sentence}\n\n"
            time.sleep(3)

    return Response(generate(), mimetype="text/event-stream")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082, debug=True)
