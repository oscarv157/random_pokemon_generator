from flask import Flask, jsonify, render_template
from pokemon_generator import pokeDict
from pathlib import Path
from apscheduler.schedulers.background import BackgroundScheduler
import json

path = Path('saved_pkmn.json')
contents = path.read_text()
POKEDATA = json.loads(contents)

print(f"za pkmn: {POKEDATA}")



app = Flask(__name__)

def refresh_pokemon():
    """This runs the generator"""
    global POKEDATA
    POKEDATA = pokeDict()
    path = Path('saved_pkmn.json')
    path.write_text(json.dumps(POKEDATA))
    print(f"New pokeman: {POKEDATA['name']}")

scheduler = BackgroundScheduler()
scheduler.add_job(refresh_pokemon, 'interval', seconds = 10)
scheduler.start()


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pokemon/", methods=["GET"])
def get_pokemon():
    return jsonify(POKEDATA), 200


@app.route("/update", methods=["GET"])
def do_it_update(): #Testing purposes
    """This gets the changes after refreshing the page"""
    path = Path('saved_pkmn.json')
    contents = path.read_text()
    POKEDATA = json.loads(contents)
    return jsonify(POKEDATA), 200

if __name__ == "__main__":
    app.run(debug=True, port=5050, use_reloader=False)
                #use_reloader prevents two pokemon generated at start