from flask import Flask, jsonify
from pokemon_generator import pokeDict
from pathlib import Path
import json

path = Path('saved_pkmn.json')
contents = path.read_text()
POKEDATA = json.loads(contents)

print(f"za pkmn: {POKEDATA}")

print(POKEDATA)


app = Flask(__name__)

@app.route("/")
def index():
    return """hi"""

@app.route("/pokemon/", methods=["GET"])
def get_pokemon():
    return jsonify(POKEDATA), 200


@app.route("/update", methods=["GET"])
def do_it_update():
    """This gets the changes after refreshing the page"""
    path = Path('saved_pkmn.json')
    contents = path.read_text()
    POKEDATA = json.loads(contents)
    return jsonify(POKEDATA), 200

if __name__ == "__main__":
    app.run(debug=True, port=5050)