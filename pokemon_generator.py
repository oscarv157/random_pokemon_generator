import requests
from random import randint
from collections import deque


#using a deque to max number of 5 to avoid any repeating pokemon
dexlist = deque(maxlen=5)


def generateDexNum():
    """This is to generate the dex Number and verify that the pokemon
    has not been generated in the last 5 slots."""
    while True:
        num = randint(1, 1025)
        # print(f"original: {num}")
        if num not in dexlist:
            dexlist.append(num)
            break
        if len(dexlist) == 5:
            dexlist.popleft()
    return num


def pokeName(dexNum):
    """This uses the dex number generated and makes a call to the api for the pokemon info"""
    url = f"https://pokeapi.co/api/v2/pokemon/{dexNum}"
    urlGenus = f"https://pokeapi.co/api/v2/pokemon-species/{dexNum}/"
    response = requests.get(url)
    responseSpec = requests.get(urlGenus)
    #print(response)

    data = response.json()
    dataGenus = responseSpec.json()

    pokemonName = data["name"]
    pokeDexNum = data["id"]
    print(pokemonName.title(), f"#{pokeDexNum}")

    genusResult = genusSearch(dataGenus)
    print(f"The {genusResult}")

    pokemonType(data)


def genusSearch(pokeData):
    for info in pokeData["genera"]:
        if info["language"]["name"] == "en":
            species = info['genus']
            #print(f"da {word}")
    return species

def pokemonType(pokeData):
    typing = []
    for info in pokeData["types"]:
        word = info["type"]["name"]
        typing.append(word)

    pokeType = " & ".join(typing) + " type"
    print(pokeType.title())


#def pokemonCall():

#this is just to test
i = 0
while i < 7:
    dexNum = generateDexNum()
    pokeName(dexNum)
    print()
    i+= 1