import requests

def api_poke(dexNum):
    """This uses the dex number generated and makes a call to the api for the pokemon info"""
    url = f"https://pokeapi.co/api/v2/pokemon/{dexNum}"
    response = requests.get(url)
    data = response.json()
    return data

def api_species(dexNum):

    urlGenus = f"https://pokeapi.co/api/v2/pokemon-species/{dexNum}/"
    responseSpec = requests.get(urlGenus)
    dataGenus = responseSpec.json()
    return dataGenus

