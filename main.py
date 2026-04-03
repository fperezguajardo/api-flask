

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

if __name__ == "__main__":
    app.run(port=3030, debug= True)
    