import random                                         # USER SIDE CODE STARTS
import time
while True:
    print('\n1. SNAKE 🐍\n2. WATER 💧\n3. GUN 🔫\n') 
    user_choice = int(input('Enter your choice from the above list: '))
    if user_choice == 1:
        choice = 'SNAKE 🐍'
        print(f'You chose: {choice}')
    elif user_choice == 2:
        choice = 'WATER 💧'
        print(f'You chose: {choice}')
    elif user_choice == 3:
        choice = 'GUN 🔫'
        print(f'You chose: {choice}')
    else:
        print('\nOOPS! Invalid input. Let\'s start again.')
        time.sleep(1)
        continue                                      # USER SIDE CODE ENDS

    print('\nLet my program choose...')                     # COMPUTER SIDE CODE STARTS
    time.sleep(2)
    comp_choice = (random.choice([1, 2, 3]))
    if comp_choice == 1:
        comp_choice1 = 'SNAKE 🐍'
        print(f'My program choosed: {comp_choice1}')
    elif comp_choice == 2:
        comp_choice1 = 'WATER 💧'
        print(f'My program choosed: {comp_choice1}')
    elif comp_choice1 == 3:
        comp_choice1 = 'GUN 🔫'
        print(f'My program choosed: {comp_choice1}')       # COMPUTER SIDE CODE ENDS

    # CODE THAT WILL CHOOSE WHO IS THE WINNER
    result_matrix = [
        [0,1,2],
        [2,0,1],
        [1,2,0]
    ]
    result = result_matrix[user_choice-1][comp_choice-1]
    if result == 0:
        print("\nIt's a draw! 😐")
    elif result == 1:
        print("\nYou win! 😄")
    elif result == 2:
        print("\nComputer wins! 😞")
    que = input('\nDo you want to continue (y/n): ')

    if que == 'y':
        continue
    elif que == 'n':
        print('\nThanks for playing, hope we will meet again :)\nHAVE A NICE DAY!')
        break
    else:
        print('\nYou entered wrong answer, program wil be closed.')
        break
