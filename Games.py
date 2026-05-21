import random

def Rock_Paper_Scissors():
    print('WELCOME TO ROCK, PAPER, SCISSORS GAME')
    choices = ('r','p','s')
    while True :
        player_choice = input('Rock, Paper or Scissors (r,p,s)? : ')
        if player_choice in choices :
            computer_choice = random.choice(choices)
            if ((computer_choice == 'r' and player_choice == 'p') or
            (computer_choice == 'p' and player_choice == 's') or
            (computer_choice == 's' and player_choice == 'r')) :
                print('Player Wins!!')
            elif computer_choice == player_choice :
                print('Its A TIE!!')
            else :
                print('Computer Wins!!')     
        else :
            print('Invalid Choice Entered') 

        play_again = input('Do You Wish To Play Again? (y/n) : ')
        if play_again != 'y' :
            print('Thank You For Playing')
            break
        Rock_Paper_Scissors()      

def Number_Guesser():
    print('WELCOME TO NUMBER GUESSING GAME')
    num = random.randint(1,100)
    while True :
        guess = int(input('Guess A Number Betweek 1 to 100 : '))
        if num == guess :
            print('That Was Spot ON!! YOU WIN')
            break
        elif num > guess :
            print('You are TOO LOW Guess Again')
        elif num < guess :
            print('You are TOO HIGH Guess Again') 
        else :
            print('Invalid Entry')

        play_again = input('Do You Wish To Play Again? (y/n) : ')
        if play_again != 'y' :
            print('Thank You For Playing')
            break
        Number_Guesser()            

def Dice_Roll():
    print('WELCOME TO DICE ROLLING GAME')
    while True : 
        choice = input('Roll Dice?(y/n) : ').lower()
        dice = int(input('How Many Dice Would You Like To Play With : '))
        if choice == 'y' :
            rolls = []
            for i in range(dice):
                rolls.append(random.randint(1,6))
                print(f'Dice Rolled : {rolls[i]}')
        elif choice == 'n' :
            print('Thank You For Playing')
            break
        else :
            print('SORRY! Wrong Choice Entered!!')
        
        play_again = input('Do You Wish To Play Again? (y/n) : ')
        if play_again != 'y' :
            print('Thank You For Playing')
            break
        Dice_Roll()

def Tic_Tac_Toe():
    board=[" "]*9
    user=input("Choose X or O: ").upper()
    player="X"

    print("Tic Tac Toe")
    print("1 | 2 | 3")
    print("4 | 5 | 6")
    print("7 | 8 | 9")

    while True:
        print(f"\n {board[0]} | {board[1]} | {board[2]}")
        print("---+---+---")
        print(f" {board[3]} | {board[4]} | {board[5]}")
        print("---+---+---")
        print(f" {board[6]} | {board[7]} | {board[8]}")

        if player==user:
            move=int(input(f"\nPlayer {user}, choose (1-9): "))-1
            if move<0 or move>8 or board[move]!=" ":
                print("Invalid move, try again!")
                continue
        else:
            empty=[i for i in range(9) if board[i]==" "]
            move=random.choice(empty)
            print("\nCPU chose:",move+1)

        board[move]=player
        wins=[
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for w in wins:
            if board[w[0]]==board[w[1]]==board[w[2]]!=" ":
                print(f"\n {board[0]} | {board[1]} | {board[2]}")
                print("---+---+---")
                print(f" {board[3]} | {board[4]} | {board[5]}")
                print("---+---+---")
                print(f" {board[6]} | {board[7]} | {board[8]}")
                if player==user:
                    print("\nPlayer Wins!")
                else:
                    print("\nCPU Wins!")
                return

        if " " not in board:
            print("\nDraw")
            return

        player="O" if player=="X" else "X"

def Word_Scramble():
    words=["computer","game","geography","processor",
           "newtworks","freedom","purpose","conscious","creativity",
           "hope","dream","truth","mind","belief","memory","choice",
        ]
    word=random.choice(words)
    scrambled="".join(random.sample(word,len(word)))

    print("Word Scramble Game")
    print("Guess the word:",scrambled)

    attempts=5
    while attempts>0:
        guess=input("Your guess: ").lower()
        if guess==word:
            print("You Guessed The Word Correctly !")
            return
        else:
            attempts-=1
            print("Wrong,",attempts,"Attempts Left")

    print("You lost! Word was:",word)

while True:
    print('WELCOME TO MENU DRIVEN GAMES')
    print('1.Rock, Paper, Scissors \n2.Number Guessing Game \n3.Dice Rolling Game \n4.Tic-Tac-Toe \n5.Scrambled Word Guessing \n6.Exit')
    game_choice = input('Which Game Would You Like To Play : ')
    if game_choice == '1':
        Rock_Paper_Scissors()
    elif game_choice == '2':
        Number_Guesser()
    elif game_choice == '3':
        Dice_Roll()
    elif game_choice == '4':
        Tic_Tac_Toe()
    elif game_choice == '5':
        Word_Scramble()
    elif game_choice == '6':
        exit()
    else:
        print('Wrong Choice Entered! Please Enter A Valid Choice')