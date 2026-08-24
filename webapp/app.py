from flask import Flask, jsonify, render_template

from hardware import obter_hardware

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/hardware")
def api_hardware():
    return jsonify(obter_hardware())


if __name__ == "__main__":
    # debug=True reinicia o servidor sozinho quando você edita o código
    app.run(debug=True, port=5000)
