import random

# secret number constants
LOWEST_NUMBER = 1000
BIGGEST_NUMBER = 9999
LENGTH_OF_NUMBER = 4

def get_secret_number() -> str:
    """
    Generate a number with unique digits and no leading zero.
    :return: generated secret number with unique digits.
    """
    # create list of digits from 0 to 9
    digits = list(range(10))

    # randomly pick one number from 1 to 9 (to skip leading zero)
    first_digit = random.choice(digits[1:])
    # create list of digits different from the first digit
    other_digits = [digit for digit in digits if digit != first_digit]

    # from the other_digits, using random.sample pick (LENGTH_OF_NUMBER - 1) unique digits
    other_digits = random.sample(other_digits, LENGTH_OF_NUMBER - 1)

    # now join everything to one number (in string) and return
    return str(first_digit) + ''.join(map(str, other_digits))

SECRET_NUMBER = get_secret_number()

def print_greetings():
    """
    Print the greetings message.
    """
    print('''
Hi there!
-----------------------------------------------
I've generated a random 4 digit number for you.
Let's play a bulls and cows game.
-----------------------------------------------
Enter a number:
-----------------------------------------------''')

def check_guess(guess: str) -> bool:
    """
    Check if the guess:
    1. has correct length
    2. is digit
    3. doesn't contain leading zero
    4. has all digits unique.

    :param guess:   user's guess.
    :return: if the guess meets all conditions.
    """
    # check length of guess
    if len(guess) == len(SECRET_NUMBER):
        # check if guess is number
        if guess.isdigit():
            # check if number starts with 0
            if guess[0] != "0":
                # finally check if guess contains duplicates - by comparing length of guess
                # with length of set for the guess (as set removes duplicates)
                if len(guess) == len(set(guess)):
                    return True
                else:
                    print("Your guess contains duplicates.")
            else:
                print("Your guess starts with 0.")
        else:
            print("Your guess isn't a number.")
    else:
        # check if guess is shorter than the secret number
        if len(guess) < len(SECRET_NUMBER):
            print("Your guess is shorter than the secret number.")
        else:
            print("Your guess is longer than the secret number.")
    return False

def count_bulls_and_cows(guess: str) -> tuple[int, int]:
    """
    Count the number of bulls (how many digits are the same on same indexes)
    and the number of cows (how many digits are in the secret number, but on different places).

    :param guess:   user's guess.
    :return: number of bulls and cows.
    """
    bulls = 0
    cows = 0

    index = 0

    for digit in guess:
        if digit in SECRET_NUMBER:
            if digit == SECRET_NUMBER[index]:
                bulls += 1
            else:
                cows += 1
        index += 1

    return bulls, cows

def guess_number(num_of_guesses: int) -> bool:
    """
    Contains whole logic of the game, where user writes his guess,
    the guess is checked if it meets all conditions, and then calculated how many bulls and cows are there.
    :param num_of_guesses:  number of guesses used until now.
    :return:    if the secret number was guessed
    """
    user_input = input(">>> ")
    if check_guess(user_input):
        bulls_cows = count_bulls_and_cows(user_input)

        if bulls_cows[0] == LENGTH_OF_NUMBER:
            print("Correct, you've guessed the right number ")
            print(f"in {num_of_guesses} {'guess' if num_of_guesses == 1 else 'guesses'}.")
            print("-----------------------------------------------")
            print("That's amazing!")
            return True
        else:
            print(f"{bulls_cows[0]} {'bull' if bulls_cows[0] == 1 else 'bulls'}, {bulls_cows[1]} {'cow' if bulls_cows[1] == 1 else 'cows'}")
    print("-----------------------------------------------")
    return False

if __name__=="__main__":
    print_greetings()
    num_of_guesses = 0

    while True:
        num_of_guesses += 1
        if guess_number(num_of_guesses):
            break