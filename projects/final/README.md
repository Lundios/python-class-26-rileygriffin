#test cases

## GOOD INPUTS
'''
===================================
 SKYBLOCK CHARACTER MANAGER
===================================
MENU OPTIONS
create: Create a new character
list:   List all characters
search: Search for a character by name
delete: Remove a character
battle: Fight between two characters
menu:   Display the menu again
exit:   Leave the program

Your choice: create

CREATE NEW CHARACTER

What would you like your username to be? example

NAME:          example
CLASS:         Healer
LEVEL:         1

Health:        1967
Defense:       233
Strength:      62
Crit Chance:   47
Crit Damage:   64
Intellegence:  1029
Speed:         243

Weapon:        Hyperion
Weapon Damage: 330

Armor:         Superior Dragon Armor

Pet:           Tiger

Wins:          0
Losses:        0
Win Rate:      N/A

Your choice: menu
MENU OPTIONS
create: Create a new character
list:   List all characters
search: Search for a character by name
delete: Remove a character
battle: Fight between two characters
menu:   Display the menu again
exit:   Leave the program

Your choice: search

SEARCH FOR A CHARACTER

Enter the name you'd like to search for: example

NAME:          example
CLASS:         Healer
LEVEL:         1

Health:        1967
Defense:       233
Strength:      62
Crit Chance:   47
Crit Damage:   64
Intellegence:  1029
Speed:         243

Weapon:        Hyperion
Weapon Damage: 330

Armor:         Superior Dragon Armor

Pet:           Tiger

Wins:          0
Losses:        0
Win Rate:      N/A

Your choice: exit

Bye!
'''

## BAD INPUTS

'''
===================================
 SKYBLOCK CHARACTER MANAGER
===================================
MENU OPTIONS
create: Create a new character
list:   List all characters
search: Search for a character by name
delete: Remove a character
battle: Fight between two characters
menu:   Display the menu again
exit:   Leave the program

Your choice: not option
Invalid choice. Try again.


Your choice: search

SEARCH FOR A CHARACTER

Enter the name you'd like to search for: not an option
Character not found.


Your choice: menu
MENU OPTIONS
create: Create a new character
list:   List all characters
search: Search for a character by name
delete: Remove a character
battle: Fight between two characters
menu:   Display the menu again
exit:   Leave the program

Your choice: delete

DELETE A CHARACTER

Enter the name you'd like to delete: not an option
No character found.

Your choice: exit

Bye!
'''

## BATTLE WINS AND STAT CHANGES

'''
Your choice: list

ALL CHARACTERS

1. Zealot - HP: 1195, DEF: 252, STR: 53, W/L: 0-1

2. Revenant Horror - HP: 1133, DEF: 442, STR: 108, W/L: 1-0

3. Bonzo - HP: 985, DEF: 246, STR: 40, W/L: 0-4

4. Sadan - HP: 2216, DEF: 237, STR: 170, W/L: 4-2

5. Tarantula Broodfather - HP: 1877, DEF: 364, STR: 24, W/L: 1-0

6. Livid - HP: 1688, DEF: 174, STR: 57, W/L: 1-4

7. Thorn - HP: 1354, DEF: 358, STR: 122, W/L: 4-0

8. Necron - HP: 1254, DEF: 254, STR: 82, W/L: 0-3

9. riley - HP: 2066, DEF: 212, STR: 60, W/L: 3-1

10. example - HP: 2032, DEF: 237, STR: 65, W/L: 1-0


Your choice: battle

BATTLE SETUP

(1) Select both characters
(2) Autoselect two characters
Select a number: 2

Bonzo VS Sadan

(1) Manual control of fight
(2) Autobattle
Select a number: 2

Bonzo VS Sadan


Turn 1
Sadan attacked Bonzo for 266 damage.

Bonzo. HP: 719/985

Sadan. HP: 2216/2216

Turn 2
Bonzo attacked Sadan for 76 damage.

Bonzo. HP: 719/985

Sadan. HP: 2140/2216

Turn 3
Sadan attacked Bonzo for 266 damage.

Bonzo. HP: 453/985

Sadan. HP: 2140/2216

Turn 4
Bonzo attacked Sadan for 76 damage.

Bonzo. HP: 453/985

Sadan. HP: 2064/2216

Turn 5
Sadan attacked Bonzo for 266 damage.

Bonzo. HP: 187/985

Sadan. HP: 2064/2216

Turn 6
Bonzo healed for 187 HP. (2 heals left)

Bonzo. HP: 374/985

Sadan. HP: 2064/2216

Turn 7
Sadan attacked Bonzo for 266 damage.

Bonzo. HP: 108/985

Sadan. HP: 2064/2216

Turn 8
Bonzo healed for 285 HP. (1 heals left)

Bonzo. HP: 393/985

Sadan. HP: 2064/2216

Turn 9
Sadan attacked Bonzo for 530 damage.

Bonzo. HP: 0/985

Sadan. HP: 2064/2216

Sadan won the battle.

Sadan leveled up to level 6
+90 HP, +2 Strength, +4 Defense

Saved results.

Your choice: list

ALL CHARACTERS

1. Zealot - HP: 1195, DEF: 252, STR: 53, W/L: 0-1

2. Revenant Horror - HP: 1133, DEF: 442, STR: 108, W/L: 1-0

3. Bonzo - HP: 985, DEF: 246, STR: 40, W/L: 0-5

4. Sadan - HP: 2306, DEF: 241, STR: 172, W/L: 5-2

5. Tarantula Broodfather - HP: 1877, DEF: 364, STR: 24, W/L: 1-0

6. Livid - HP: 1688, DEF: 174, STR: 57, W/L: 1-4

7. Thorn - HP: 1354, DEF: 358, STR: 122, W/L: 4-0

8. Necron - HP: 1254, DEF: 254, STR: 82, W/L: 0-3

9. riley - HP: 2066, DEF: 212, STR: 60, W/L: 3-1

10. example - HP: 2032, DEF: 237, STR: 65, W/L: 1-0


Your choice: exit

Bye!
'''

##chart showing test data input, expected output, and results to show that you tested your program and fixed any results that produced errors.

#inputs for menu are checked if proper
'''
Your choice: test
Invalid choice. Try again.
'''

#inputs for yes or no questions are forced proper
'''
Are you sure you want to permanently delete riley? y or n: test
Invalid, please enter y or n: 
'''

#inputs for numbers are forced within range
'''
(1) Select both characters
(2) Autoselect two characters
Select a number: invalid
Invalid, please enter a number from 1 to 2.
Select a number: 3
Invalid, please enter a number from 1 to 2.
Select a number: 
'''

#character search only works for valid input
'''
Enter the name you'd like to search for: test
Character not found.


Your choice: 
'''

#create username has to be something and not already exist

'''
What would you like your username to be? 
Username cannot be blank. Try again.

What would you like your username to be? riley
riley is already in use. Try again.

What would you like your username to be? 
'''