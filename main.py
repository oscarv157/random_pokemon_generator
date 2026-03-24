import json
from pathlib import Path
from pokemon_generator import pokeDict


"""This is used for testing purposes for now"""
pokemon = pokeDict()
print(pokemon)
path = Path('saved_pkmn.json')
contents = json.dumps(pokemon)
path.write_text(contents)
