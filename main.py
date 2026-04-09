

from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Hola Mundo"


class Persona:
    nombre = ""
    edad = 0
    id = 0

registros = []

@app.route("/view-person")
def view_person():
   return jsonify(registros)

@app.route("/create-person", methods=["POST"])
def create_person():
    body = request.get_json()
    print(body)

    registros.append(body)
    return jsonify({
        "mensaje":"objeto agregado correctamente",
        "lista_actualizada": registros
    }), 201

@app.route("/delete-person", methods=["DELETE"])
def delete_person():
    registros = []

    return jsonify({
        "mensaje":"lista borrada exitosamente",
        "lista_borrada": registros
    }), 200


@app.route("/<key>", methods=["GET"])
def path_person(key):
   return jsonify(key)

@app.route("/query", methods=["GET"])
def query_person():
   key = request.args.get("key")
   return jsonify(key)

if __name__ == "__main__":
    app.run(port=3030, debug= True)

    