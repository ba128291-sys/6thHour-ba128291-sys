#Name: Bensen Avans
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}


print("Welcome to Baldur's Gate 3. (prototype) ")

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

print("You are currently playing as Laezal.")

print("As you walk down a long dark hallway you encounter an Orc.")

print("Roll the dice to determine who goes first")


hero_roll = random.randint(1,20)
print(hero_roll + 1)


orc_roll = random.randint(1,20)
print(orc_roll)



# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

laezal_HP = 48 + 17
print("Laezal's current health is", laezal_HP)

orc_HP = 15 + 13
print("Orc's current health is", orc_HP)


d20 = random.randint(1,20)


# 3. If the attack hits, roll damage and subtract it from the target's hit points.
laezal_attack = d20 + 6
orc_attack = d20 + 5

if hero_roll >= orc_roll:
    while True:
        print("Laezal's health is", laezal_HP)
        print("Laezal attacks")
        if laezal_attack == 13 or laezal_attack >= 13:
            print("Laezal hit the orc")
            orc_HP -= laezal_attack
        else:
            print("Laezal missed the orc")
        print("Orc's health is", orc_HP)
        print("Orc attacks")
        if orc_attack == 17 or orc_attack >= 17:
            print("Orc hit Laezal")
            laezal_HP -= orc_attack
        else:
            print("Orc missed")
        if laezal_HP <= 0:
            print("Laezal has died, Orc won")
        elif orc_HP <= 0:
            print("Orc has died, Laezal won")
            break
else:
    while True:
        print("Orc's health is", orc_HP)
        print("Orc attacks")
        if orc_attack == 17 or orc_attack >= 17:
            print("Orc hit Laezal")
            laezal_HP -= orc_attack
        else:
            print("Orc missed Laezal")
        print("Laezal's health is", laezal_HP)
        print("Laezal attacks")
        if laezal_attack == 13 or laezal_attack >= 13:
            print("Laezal hit the orc")
            orc_HP -= laezal_attack
        else:
            print("Laezal missed the orc")
        if laezal_HP <= 0:
            print("Laezal has died, Orc won")
        elif orc_HP <= 0:
            print("Orc has died, Laezal won")
            break






# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.