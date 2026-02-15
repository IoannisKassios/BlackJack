import random

cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
card_values = {
    "A": [1, 11],  # Ace can be 1 or 11
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10
    }

r = 1
player = 0
comp = 0
print("----WELCOME TO BLACKJACK----")
while True:    
    print("---------------------------------------------")
    print(f"ROUND {r}!")
    print("Your turn!")
    playerSlot = []
    while True:
        choice = input("Do you want to draw a card? (y, n) (q to quit): ").lower()
        if choice == "y":
            draw = random.choice(cards)
            print(f"\nYou drew {draw}!")

        #ACE
            if draw == "A":
                ace = input("Do you want the Ace to be 1 or 11?: ").strip()
                if ace == "1":
                    playerSlot.append(1)
                elif ace == "11":
                    playerSlot.append(11)
                else:
                    print("Cheated, burning the card.")
            else:
                playerSlot.append(card_values[draw])

            print(f"Your hand is {playerSlot}, Total value is: {sum(playerSlot)}\n")
        if sum(playerSlot) > 21:
            print("\nYou lost.")
            playerSlot = []
            break

        elif choice == "n":
            break
        elif choice == "q":
            print(f"Player Score = {player}")
            print(f"Computer Score = {comp}")
            exit()
        elif choice != "y" and choice != "n" and choice != "q":
            print("Invalid. Please enter 'y' or 'n' or 'q': ")



    # End of player's turn, Computer's Turn!
    print(end='\n')
    print("---------------------------------------------")
    print("Computer's Turn!")

    computerAce = ["1", "11"]
    computerSlot = []
    for i in range(3):
        draw = random.choice(cards)
        print(f"The computer drew {draw}!")
        if draw == "A":
            ace = random.choice(computerAce)
            if ace == "1":
                computerSlot.append(1)
                print("The computer chose 1!")
            elif ace == "11":
                computerSlot.append(11)
                print("The computer chose 11!")
        else:
            computerSlot.append(card_values[draw])
        
    print(f"The computer's hand is {computerSlot}, Total value is: {sum(computerSlot)}")

    if sum(computerSlot) > 21:
        print("\nComputer lost!")
        player += 1
    elif sum(computerSlot) > sum(playerSlot):
        print("\nComputer wins!")
        comp += 1
    else:
        print("\nPlayer wins!")
        player += 1

    print("---------------------------------------------")
    again = input("Play another round? (y/n): ").lower()
    if again != "y":
        break
    r += 1

print(f"Player Score = {player}")
print(f"Computer Score = {comp}")