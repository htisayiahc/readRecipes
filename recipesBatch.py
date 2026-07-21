import requests
import time, datetime
from datetime import timezone
import jwt

def readRecipe(filename):
    url = 'http://localhost:4000/recipes/create'

    recipe = {}
    ingredients = []
    instructions = []
    isIngredient = False
    isInstruction = False

    file = open(filename, "r")
    for line in file:
        if (not line.startswith("Ingredient :") and not line.startswith("Instruction :") and not line.startswith("-----")):
            if(isIngredient):
                ingredients.append(line.strip())
            
            if(isInstruction):
                instructions.append(line.strip())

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
            sendRequest(url, recipe)

    file.close()

def sendRequest(url, data):
    payload = {
        "permission": "SYSTEM",
        "exp": datetime.datetime.now(tz=timezone.utc) + datetime.timedelta(hours=24)
    }

    encoded_jwt = jwt.encode(payload, "####", algorithm="HS256")

    headers = {
        'Authorization': 'Bearer ' + encoded_jwt
    }

    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200 or response.status_code == 201:
        print("Data retrieval is successful!")
        # แสดงผลข้อมูลที่ได้
        print(response.json())
    else:
        print("Failed to retrieve data. Status code:", response.status_code)


readRecipe("list-of-recipes.txt")