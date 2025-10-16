import random
import time
import sys

def casino_spin_animation(options, winner):
    print("\nSpinning the winner ball...", end="\n\n")
    spin_cycles = 20  # number of spins

    for i in range(spin_cycles):
        current = random.choice(options)
        sys.stdout.write(f"\r🎱 {current} ")
        sys.stdout.flush()
        time.sleep(0.1 + i*0.01)  # slow down gradually

    # Final winner
    sys.stdout.write(f"\r🏆 Winner: {winner}! 🏆\n\n")
    sys.stdout.flush()

def fight_game():
    print("\n=== Welcome to the Random Fight Simulator! ===\n")

    # Get player names
    player1 = input("Enter Player 1 name: ")
    player2 = input("Enter Player 2 name: ")

    # Players place bets
    print("\nChoices: 1 = Blue, 2 = Red, 3 = Nobody (Draw)")
    bet1 = 0
    while bet1 not in [1,2,3]:
        try:
            bet1 = int(input(f"{player1}, place your bet: "))
        except:
            continue

    bet2 = 0
    while bet2 not in [1,2,3]:
        try:
            bet2 = int(input(f"{player2}, place your bet: "))
        except:
            continue

    # Fighter stats
    blue_health = 100
    red_health = 100

    # Cooldowns
    blue_cd = 0
    red_cd = 0

    round_counter = 1

    # Fight loop
    while blue_health > 0 and red_health > 0:
        print(f"\n--- Round {round_counter} ---")

        # Blue attack
        if blue_cd == 0:
            attack = random.choice(["punch","kick","fireball"])
            damage = random.randint(5,25)
            red_health -= damage
            red_health = max(red_health,0)
            print(f"Blue attacks with {attack} and deals {damage} damage! Red health = {red_health}")
            blue_cd = random.randint(1,3)
        else:
            blue_cd -=1

        # Red attack
        if red_cd ==0:
            attack = random.choice(["punch","kick","fireball"])
            damage = random.randint(5,25)
            blue_health -= damage
            blue_health = max(blue_health,0)
            print(f"Red attacks with {attack} and deals {damage} damage! Blue health = {blue_health}")
            red_cd = random.randint(1,3)
        else:
            red_cd -=1

        # Random heal events
        if random.random() < 0.1:
            heal = random.randint(5,15)
            blue_health += heal
            blue_health = min(blue_health,100)
            print(f"Blue gets a lucky heal of {heal}! Blue health = {blue_health}")
        if random.random() > 0.9:
            heal = random.randint(5,15)
            red_health += heal
            red_health = min(red_health,100)
            print(f"Red regenerates {heal} health! Red health = {red_health}")

        time.sleep(0.5)
        round_counter +=1

    # Decide random outcome
    outcome = random.choice(["Blue","Red","Draw"])
    
    # Casino-style winner reveal
    casino_spin_animation(["Blue","Red","Draw"], outcome)

    # Betting results
    bets = {1:"Blue",2:"Red",3:"Draw"}
    print("\n--- Bet Results ---")
    if bets[bet1]==outcome:
        print(f"{player1} won the bet! ✅")
    else:
        print(f"{player1} lost the bet! ❌")

    if bets[bet2]==outcome:
        print(f"{player2} won the bet! ✅")
    else:
        print(f"{player2} lost the bet! ❌")

    # Ask to reset
    reset = input("\nPress R to play again, or any other key to quit: ").strip().upper()
    if reset == "R":
        return True
    return False

# Main loop
while True:
    restart = fight_game()
    if not restart:
        print("\nThanks for playing! 👋")
        break
