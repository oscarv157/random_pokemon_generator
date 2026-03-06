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
    #print(data["name"].title())
    #print()
    pokemonName = data["name"]
    pokeDexNum = data["id"]
    print(pokemonName.title(), f"#{pokeDexNum}")

    #print(f"The {dataGenus['genera'][7]['genus']}") #some dont have the 7th index
    #check = dataGenus.get('genera', {}).get('genus')
    #print(f"check {check}")

    #this loops searches for the genus name of the pokemon in english
    for info in dataGenus["genera"]:
        #print(dataGenus['genera'][7])
        #print(info)
        if info["language"]["name"] == "en":
            #print("In da loop")
            word = info['genus']
            print(f"The {word}")
        #break

    #return pokemonName
i = 0
while i < 7:
    dexNum = generateDexNum()
    #print(dexNum)
    print(f"hi: {dexlist}")
    pokeName(dexNum)
    i+= 1