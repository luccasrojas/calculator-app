from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Solicitud inválida"}), 400

    try:
        num1 = float(data["num1"])
        num2 = float(data["num2"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Los valores deben ser números válidos"}), 400

    operation = data.get("operation")
    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return jsonify({"error": "No se puede dividir por cero"}), 400
        result = num1 / num2
    else:
        return jsonify({"error": "Operación no reconocida"}), 400

    # Devolver entero si el resultado es exacto
    result = int(result) if result == int(result) else result
    return jsonify({"result": result})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)
