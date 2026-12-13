import random
import copy
import time

logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""
correct_answer = False

cards = ['A', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'J', 'Q','K']

def computer_hand(c_cards):
    card_total = 0
    if len(c_cards) ==0:
        c_cards.append(random.choice(cards))
        c_cards.append(random.choice(cards))
    else:
        c_cards.append(random.choice(cards))
    ui_cards = c_cards.copy()
    for card in c_cards:
        if card == 'K' or card == 'J' or card == 'Q':
            position = c_cards.index(card)
            c_cards[position] = 10
        elif card == 'A':
            position = c_cards.index(card)
            c_cards[position] = 11
    for card in c_cards:
        card_total+=card
    for card in ui_cards:
        if card == 'A' and card_total > 21:
            card_total -= 10

    return ui_cards, card_total

def user_hand(u_cards):
    card_total = 0
    if len(u_cards) == 0:
        u_cards.append(random.choice(cards))
        u_cards.append(random.choice(cards))
    else:
        u_cards.append(random.choice(cards))
    ui_cards = u_cards.copy()
    for card in u_cards:
        if card == 'K' or card == 'J' or card == 'Q':
            position = u_cards.index(card)
            u_cards[position] = 10
        elif card == 'A':
            position = u_cards.index(card)
            u_cards[position] = 11
    for card in u_cards:
        card_total += card
    for card in ui_cards:
        if card == 'A' and card_total >21:
            card_total-=10
    return ui_cards, card_total
def black_jack(logo):
    print(logo)
    game_over = False
    user_hits = 0
    user_cards = []
    cp_stands = False
    computer_cards = []
    while not game_over:
        while user_hits <=3:
            (user_cards,total_count) = user_hand(user_cards)
            if not cp_stands:
                (computer_cards, total_count_cp) = computer_hand(computer_cards)
            if total_count_cp >= 17:
                cp_stands = True
            print("Your cards: \n",user_cards)
            print("Computer's first card: \n",computer_cards[0])
            if total_count == 21 and total_count_cp == 21:
                time.sleep(1)
                print("Your Score: \n",total_count)
                time.sleep(1)
                print("Computer's cards: \n", computer_cards)
                time.sleep(1)
                print("Computer Final Score: \n",total_count_cp)
                time.sleep(1)
                print("You both hit Blackjack! Its a draw!")
                game_over = True
                break
            elif total_count > 21:
                time.sleep(1)
                print("Your Score: \n", total_count)
                print("You busted. You lose")
                game_over = True
                break
            elif total_count == 21 and total_count_cp != 21:
                time.sleep(1)
                print("Your Score: \n", total_count)
                time.sleep(1)
                print("Computer's cards: \n", computer_cards)
                time.sleep(1)
                print("You hit Blackjack! You win.")
                game_over = True
                break
            elif total_count_cp == 21 and total_count !=21:
                time.sleep(1)
                print("Your Score: \n", total_count)
                time.sleep(1)
                print("Computer's cards: \n", computer_cards)
                time.sleep(1)
                print("The computer hit Blackjack. You lost!")
                game_over = True
                break
            elif total_count_cp > 21:
                time.sleep(1)
                print("Computer's cards: \n", computer_cards)
                time.sleep(1)
                print("Computer's Score: \n", total_count_cp)
                time.sleep(1)
                print("Computer busted. You win!")
                game_over = True
                break
            choice = input("Type \'y\' to get another card, type \'n\' to stand: \n").lower()
            if choice == 'n':
                while total_count_cp <17 and user_hits <=3:
                    (computer_cards, total_count_cp) = computer_hand(computer_cards)
                    user_hits+=1
                break

            elif choice == 'y':
                continue
            user_hits+=1
        if game_over == True:
            break
        if total_count_cp > 21:
            time.sleep(1)
            print("Computer's cards: \n", computer_cards)
            time.sleep(1)
            print("Computer's Score: \n", total_count_cp)
            time.sleep(1)
            print("Computer busted. You win!")
            game_over = True
        elif total_count > total_count_cp:
            time.sleep(1)
            print("Your cards: \n",user_cards)
            time.sleep(1)
            print("Your Score: \n", total_count)
            time.sleep(1)
            print("Computer's cards: \n", computer_cards)
            time.sleep(1)
            print("Computer's Score: \n", total_count_cp)
            time.sleep(1)
            print("Congratulations You win!")
            game_over = True
        elif total_count == total_count_cp:
            time.sleep(1)
            print("Your cards: \n", user_cards)
            time.sleep(1)
            print("Your Score: \n", total_count)
            time.sleep(1)
            print("Computer's cards: \n", computer_cards)
            time.sleep(1)
            print("Computer's Score: \n", total_count_cp)
            print("Its a draw!")
            game_over = True
        else:
            time.sleep(1)
            print("Your cards: \n", user_cards)
            time.sleep(1)
            print("Your Score: \n", total_count)
            time.sleep(1)
            print("Computer's cards: \n", computer_cards)
            time.sleep(1)
            print("Computer's Score: \n", total_count_cp)
            time.sleep(1)
            print("Sorry you lose! :(")
            game_over = True
while not correct_answer:
    answer = input("Do you want to play a game of Blackjack? Type \'y\' or \'n\': " ).lower()
    if answer != 'y' and answer !='n':
        print("Please enter 'Y or 'N'")
        continue
    correct_answer = True
while answer == 'y':
    black_jack(logo)
    correct_answer = False
    while not correct_answer:
        answer = input("Do you want to play a game of Blackjack? Type \'y\' or \'n\': ").lower()
        if answer != 'y' and answer != 'n':
            print("Please enter 'Y or 'N'")
            continue
        correct_answer = True
