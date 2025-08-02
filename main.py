from flask import Flask, Response

app = Flask(__name__)

# Route to servr HTML page


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/events")
def sse_handler():
    def generate():
        paragrpah = [
            "hello, this is the first line",
            "this is second line",
        ]

        for setence in paragraph:
            yield f"data: {sentence}\n\n"

    return Response(generate(), mimitype="text/event-stream")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8082, debug=True)
