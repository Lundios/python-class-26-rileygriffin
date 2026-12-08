# Starting file for YOUR FINAL PROJECT
# Include your course number, student first and last name, and date in the comment header
# CS 31 Project final
# December 6, 2026
# Riley Griffin

#--------------------------------------
#Import the random module/  CSV module
#--------------------------------------
import random
import csv

#CSV file
FILENAME = "/workspaces/python-class-26-rileygriffin/projects/final/character.csv"

#------------------
#LIST POSITIONS
#------------------
NAME = 0
CLASS = 1
MAX_HP = 2
DEFENSE = 3
STRENGTH = 4
CRIT_CHANCE = 5
CRIT_DAMAGE = 6
INTELLIGENCE = 7
SPEED = 8
WEAPON = 9
WEAPON_DAMAGE = 10
ARMOR = 11
PET = 12
LEVEL = 13
WINS = 14
LOSSES = 15

#------------------
#lists
#------------------

weapons = ["Aspect of the End", "Midas Sword", "Hyperion", "Terminator", "Shadow Fury"]
weaponDamage = [90, 180, 330, 280, 220]

armors =  ["Superior Dragon Armor", "Necron Armor", "Storm Armor", "Wise Dragon Armor", "Adaptive Armor" ]
armorDefense =  [120, 150, 100, 80, 60]

pets = ["Golden Dragon", "Ender Dragon", "Tiger", "Lion", "Wither Skeleton", "Blue Whale"]

enemyNames = ["Zealot", "Revenant Horror" ,"Bonzo" ,"Sadan", "Tarantula Broodfather", "Livid", "Thorn", "Necron"]

NUMBER_FIELDS = [MAX_HP, DEFENSE, STRENGTH, CRIT_CHANCE, CRIT_DAMAGE, INTELLIGENCE, SPEED, WEAPON_DAMAGE, LEVEL, WINS, LOSSES]

#------------------
#CSV write/read
#------------------
def writeCharacter(character):
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(character)

def readCharacter():
    character = []
    with open(FILENAME, newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            character.append(row)
        return character

#load save if exist, create if doesn't
def loadCharacters():
    #create list to hold data
    characters = readCharacter()

    #convert number values from str to int
    for character in characters:
        for position in NUMBER_FIELDS:
            character[position] = int(character[position])

    #create enemy characters if file empty
    #adds to file and data list
    if len(characters) == 0:
        for name in enemyNames:
            character = createCharacter(name)
            characters.append(character)
            writeCharacter(character)

    return characters

#------------------
#main
#------------------
def main():
    #Output a title for the game.
    print("=" * 35)
    print(" Skyblock Character Manager".upper())
    print("=" * 35)

    #load characters
    characters = loadCharacters()

    #display menu
    displayMenu()

    #menu logic for user input
    while True:
        answer = input("Your choice: ").strip().lower()

        if answer == "create":
            addCharacter(characters)
        elif answer == "list":
            characterList(characters)
        elif answer == "search":
            findCharacter(characters)
        elif answer == "delete":
            deleteCharacter(characters)
        elif answer == "battle":
            battle(characters)
        elif answer == "menu":
            displayMenu()
        elif answer == "exit":
            break
        else:
            print("Invalid choice. Try again.\n")

    print("Bye!")

#------------------
# yes or no logic 
#------------------
def AskYesOrNo(question):
    answer = input(question).lower()

    while answer != "y" and answer != "n":
        answer = input("\nInvalid, please enter y or n: ").lower()
    
    return answer

#---------------------
# Character name logic
#---------------------
def fetchUsername(characters):
    while True:
        userName = input("\nWhat would you like your username to be? ").strip()

        if characterIndex(characters, userName) != -1:
            print(f"{userName} is already in use. Try again.")
        else:
            return userName

#---------------------------
# character list index logic
#---------------------------
def characterIndex(characters, name):
    for index in range(len(characters)):
        if characters[index][NAME].lower() == name.lower():
            return index
    return -1

#-----------------------
#Menu system
#-----------------------

def displayMenu():
    print("MENU OPTIONS")
    print("create: Create a new character")
    print("list:   List all characters")
    print("search: Search for a character by name")
    print("delete: Remove a character")
    print("battle: Fight between two characters")
    print("menu:   Display the menu again")
    print("exit:   Leave the program")
    print()



def play():
    playAgain = "y"

    while playAgain == "y":
        #Ask for a character name
        userName = input("\nWhat would you like your username to be? ")

        #Generate character
        player = createCharacter(userName)
        #display character
        showCharacter(player)

        battleChoice = AskYesOrNo("Would you like to battle? y or n: ")

        while battleChoice == "y":
            #create enemy
            enemyName = random.choice(enemyNames)
            enemy = createCharacter(enemyName)

            #heal player
            player[HEALTH] = player[MAX_HP]

            showCharacter(enemy)
            battle(player, enemy)

            battleChoice = AskYesOrNo("Would you like another battle? y or n: ")

        playAgain = AskYesOrNo("Would you like to create a new character? y or n: ")

#-----------------------
#Add character
#-----------------------
def addCharacter(characters):
    print("\nCREATE NEW CHARACTER")
    #request name & check if unique
    name = fetchUsername(characters)
    #create character with name
    character = createCharacter(name)
    #add name to list
    characters.append(character)
    #put character on csv file
    writeCharacter(character)
    #display character
    showCharacter(character)

#-------------------------------------------------------------
#Generate at least 5 different characteristics of a character
#-------------------------------------------------------------
def createCharacter(userName):
    #skyblock stats
    health = random.randint(800, 2000)
    defense = random.randint(50, 250)
    strength = random.randint(20, 120)
    critChance = random.randint(20, 100)
    critDamage = random.randint(30, 150)
    intellegence = random.randint(50, 1000)
    speed = random.randint(100, 300)

    #Use a random number and if statement to generate a dungeons class
    roll = random.randint(1, 5)

    if roll == 1:
        className = "Mage"
        intellegence += 300
    elif roll == 2:
        className = "Berserker"
        strength += 60
        critDamage += 50
    elif roll == 3:
        className = "Healer"
        health += 400
        intellegence += 100
    elif roll == 4:
        className = "Archer"
        critChance += 20
        speed += 50
    elif roll == 5:
        className = "Tank"
        defense += 100
        health += 200

    #these stats can't go over
    if critChance > 100:
        critChance = 100
    if speed > 300:
        speed = 300

    #roll for users weapon, armor, pet
    weaponRoll = random.randint(0,len(weapons)-1)
    armorRoll = random.randint(0,len(armors)-1)

    defense += armorDefense[armorRoll]

    #compile user data into a list for character
    character = [
        userName,
        className,
        health,
        defense,
        strength,
        critChance,
        critDamage,
        intellegence,
        speed,
        weapons[weaponRoll],
        weaponDamage[weaponRoll],
        armors[armorRoll],
        random.choice(pets),
        1,  #Level
        0,  #Wins
        0   #Losses
    ]
    return character

#--------------------------
#display character stats
#and wins/losses
#--------------------------
def showCharacter(character):

    #winrate logic
    totalBattles = (character[WINS]+character[LOSSES])

    if totalBattles == 0:
        winRate = "N/A"
    else:
        winRate = character[WINS] / totalBattles * 100

    print(f"\nNAME:         {character[NAME]}")
    print(f"CLASS:        {character[CLASS]}")
    print(f"\nHealth:       {character[MAX_HP]}")
    print(f"Defense:      {character[DEFENSE]}")
    print(f"Strength:     {character[STRENGTH]}")
    print(f"Crit Chance:  {character[CRIT_CHANCE]}")
    print(f"Crit Damage:  {character[CRIT_DAMAGE]}")
    print(f"Intellegence: {character[INTELLIGENCE]}")
    print(f"Speed:        {character[SPEED]}")
    print(f"\nWeapon:       {character[WEAPON]}")
    print(f"Weapon Damage:  {character[WEAPON_DAMAGE]}\n")
    print(f"Armor:        {character[ARMOR]}\n")
    print(f"Pet:          {character[PET]}\n")
    print(f"Wins:         {character[WINS]}")
    print(f"Losses:       {character[LOSSES]}")
    print(f"Win Rate:     {winRate}%\n")

#--------------------------
#List all Characters
#--------------------------
def characterList(characters):
    print("\n ALL CHARACTERS\n")
    #character position in list
    position = 1
    #for each character in the list
    for character in characters:
        print(f"{position}. {character[NAME]} - HP: {character[MAX_HP]}, DEF: {character[DEFENSE]}, STR: {character[STRENGTH]}, W/L: {character[WINS]}-{character[LOSSES]}")
        position += 1

#-------------------------------
#Search for a Character by name
#-------------------------------
def findCharacter(character):
    print()

#-------------------
#Delete a Character
#-------------------
def deleteCharacter(character):
    print()







#=======
#BATTLE
#=======




#------------------
#function to attack 
#------------------
def attack(attacker, defender):
    damage = int(attacker[11] + attacker[5])

    defender[2] -= damage

#---------------------------------------------------------
#battle between two characters and declares winner
#---------------------------------------------------------
def battle(player, enemy):
    print(f" {player[0]} VS {enemy[0]}\n")

    #attack sequence
    while player[2] > 0 and enemy[2] > 0:
        attack(player, enemy)

        attack(enemy, player)

        print(f" {player[0]} HP : {player[2]}  and  {enemy[0]} HP: {enemy[2]}")

    #win message
    if player[2] > 0: 
        print(f"\nYou've defeated {enemy[0]}.\n")
    else:
        print(f"\n{enemy[0]} has slain you.\n")





#----
#run
#----

if __name__ == "__main__":
    main()