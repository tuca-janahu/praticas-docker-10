from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "servico": "Microsserviço de Consultas",
        "status": "online",
        "porta": 5000
    })

@app.route("/consultas")
def consultas():
    return jsonify({
        "mensagem": "Consulta simulada realizada com sucesso",
        "transacoes": []
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)