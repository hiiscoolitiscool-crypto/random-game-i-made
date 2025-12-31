import random
import time
import string
import sys

def main():
    print("Welcome to the randomest thing ever")
    print("pls put something (like anything)")

    user_input = input("> ").lower()

    if len(user_input) > 1:
        # Pick random letter from input
        chosen_letter = random.choice(user_input)
        # Activate ability of chosen letter
        activate_letter_ability(chosen_letter)
    else:
        # If single letter, activate directly
        activate_letter_ability(user_input)


def activate_letter_ability(letter):
    if letter == "q":
        print("ok ill take you to the backrooms cuz i want to")
        time.sleep(1)
        print('bye have fun')
        time.sleep(1)
        backrooms()

    elif letter == "w":
        print('well well well')
        time.sleep(1)
        print('guess you can play tic tac toe cuz i said so')
        time.sleep(1)
        print('btw if you lose you will be sent to da backrooms\n')
        tic_tac_toe()

    elif letter == "e":
        print("welp loocky like your computah is gonna explode ")
        time.sleep(1)
        print(' have fun seeing your computah exploding and setting the house on fire')
        time.sleep(1)
        random_letter_spam()

    elif letter == "r":
        print("Alright, get ready to race your typing skills!")
        time.sleep(1)
        typeracer()

    elif letter == "t":
        print ('find some gold and give it to me or else you shall be taken to da backrooms')
        time.sleep(1)
        treasure_hunt()

    elif letter == "y":
        guessing_game()

    elif letter == "p":
        prison_escape()

    else:
        print(f"You typed '{letter}' but nothing special happens.")
        main()


def backrooms():
    print("\nYou noclip through the floor...")
    time.sleep(1)
    print("You are in the Backrooms.")
    print("Type LEFT or RIGHT to move.\n")

    while True:
        choice = input("> ").lower()

        if choice == "left" or choice == "right":
            print("You walk down the hallway...")
            time.sleep(1)

            # random chance to restart
            chance = random.randint(1, 4)  # 1 in 4 chance

            if chance == 1:
                print("\nThe walls distort.")
                time.sleep(1)
                print("Reality breaks.")
                time.sleep(1)
                print("You wake up.\n")
                main()   # 🔁 RESTART PROGRAM
                return
            else:
                print("The room looks the same. Keep moving.\n")

        else:
            print("Only LEFT or RIGHT...\n")


def tic_tac_toe():
    board = [" " for _ in range(9)]

    def print_board():
        print(f"""
 {board[0]} | {board[1]} | {board[2]}
-----------
 {board[3]} | {board[4]} | {board[5]}
-----------
 {board[6]} | {board[7]} | {board[8]}
""")

    def check_winner(player):
        win_conditions = [
            [0,1,2], [3,4,5], [6,7,8],  # rows
            [0,3,6], [1,4,7], [2,5,8],  # columns
            [0,4,8], [2,4,6]            # diagonals
        ]
        for condition in win_conditions:
            if all(board[i] == player for i in condition):
                return True
        return False

    def check_tie():
        return all(space != " " for space in board)

    def player_move():
        while True:
            move = input("Choose your move (1-9): ")
            if move.isdigit():
                idx = int(move) - 1
                if 0 <= idx <= 8:
                    if board[idx] == " ":
                        board[idx] = "X"
                        return
                    else:
                        print("That spot is taken!")
                else:
                    print("Move must be 1-9")
            else:
                print("Invalid input, enter a number 1-9")

    def computer_move():
        available = [i for i, spot in enumerate(board) if spot == " "]
        move = random.choice(available)
        board[move] = "O"
        print(f"Computer chose position {move + 1}")

    print_board()

    while True:
        player_move()
        print_board()

        if check_winner("X"):
            print("Congrats! You won!")
            main()  # Back to main menu after winning
            return

        if check_tie():
            print("It's a tie!")
            main()
            return

        computer_move()
        print_board()

        if check_winner("O"):
            print("wamp wamp backroom time for you...")
            time.sleep(1)
            backrooms()
            return

        if check_tie():
            print("It's a tie!")
            main()
            return


def random_letter_spam():
    try:
        while True:
            batch = ''.join(random.choices(string.ascii_letters, k=10))  # 10 letters at once
            sys.stdout.write(batch)
            sys.stdout.flush()
    except KeyboardInterrupt:
        print("\nStopped random letter spam. Returning to main menu...\n")
        main()


def typeracer():
    phrases = [
        "this is a copy version of typeracer so plssssssss dont report this cuz i will crash out if you do",
        "Hello world - python",
        "this is the randomest game ever i hope you like it and i hope this is your second computer cuz the first one exploded now you know not to press e",
        "hihihihihihihihihihihihihihihihihihihihi",
        "spam time fiseufgiysgefuygsiyeufgseuifgiuydhgfeyuihgsuiyhgefuidghiuyersuihuihrsofiuhyrsirushuhghyuawfeiri;ojgtuiglk.lofazwegrlhjbagureshlkwdayrhliukeguyhrshlikjfeugresiloefugklrebhlys",
        "i would love it if i get send to the backrooms cuz its fun dont ask why",
    ]

    phrase = random.choice(phrases)
    print("\nType this phrase exactly as fast as you can:")
    print(f'"{phrase}"\n')

    start_time = time.time()
    user_input = input("> ")
    end_time = time.time()
    time_taken = end_time - start_time

    spinner_max = 5
    spinner_progress = 0
    segment_size = max(1, len(phrase) // spinner_max)  # letters per spinner step

    # Check letter by letter
    for i, (input_char, target_char) in enumerate(zip(user_input, phrase)):
        if input_char == target_char:
            # Correct letter increases spinner progress
            if (i + 1) % segment_size == 0:
                spinner_progress += 1
                print(f"Spinner progress: {spinner_progress}/{spinner_max}")
                if spinner_progress >= spinner_max:
                    print("well time to go to da backrooms")
                    time.sleep(2)
                    backrooms()
                    return
        else:
            print(f"you suck at typing go to the backrooms")
            time.sleep(2)
            backrooms()
            return

    # Check if typed whole phrase (length)
    if len(user_input) != len(phrase):
        print("too short/too long go to the backrooms ")
        time.sleep(2)
        backrooms()
        return

    # If passed all checks:
    print(f"Nice! You typed it correctly in {time_taken:.2f} seconds.")
    print("You win! Back to main menu.\n")
    main()


def treasure_hunt():
    print("\nWelcome to the Treasure Hunt!")
    print("You are in a 3x3 grid room (positions 0,0 to 2,2).")
    print("Find the hidden treasure by moving: up, down, left, right.")
    print("If you take more than 10 moves, you get lost in the Backrooms!\n")

    # Player starts in center
    player_pos = [1, 1]
    # Treasure is at a random position different from player start
    treasure_pos = [random.randint(0, 2), random.randint(0, 2)]
    while treasure_pos == player_pos:
        treasure_pos = [random.randint(0, 2), random.randint(0, 2)]

    moves = 0

    def distance(p1, p2):
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])  # Manhattan distance

    while True:
        print(f"Your position: {player_pos}, Moves left: {10 - moves}")
        cmd = input("Move (up/down/left/right): ").lower()

        if cmd == "up" and player_pos[1] > 0:
            player_pos[1] -= 1
        elif cmd == "down" and player_pos[1] < 2:
            player_pos[1] += 1
        elif cmd == "left" and player_pos[0] > 0:
            player_pos[0] -= 1
        elif cmd == "right" and player_pos[0] < 2:
            player_pos[0] += 1
        else:
            print("Invalid move or edge of the room!")
            continue

        moves += 1

        if player_pos == treasure_pos:
            print("\nYou found the treasure! Congrats!\n")
            main()
            return

        if moves > 10:
            print("\nYou took too long and got lost... sending you to the Backrooms...\n")
            time.sleep(2)
            backrooms()
            return

        # Give hint if closer or farther
        dist = distance(player_pos, treasure_pos)
        print(f"You sense the treasure is {dist} moves away.\n")


def guessing_game():
    print("\nWelcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 10.")
    print("You have 3 tries to guess it correctly.\n")

    secret_number = random.randint(1, 10)
    tries = 0
    max_tries = 3

    while tries < max_tries:
        guess = input(f"Try {tries + 1}: Your guess? ")
        if not guess.isdigit():
            print("Please enter a valid number!")
            continue
        guess = int(guess)

        if guess == secret_number:
            print("You guessed it! Congrats!\n")
            main()
            return
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        tries += 1

    print("\nYou failed too many times. Off to the Prison you go...\n")
    time.sleep(2)
    prison_escape()


def prison_escape():
    print("\nYou find yourself locked in a prison cell.")
    print("You can try to DIG your way out or RUN during guard patrols.")
    print("But beware, getting caught means you lose!")
    print("To avoid getting caught, you must type 'x' quickly multiple times!\n")

    digging_progress = 0
    required_digging = 5  # steps needed to dig out

    def quick_typing_challenge(required_presses=10, time_limit=5):
        """
        User must type 'x' key required_presses times within time_limit seconds.
        Returns True if succeeded, False if failed.
        """
        print(f"Type 'x' {required_presses} times as fast as you can within {time_limit} seconds!")

        start_time = time.time()
        presses = 0

        while presses < required_presses:
            user_input = input("> ").lower()
            current_time = time.time()
            if current_time - start_time > time_limit:
                print("Time's up!")
                return False

            presses += user_input.count('x')
            print(f"Progress: {presses}/{required_presses}")

        return True

    def holding_cell():
        print("\nYou got caught and thrown into the holding cell.")
        print("You must wait 1 minute before going back to your prison cell haha looks like a skill isue\n")
        for remaining in range(60, 0, -1):
            print(f"Waiting... {remaining} seconds remaining", end='\r')
            time.sleep(1)
        print("you shawll be sent back to prison")

    while True:
        action = input("(dig/run): ").lower()

        if action == "dig":
            print("go dig haha!")
            success = quick_typing_challenge(required_presses=10, time_limit=5)

            if success:
                digging_progress += 1
                print(f"You dig carefully... progress: {digging_progress}/{required_digging}")
                if digging_progress >= required_digging:
                    print("you escaped somehow even though its a top secrity prison")
                    main()
                    return
            else:
                holding_cell()
                # After waiting, back to prison cell to try again
                digging_progress = 0  # reset digging progress

        elif action == "run":
            print("You attempt to run during a guard patrol!")
            success = quick_typing_challenge(required_presses=15, time_limit=5)

            if success:
                print("how did you run away")
                main()
                return
            else:
                holding_cell()
                # After waiting, back to prison cell to try again
                digging_progress = 0  # reset digging progress

        else:
            print("Invalid choice. Type 'dig' or 'run'.")



if __name__ == "__main__":
    main()
