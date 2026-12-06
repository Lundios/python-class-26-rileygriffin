# Starting file for YOUR FINAL PROJECT
# Include your course number, student first and last name, and date in the comment header
# CS 31 Project final
# December 6, 2026
# Riley Griffin

#Import the random module/  CSV module
import random
import csv

#CSV file
FILENAME = "/workspaces/python-class-26-rileygriffin/projects/final/character.csv"


#LIST POSITIONS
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

#lists
weapons = ["Aspect of the End", "Midas Sword", "Hyperion", "Terminator", "Shadow Fury"]
weaponDamage = [90, 180, 330, 280, 220]

enemyNames = ["Zealot", "Revenant Horror" ,"Bonzo" ,"Sadan", "Tarantula Broodfather", "Livid", "Thorn", "Necron"]

def main():
    #Output a title for the game.
    print("=" * 35)
    print(" skyblock character generator".upper())
    print("=" * 35)

    #Ask if the user would like to generate a character
    answer = AskYesOrNo("\nWould you like to create a character? y or n: ")

    if answer == "y" :
        play()
    else :
        print("")
    print("Bye!")

def AskYesOrNo(question):
    answer = input(question).lower()

    while answer != "y" and answer != "n":
        answer = input("\nInvalid, please enter y or n: ").lower()
    
    return answer

def play():
    playAgain = "y"

    while playAgain == "y":
        #Ask for a character name
        userName = input("\nWhat would you like your username to be? ")

        #Generate character
        player = createPlayer(userName)
        #display character
        showCharacter(player)

        battleChoice = AskYesOrNo("Would you like to battle? y or n: ")

        while battleChoice == "y":
            #create enemy
            enemyName = random.choice(enemyNames)
            enemy = createPlayer(enemyName)

            #heal player
            player[2] = player[3]

            showCharacter(enemy)
            battle(player, enemy)

            battleChoice = AskYesOrNo("Would you like another battle? y or n: ")

        playAgain = AskYesOrNo("Would you like to create a new character? y or n: ")

#Generate at least 5 different characteristics of a character
def createPlayer(userName):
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

    #roll for users weapon
    weaponRoll = random.randint(0,len(weapons)-1)

    #compile user data into a list for character
    character = [
        userName,
        className,
        health,
        health,
        defense,
        strength,
        critChance,
        critDamage,
        intellegence,
        speed,
        weapons[weaponRoll],
        weaponDamage[weaponRoll]
    ]
    return character

#display character stats
def showCharacter(character):
    print(f"\nNAME:         {character[0]}")
    print(f"CLASS:        {character[1]}")
    print(f"\nHealth:       {character[2]}")
    print(f"Defense:      {character[4]}")
    print(f"Strength:     {character[5]}")
    print(f"Crit Chance:  {character[6]}")
    print(f"Crit Damage:  {character[7]}")
    print(f"Intellegence: {character[8]}")
    print(f"Speed:        {character[9]}")
    print(f"Weapon:       {character[10]}\n")

#function to attack 
def attack(attacker, defender):
    damage = int(attacker[11] + attacker[5])

    defender[2] -= damage

#battle between two characters and declares winner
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


if __name__ == "__main__":
    main()