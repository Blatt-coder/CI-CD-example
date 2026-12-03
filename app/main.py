"""Flask web server for the coffee price calculator."""

from flask import Flask, jsonify, request

from app.pricing import calculate_price

app = Flask(__name__)


@app.route("/price")
def price():
    size = request.args.get("size", "")
    extra_shot = request.args.get("extra_shot", "false").lower() == "true"

    try:
        total = calculate_price(size, extra_shot)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify(
        {"size": size.lower(), "extra_shot": extra_shot, "price": total}
    )


if __name__ == "__main__":
    app.run()
