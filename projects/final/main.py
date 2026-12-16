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

#save list of characters in list to file
def saveCharacters(characters): 
     with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(characters)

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
        answer = input("\nYour choice: ").strip().lower()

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
            print("Invalid choice. Try again.")

    print("\nBye!")

#------------------
# yes or no logic 
#------------------
def AskYesOrNo(question):
    answer = input(question).lower()

    while answer != "y" and answer != "n":
        answer = input("Invalid, please enter y or n: ").lower()
    
    return answer

#---------------------
# ask for number logic
#---------------------
def askNumber(question, low, high):
    while True:
        number = input(question).strip()

        if number.isdigit() and int(number) >= low and int(number) <= high:
            return int(number)
        else:
            print(f"Invalid, please enter a number from {low} to {high}.")

#---------------------
# Character name logic
#---------------------
def fetchUsername(characters):
    while True:
        userName = input("\nWhat would you like your username to be? ").strip()

        #prevent blank username input
        if userName == "":
            print("Username cannot be blank. Try again.")

        elif characterIndex(characters, userName) != -1:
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
    intelligence = random.randint(50, 1000)
    speed = random.randint(100, 300)

    #Use a random number and if statement to generate a dungeons class
    roll = random.randint(1, 5)

    if roll == 1:
        className = "Mage"
        intelligence += 300
    elif roll == 2:
        className = "Berserker"
        strength += 60
        critDamage += 50
    elif roll == 3:
        className = "Healer"
        health += 400
        intelligence += 100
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
        intelligence,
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
        winRate = f"{round(character[WINS] / totalBattles * 100)}%"
    #character stat display
    print(f"\nNAME:          {character[NAME]}")
    print(f"CLASS:         {character[CLASS]}")
    print(f"LEVEL:         {character[LEVEL]}")
    print(f"\nHealth:        {character[MAX_HP]}")
    print(f"Defense:       {character[DEFENSE]}")
    print(f"Strength:      {character[STRENGTH]}")
    print(f"Crit Chance:   {character[CRIT_CHANCE]}")
    print(f"Crit Damage:   {character[CRIT_DAMAGE]}")
    print(f"Intelligence:  {character[INTELLIGENCE]}")
    print(f"Speed:         {character[SPEED]}")
    print(f"\nWeapon:        {character[WEAPON]}")
    print(f"Weapon Damage: {character[WEAPON_DAMAGE]}\n")
    print(f"Armor:         {character[ARMOR]}\n")
    print(f"Pet:           {character[PET]}\n")
    print(f"Wins:          {character[WINS]}")
    print(f"Losses:        {character[LOSSES]}")
    print(f"Win Rate:      {winRate}")

#--------------------------
#List all Characters
#--------------------------
def characterList(characters):
    print("\nALL CHARACTERS\n")
    #character position in list
    position = 1
    #for each character in the list
    for character in characters:
        print(f"{position}. {character[NAME]} - HP: {character[MAX_HP]}, DEF: {character[DEFENSE]}, STR: {character[STRENGTH]}, W/L: {character[WINS]}-{character[LOSSES]}\n")
        position += 1

#-------------------------------
#Search for a Character by name
#-------------------------------
def findCharacter(characters):
    print("\nSEARCH FOR A CHARACTER\n")
    #user input for name to search for
    searchName = input("Enter the name you'd like to search for: ").strip().lower()

    found = False

    #search through character list and check each name to the input
    for character in characters:
        if searchName != "" and searchName in character[NAME].lower():
            #display character if name found
            showCharacter(character)
            found = True

    #display output if character not found
    if found == False:
        print("Character not found.")

#-------------------
#Delete a Character
#-------------------
def deleteCharacter(characters):
    print("\nDELETE A CHARACTER\n")
    #user input for name to delete
    deleteName = input("Enter the name you'd like to delete: ").strip().lower()

    index = characterIndex(characters, deleteName)

    #remove character based off input if exist
    if index == -1:
        print("No character found.")
    else:
        #confirm deletion
        showCharacter(characters[index])
        answer = AskYesOrNo(f"Are you sure you want to permanently delete {characters[index][NAME]}? y or n: ")
    
        if answer == "y":
            #pop removed character off current data list
            removedCharacter = characters.pop(index)

            #resave data so CSV removes character
            saveCharacters(characters)
            print(f"Character {removedCharacter[NAME]} has been deleted.")
        else:
            print("Delete cancelled.")
            
#=======
#BATTLE
#=======

#---------------------------------------------------------
#battle menu for setup
#---------------------------------------------------------
def battle(characters):

    print("\nBATTLE SETUP\n")

    #check for at least 2 chracters
    if len(characters) < 2:
        print("You need at least 2 characters to battle.\n")
        return
    
    #ask the user if they would like to pick the two characters to battle or if they would like to create a random battle between two existing characters. 
    #ask the user if they would like to control the turn based battle system or if they would like the system to automatically battle for them. 

    #ask for choose characters or random battle
    #ask for control or random

    print("(1) Select both characters")
    print("(2) Autoselect two characters")
    charactersDecision = askNumber("Select a number: ", 1, 2)

    #character selects both characters
    if charactersDecision == 1:
        #display list of characters for user to pick from
        characterList(characters)
        #prompt for character selection
        firstCharacter = askNumber ("Select the number of the character you'd like to choose: ", 1, len(characters)) - 1
        secondCharacter = askNumber("Select the number of the character you'd like to oppose: ", 1, len(characters)) - 1

        #make sure both characters are unique
        while secondCharacter == firstCharacter:
            print("A character cannot fight itself. Try again.")
            secondCharacter = askNumber("Select the number of the character you'd like to oppose: ", 1, len(characters)) - 1

    #autoselect both characters uniquely
    else:
        firstCharacter = random.randint(0, len(characters)-1)
        secondCharacter = random.randint(0, len(characters)-1)

        while secondCharacter == firstCharacter:
            secondCharacter = random.randint(0, len(characters)-1)

        #show who was selected
        print(f"\n{characters[firstCharacter][NAME]} VS {characters[secondCharacter][NAME]}")

    #gather both characters into a list
    fighters = [characters[firstCharacter], characters[secondCharacter]]


    #decide of manual or auto fight
    print("\n(1) Manual control of fight")
    print("(2) Autobattle")
    battleStyle = askNumber("Select a number: ", 1, 2)

    if battleStyle == 1:
        manual = True
    else:
        manual = False

    #return a winner 0 or 1 (-1 if run)
    winner = fight(fighters, manual)

    if winner == -1:
        print("\nBattle ended from a run.")
    else:
        loser = 1 - winner

        fighters[winner][WINS] += 1
        fighters[loser][LOSSES] += 1

        levelUp(fighters[winner])

        saveCharacters(characters)
        print("\nSaved results.")



#-----------
#fight logic
#-----------
def fight(fighters, manual):
    #record the hit points and any other stats that you think is important for your battle.
    hp = [fighters[0][MAX_HP],fighters[1][MAX_HP]]
    #start each character with 3 heals
    healsLeft = [3, 3]

    print(f"\n{fighters[0][NAME]} VS {fighters[1][NAME]}\n")

    if manual:
        print(f"You are controlling {fighters[0][NAME]}")

    #decide who goes first off of speed
    if fighters[0][SPEED] >= fighters[1][SPEED]:
        #if fighter 1 is faster then their index goes first
        turn = 0
    else:
        #slower = turn 2
        turn = 1

    #begin track of turn count
    turnNumber = 1

    #fight while both characters are alive
    while hp[0] > 0 and hp[1] > 0:
        #set the user to attack or defense
        attacker = turn
        defender = 1 - turn

        attacking = fighters[attacker]
        defending = fighters[defender]

        print(f"\nTurn {turnNumber}")

        action = actionChoice(fighters, hp, healsLeft, attacker, manual)

        if action == "strike":
            #attack
            damage = attack(attacking, defending)
            #subtract damage from hp
            hp[defender] -= damage

            #dont go below 0 hp
            if hp[defender] < 0:
                hp[defender] = 0

            print(f"{attacking[NAME]} attacked {defending[NAME]} for {damage} damage.")

        elif action == "heal":
            #heal
            healAmount = heal(attacking)
            #add amount to hp
            hp[attacker] += healAmount
            #prevent overflow
            if hp[attacker] > attacking[MAX_HP]:
                hp[attacker] = attacking[MAX_HP]

            healsLeft[attacker] -= 1

            print(f"{attacking[NAME]} healed for {healAmount} HP. ({healsLeft[attacker]} heals left)")

        else:
            #run
            if run(attacking, defending):
                print(f"{attacking[NAME]} successfully ran from {defending[NAME]}.")
                #exit
                return -1
            print(f"{attacking[NAME]} failed to run from {defending[NAME]}.")

        #show hp amounts
        print(f"\n{fighters[0][NAME]}. HP: {hp[0]}/{fighters[0][MAX_HP]}")
        print(f"\n{fighters[1][NAME]}. HP: {hp[1]}/{fighters[1][MAX_HP]}")

        #swap turns to other character and up the turn count
        turn = 1- turn
        turnNumber += 1

    #check for winner
    if hp[0] > 0:
        winner = 0
    else: 
        winner = 1

    print(f"\n{fighters[winner][NAME]} won the battle.")

    return winner

#------------------
#actionChoice logic
#------------------
def actionChoice(fighters, hp, healsLeft, attacker, manual):
    #decide action automatic or give control to player
    if manual and attacker == 0:
        return playerChoice(fighters[0], hp, healsLeft)

    #if auto decide for them
    #if 25% hp or lower auto heal
    checkHealth = hp[attacker] < fighters[attacker][MAX_HP] * .25

    if checkHealth and healsLeft[attacker] > 0:
        return "heal"
    #strike by default
    return "strike"


#------------------
#playerChoice logic
#------------------
def playerChoice(character, hp, healsLeft):
    #give them choices on what to do (strike, run, heal)
    print(f"Your turn {character[NAME]}. HP: {hp[0]}/{character[MAX_HP]}")

    print("(1) Strike")
    print(f"(2) Heal ({healsLeft[0]} left)")
    print("(3) Run")
    #ask for user choice then store their answer
    while True:
        playerDecision = askNumber("Select a number: ", 1, 3)

        if playerDecision == 1:
            return "strike"
        elif playerDecision == 2:
            if healsLeft[0] > 0:
                return "heal"
            else:
                print("You have no heals, try again.")
        else:
            return "run"

#------------
#attack logic
#------------
def attack(attacker, defender):
    #randomly generate strikes based on your character stats and deduct those values from their hit/health points each turn
    #find damage based off weapon damage & strength
    damage = (attacker[WEAPON_DAMAGE]) * (1 + attacker[STRENGTH] / 100)

    #check for crit
    isCrit = random.randint(1, 100) <= attacker[CRIT_CHANCE]
    if isCrit:
        #increase damage by percent increase of crit damage
        damage = damage * (1 + attacker[CRIT_DAMAGE] / 100)

    #defend part of damage using simple formula find percent reduction
    defend = defender[DEFENSE] / (defender[DEFENSE] + 200)
    damage = damage * (1 - defend)

    #randomize damage by +- 30%
    randomFactor = random.randint(70,130)

    damage = damage/100 * randomFactor

    #convert damage to an int and make sure greater than 1 before returning it
    damage = int(damage)
    if damage < 1:
        damage = 1

    return damage

#----
#heal
#----
def heal(character):
    #allow the character to heal themselves by creating a random value and adding it to their hit/health points
    #random percent from 10% to 30% of hp on top of the characters intelligence giving increase
    return int(character[MAX_HP] * random.randint(10, 30) / 100) + character[INTELLIGENCE] // 10


#----
#Run
#----
def run(runner, enemy):
    #decide odds of escape based on defender speed vs opponent
    chance = 50 + (runner[SPEED] - enemy[SPEED]) // 4
    #return true or false if success
    return random.randint(1, 100) <= chance

#----
#leveling
#----
def levelUp(character):
    #depending on the outcome of the battle, allow your character to increase their stats and record them to the CSV file
    hpGain = random.randint(50, 100)
    strGain = random.randint(2, 6)
    defGain = random.randint(1, 4)

    #add stats to character
    character[LEVEL] += 1
    character[MAX_HP] += hpGain
    character[STRENGTH] += strGain
    character[DEFENSE] += defGain

    #display changes
    print(f"\n{character[NAME]} leveled up to level {character[LEVEL]}")
    print(f"+{hpGain} HP, +{strGain} Strength, +{defGain} Defense")

#----
#run
#----
if __name__ == "__main__":
    main()