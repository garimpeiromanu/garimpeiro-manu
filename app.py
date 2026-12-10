from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "projeto": "Garimpeiromanu",
        "status": "online",
        "mensagem": "Servidor de notificacoes funcionando!"
    })


@app.route("/notificacoes", methods=["POST"])
def notificacoes():

    dados = request.get_json(silent=True)

    print("Notificacao recebida:", dados)

    return jsonify({"status": "recebido"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
