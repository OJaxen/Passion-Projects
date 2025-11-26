#libaries to be able to do boss damage
import math
import numbers
import random

# pre sets for inventory
sack = []

# Wind progession

# Wind path 1
def east():
    print("\nAs you walk the misty dirt path ... \n\nThe more distance you cover you start to see a oddly shaped tree ... \n\nSeeing the tree you walk up to it ... \n\nReaching the tree you are greeted ...")
    print("\nThe oddly shape tree asks a riddle?")
    for i in range(3):
        answer = input("\nI have cities, but no houses; forests, but no trees; and rivers without water. What am I? ").lower()
        if answer != 'map':
            print(f"\nIncorrect {name}")
            continue
        elif answer == 'map':
            print(f"\nCorrect {name} \n:: You pickup the key in between it's roots")
            sack.append('key')
        break
    
    if 'key' not in sack:
        print("\nOh poor soul you have died")
        breakpoint
    elif 'key' in sack:
        east2()

def east2():
    print("\nYou are confronted by a wall that can be opened with your key ")
    while True:
        options = ['open', 'explore']
        pivot = input(f"\n{name}, do you wish to open the wall or explore? \n open or explore: ").lower()
        if pivot == 'open':
            wind_boss()
            break
        elif pivot == 'explore':
            nature()
            break
        elif pivot not in options:
            print("\nChoose an option cuh ")
            continue

def nature():
    print("\nAs you explore the surrounding area... \n\nWhoosh \n\nRogue mages appear \n\nNow confronted you need to fight")
    rogue = 6
    mages = 3
    while rogue > 0:
        print("\n:: You have a spell called gale(g) :: ")
        usage = input("\nUse your spell until they're all dead: ").lower()
        if usage == 'g':
            rogue += -2
            mages += -1
            print(f"\nOnly {mages} mages left ")
            continue
        else:
            print("try again")
            continue
        break
    print("\nYou find a scroll from they're corpses... \n You have accquired a new spell (gale_storm) ")
    print("\nYou return to gate, and now open it")
    sack.append('spell_st')
    wind_boss()

# Wind path 2

def west():
    print("\nAs you continue further down the path you reach wall ... \n\nSeeing this you decide to go over ...")
    num = ['l']
    leap = 4
    while leap > 0:
        cast = input("\n:: To use gale leap type 'L' :: ").lower()
        if cast in num:
            leap += -1
            print(f"\n\n{name} only {leap}'s more leaps to go")
            continue
        elif cast not in num:
            print("\n\ntry again")
            continue
        break
    west2()

def west2():
    print("\n'Welcome to my Temple' says the monkey dressed in monk attire \n\nSince you made up here i'll teach you ...")
    year = 0
    while True:
        choice = ['yes']
        answer = input("\nAre you ready to learn? :: Yes: ").lower()
        if answer in choice:
            print("\nLets begin ...")
            break
        elif answer not in choice:
            print("\nThere was only one option boy ...")
            continue
        break
    
    for i in range(30):
        year += 1
        print(f"\nyear {year} pasts")
    print(f"\nFarewell my student\n\n :: You've accquired a new spell and key ::")
    sack.append('condense')
    sack.append('key')
    print("\nComing down from the temple you come across a gate...\n\nSeeing it you decide to enter ")
    wind_boss()

    

def wind_mage():
    print("Wind mage we have here...")
    while True:
        way = ['west','east']
        direction = input(f"\nWhich way do you seek {name}? (West or East) ").lower()
        if direction not in way:
            print("\nChoose the correct path mage")
            continue
        elif direction == 'east':
            print("\nThis path will lead you to a wise tree")
            east()
        elif direction == 'west':
            print("\nThis path will lead to future trials")
            west()
        break

#boss both paths lead to this boss

def wind_boss():
    print("\nWhat do we have here? \n\n as you enter the field you gaze upon rayquaza")
    ray = 10
    if 'spell_st' in sack:
        for i in range(3):
            heat = input("\n:: use your spells to attack the boss gale(g) and storm(st) ::").lower()
            if heat == 'g':
                ray += -2
                print(f"Rayquaza is at {ray} health")
                continue
            elif heat == 'st':
                ray += -5
                print(f"Rayquaza is at {ray} health")
                if ray == 0:
                    break
                continue
            else:
                print("didn't cast a spell, you got hit")
                continue
            break
        if ray > 0:
            print("\nRayquaza killed you, Good try traveler")
            breakpoint
        elif ray < 1:
            print("\nYou have defeated Rayquaza!!!! ")
            print("\nYou are now the archmage of his land")
            print(f"\nFarewell Archmage {name}")
            breakpoint
    elif 'condense' in sack:
        ray = 10
        for i in range(3):
            heat2 = input("\n:: use your spells to attack the boss gale(g) and condense(cd) ::").lower()
            if heat2 == 'g':
                ray += -2
                print(f"Rayquaza is at {ray} health")
                continue
            elif heat2 == 'cd':
                ray += -10
                print(f"Rayquaza is at {ray} health")
            else:
                print("didn't cast a spell, you got hit")
                continue
            break
        if ray > 0:
            print("\nRayquaza killed you, Good try traveler")
            breakpoint
        elif ray < 1:
            print("\nYou have defeated Rayquaza!!!! ")
            print("\nYou are now the archmage of his land")
            print(f"\nFarewell Archmage {name}")
            breakpoint
    else:
        print("\nWhat do we have here? \n\n as you enter the field you gaze upon rayquaza")
        ray = 10
        for i in range(3):
            heat1 = input("\n:: use your spells to attack the boss gale(g) ::").lower()
            if heat1 == 'g':
                ray += -2
                print(f"Rayquaza is at {ray} health")
                continue
            else:
                print("didn't cast a spell, you got hit")
                continue
            break
        if ray > 0:
            print("\nRayquaza killed you, Good try traveler")
            breakpoint


#Fire progession

def fire_mage():
    print("\nFire mage I see... Ahh... ")
    while True:
        way1 = ['north','south']
        direction1 = input("Would like continue North or head South? ").lower()
        if direction1 not in way1:
            print("\nChoose the correct path mage")
            continue
        elif direction1 == 'north':
            print("\n")
            north()
        elif direction1 == 'south':
            print("\n")
            south()
        break

#Fire path 1
def south():
    print("\nOn your path you find a hole covered in vines \n\n Curious you decide to burn the vines covering it ...")
    while True:
        cast7 = input("\n:: Use Fireball (F) to burn the vines :: ").lower()
        if cast7 == 'f':
            print("\nAs the vines burn to ash you find a abandon tomb that holds a butt ton of gold ...")
            sack.append('gold')
            print(f"\n:: You've accquired {sack} ::")
        else:
            print("\nCast the spell")
            continue
        break
    decision()

def decision():
    while True:
        choice4 = input("\nDo you seek to Invest(I) this gold or go to Casino(C)!!!! ").capitalize()
        if choice4 == 'I':
            invest()
            break
        elif choice4 == 'C':
            casino()
            break
        else:
            continue

def invest():
    gold = 100
    while True:
        stock = input("\nWhat do you wish to invest in :: Silver(S) or Gold(G)").lower()
        if stock ==  'g': 
            wealth = gold * 2
            wealth1 = wealth * wealth
            wealth2 = wealth1 * 2
            wealth3 = wealth2 /0.25
            print(f"\nOh my days, your wealth is now at {wealth} gold")
            print(f"\nOh my days, your wealth is now at {wealth1} gold")
            print(f"\nOh my days, your wealth is now at {wealth2} gold")
            print(f"\nOh my days, your wealth is now at {wealth3} gold")
            sack.append('total_gold')
        elif stock == 's':
            wealth4 = gold / 2
            wealthb = wealth4 / wealth4
            wealtha = wealthb * 2
            wealthc = wealtha * 0.50
            print(f"\nOh my days, your wealth is now at {wealth4} gold")
            print(f"\nOh my days, your wealth is now at {wealthb} gold")
            print(f"\nOh my days, your wealth is now at {wealtha} gold")
            print(f"\nOh my days, your wealth is now at {wealthc} gold")
            sack.append('total_gold/silver')
        else:
            continue
        break
    if 'total_gold' in sack:
        print(f"\nWith this new found wealth you see yourself at your brand new mansion fire mage {name} \n\nLiving a life of comfort from now on\n\nbye bye traveler ...")
    elif 'total_gold/silver' in sack:
        print("\nYou died from poverty")

def casino():

    cards = [2,3,4,5,6,7,8,9,10,11]

    def check():
        if hand > 21:
            print("\nYou've busted ")
        elif hand == 21:
            print("\nYou've won ")
            print("\n■■■■■■■■■■■■\n■□■■■□■■■□■■\n■■□■□■□■□■■■\n■■□■□■□■□■■■\n■■■□■■■□■■■■\n■■■■■■■■■■■■")
        elif hand < 21:
            print("\nDidn't hit the mark, You lost ")

    while True:
        card1 = random.choice(cards)
        card2 = random.choice(cards)
        hand = card1 + card2
        choice5 = input("\nDo you wish to play (P) or quit (Q) ").lower()
        if choice5 == 'p':
            print(f"\nYou cards are {card1} & {card2}")
            check1 = input("\nDo you wish you to hit (h) or stay (s) ").lower()
            if check1 == 'h':
                card = random.choice(cards)
                hand += card
                print(f"\n{card1}, {card2}, {card}")
                if hand < 21:
                    check2 = input("\nDo you wish you to hit (h) or stay (s) ").lower()
                    if check2 == 'h':
                        card4 = random.choice(cards)
                        hand += card4
                        print(f"\n{card1}, {card2}, {card}, {card4}")
                        check()
                    elif check2 == 's':
                        check()
                    else:
                        continue
                else:
                    check()
            elif check1 == 's':
                check()
        elif choice5 == 'q':
            print("\nGames over")
            break
        else:
            continue
    
    print(f"\nYou died while gambling {name}")

#Fire path 2
def north():
    def hole():
        print("\nYou find a hole covered in vines \n\n Curious you decide to burn the vines covering it ...")
        while True:
            cast7 = input("\n:: Use Fireball (F) to burn the vines :: ").lower()
            if cast7 == 'f':
                print("\nAs the vines burn to ash you find a mossy chest that holds a key ...")
                sack.append('key')
                print(f"\n:: You've accquired {sack} ::")
                gate2()
            else:
                print("\nCast the spell")
                continue
            break
    while True:
        walk = input("\nDo you seek to turn right (r) or continue forward (f) ").lower()
        if walk == 'r':
            hole()
        elif walk == 'f':
            print("\nYou stumble upon a gate but seem to not have key so you decide to explore around ...")
            hole()
        break
    
def gate2():
    speel_choice = input("\nAs you open the gate you are ambused\n\n:: Flee (F) or Attack (A) :: ").lower()
    if speel_choice == 'f':
        while True:
            flee = input("\nUse flame horse (F) to run: ").lower()
            if flee != 'f':
                continue
            else:
                print("\nYou were able to escape from the rogues\n\nAfter covering a distance you are see a figure in the distance ...")
                fire_boss()
            break
    elif speel_choice == 'a':
        rogue = 4
        while rogue > 0:
            cast2 = input("\nCast Fire Bow (B) : ").lower()
            if cast2 == 'b':
                rogue += -1
                print(f"\nYou've taken down {rogue} rogues")
                continue
            else:
                continue
            break
        print("\nYou've accquired the spell Combustion")
        sack.append('combust')
        print("\nYou were able to defeat the rogues\n\nAfter covering a distance you are see a figure in the distance ...")
        fire_boss()


def fire_boss():
    print("\nThe figure is Bidoof ...")
    bidoof = 8
    if 'combust' in sack:
        for i in range(3):
            heat = input("\n:: use your spells to attack the boss Fire Ball (F) and Combustion (CB) ::").lower()
            if heat == 'f':
                bidoof += -2
                print(f"Bidoof is at {bidoof} health")
                continue
            elif heat == 'cb':
                bidoof += -4
                print(f"Bidoof is at {bidoof} health")
                if bidoof == 0:
                    break
                continue
            else:
                print("\ndidn't cast a spell, you got hit")
                continue
            break
        if bidoof > 0:
            print("\nBidoof killed you, Good try traveler")
            breakpoint
        elif bidoof < 1:
            print("\nYou have defeated Bidoof!!!! ")
            print("\nYou are now the archmage of his land")
            print(f"\nFarewell Archmage {name}")
    else:
        for i in range(3):
            heat = input("\n:: use your spells to attack the boss Fire Ball (F) ::").lower()
            if heat == 'f':
                bidoof += -2
                print(f"\nBidoof is at {bidoof} health")
                continue
            else:
                print("\ndidn't cast a spell, you got hit")
                continue
            break
        if bidoof > 0:
            print("\nBidoof killed you, Good try traveler")
            breakpoint

# Introduction, greets and gains variable through input

print("Greetings Wanderer ...\n \nWelcome to Protoud ...")
name = input("\nWhat might be your name? ... ")

#first choice, print greets player, list allows for the progession [], the loop allows for it to keep going until a condition is met.
 
print(f"\nOh {name}, a vast world lays ahead...")
affinity = ['fire','wind']

while True:
    main_choice = input("\nChoose your affinty: Fire or Wind? ").lower()
    
    if main_choice not in affinity:
        print("\nChoose an Affinity")
        continue
    elif main_choice in affinity:
        if main_choice == 'fire':
            fire_mage()
        else:
            wind_mage()
    break

