import requests
from random import randint
from collections import deque
from api_call import api_poke, api_species


#using a deque to max number of 5 to avoid any repeating pokemon
dexList = deque(maxlen=5)


def generateDexNum():
    """This is to generate the dex Number and verify that the pokemon
    has not been generated in the last 5 slots."""
    while True:
        num = randint(1, 1025)

        if num not in dexList:
            dexList.append(num)
            break
        if len(dexList) == 5:
            dexList.popleft()
    return num


def pokeName(dexNum):
    """This uses the dex number generated and makes a call to the api for the pokemon info"""
    data = api_poke(dexNum)
    dataGenus = api_species(dexNum)

    pokemonName = data["name"]
    pokeDexNum = data["id"]
    print(pokemonName.title(), f"#{pokeDexNum}")

    genusResult = genusSearch(dataGenus)
    print(f"The {genusResult}")

    pokeType = pokemonType(data)
    print(pokeType.title())



def genusSearch(pokeData):
    """THis searches through the list to return the pokemon species"""
    for info in pokeData["genera"]:
        if info["language"]["name"] == "en":
            species = info['genus']

    return species

def pokemonType(pokeData):
    """This returns the pokemon type"""
    typing = []
    for info in pokeData["types"]:
        word = info["type"]["name"]
        typing.append(word)

    pokeType = " & ".join(typing) + " type"
    return pokeType


#this is just to test


def pokeMaker():

    return pokeName(generateDexNum())


def pokeDict():
    """This uses the dex number generated and makes a call to the api for the pokemon info
        and returns it into a dictionary"""
    dexNum = generateDexNum()
    data = api_poke(dexNum)
    dataGenus = api_species(dexNum)

    pokemonName = data["name"]
    pokeDexNum = data["id"]

    genusResult = genusSearch(dataGenus)

    pokeType = pokemonType(data)

    pokemon = {
        "dexNum" : pokeDexNum,
        "name" : pokemonName.title(),
        "genus": genusResult,
        "type" : pokeType.title()
    }
    return pokemon