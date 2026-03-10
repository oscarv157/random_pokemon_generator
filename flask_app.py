from flask import Flask, jsonify
from pokemon_generator import pokeDict

POKEDATA = pokeDict()
print(POKEDATA)


app = Flask(__name__)

@app.route("/")
def index():
    return """hi"""

@app.route("/data/pokemon/", methods=["GET"])
def get_pokemon():
    return jsonify(POKEDATA), 200


if __name__ == "__main__":
    app.run(debug=True, port=5050)