from flask import Flask, jsonify, request

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify(
        status="ok",
        message="API de calculadora disponible en Render",
        service="calculadora-python"
    ), 200

@app.get("/health")
def health():
    return jsonify(status="healthy"), 200

@app.get("/api/calculadora")
def calcular():
    operacion = request.args.get("operacion", "").lower()
    try:
        a = float(request.args.get("a", ""))
        b = float(request.args.get("b", ""))
    except ValueError:
        return jsonify(error="Los parámetros a y b deben ser números."), 400

    operaciones = {
        "sumar": lambda: a + b,
        "restar": lambda: a - b,
        "multiplicar": lambda: a * b,
        "dividir": lambda: a / b,
    }
    if operacion not in operaciones:
        return jsonify(error="Operación no válida. Usa sumar, restar, multiplicar o dividir."), 400
    if operacion == "dividir" and b == 0:
        return jsonify(error="No se puede dividir entre cero."), 400

    return jsonify(operacion=operacion, a=a, b=b, resultado=operaciones[operacion]()), 200

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
