import requests
import time, datetime
from datetime import timezone
import jwt
import re

def readRecipe(filename):
    url = 'http://localhost:4000/recipes/create'

    recipe = {}
    ingredients = []
    instructions = []
    isIngredient = False
    isInstruction = False

    file = open(filename, "r")
    for line in file:
        if (line.startswith("MenuName :")):
            splitMenu = line.split(":")
            recipe["name"] = splitMenu[1].strip();
        elif(line.startswith("Ingredient :")):
            isIngredient = True
        elif(line.startswith("Instruction :")):
            isIngredient = False
            isInstruction = True
        elif(line.startswith("-----")):
            isInstruction = False
            recipe["ingredient"] = ingredients
            recipe["instructions"] = instructions
            ingredients = []
            instructions = []
            # print(recipe)
            sendRequest(url, recipe)
        else:
            if(isIngredient and line):
                ingredients.append(parseIngredient(line))
            
            if(isInstruction and line):
                instructions.append(line.strip().lstrip("-").strip())

    file.close()

def parseIngredient(ingredient):
    stripIngredient = ingredient.strip().lstrip("-")
    if not stripIngredient:
        return None

    pattern = r'^(.*?)\s+([\d/\.]+)(?:\s+(.*))?$'
    match = re.match(pattern, stripIngredient)

    if match:
        name = match.group(1).strip()
        amount = match.group(2).strip()
        unit = match.group(3).strip() if match.group(3) else ""

        return {
            "name": name,
            "amount": amount,
            "unit": unit
        }

    return {"name": stripIngredient, "amount": None, "unit": ""}

def sendRequest(url, data):
    payload = {
        "permission": "SYSTEM",
        "iat": datetime.datetime.now(tz=timezone.utc),
        "exp": datetime.datetime.now(tz=timezone.utc) + datetime.timedelta(hours=24)
    }

    encoded_jwt = jwt.encode(payload, "####", algorithm="HS256")

    headers = {
        'Authorization': 'Bearer ' + encoded_jwt
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200 or response.status_code == 201:
        print("Data retrieval is successful!")
        print(response.json())
    else:
        print("Failed to retrieve data. Status code:", response.status_code)


readRecipe("list-of-recipes.txt")