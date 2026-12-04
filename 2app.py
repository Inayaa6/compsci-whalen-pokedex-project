""" import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
moves = open("./moves.json", encoding = "utf8")
move_data = json.load(moves)

def lang ():
    language = input("Please type your desired language: english, japenese, chinese, or french: ")
    language= language.lower()
    x=language
    for pokemon in data:
        print(pokemon["name"][language])
    return x
#language=lang()
#lang()

def typ ():
    type = input("What type of pokemon would you like? ")
    y=[]
    f=lang()
    type=type.capitalize()
    for pokemon in data:
        if type in pokemon["type"]:
            print(pokemon["name"][f])
            y.append(pokemon["name"][f])
#y=typ()
#typ()
#I added random [] by accident

def lettero ():
    let1 = input("Type the letters in the name of the pokemon you want ")  
    a = []
    f=lang()
    let1.upper()
    for pokemon in data:
        try:
            if let1 in pokemon["name"][f]:
                print(pokemon["name"][f])
                a.append(pokemon["name"][f])
        except KeyError:
            continue
    if a == []:
        print("nothing found")
    print(a)
#lettero()

def mov():
    name = input("Please type the type of the pokemon whoose moves you would like to see ")
    b = []
    name=name.capitalize()
    for ability in move_data:
        if name in ability["type"]:
            print(ability["ename"])
            b.append(ability["ename"])
    print(b)
mov() """


######## I AM DONEEEEEEEEEEEEE!!!!!!!! YAAAAAAYYYYYYYYYYYYYHYYYYYYHYY

""" def practice():
    users = [
        {"name": "Alice", "role": "admin"},
        {"name": "Bob", "role": "user"},
        {"name": "Charlie", "role": "admin"},
        {"name": "David"},
        {"name": "Eve", "role": "moderator"}
]
    for users in users:
        try:
            if "admin" in users["role"]:
                print(users["name"])
        except KeyError:
            continue
practice() """

""" if language == "english":
            print(pokemon["name"][language])
        elif language == "japenese":
            print("language selected: japenese")
        if language == "chinese":
            print("language selected: chinese")
        elif language == "french":
            print("language selected: french")
pokedex() """