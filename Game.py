import time
import random


def print_pause(message_to_print):
    print(message_to_print)
    time.sleep(2)


def intro():
    print_pause("You are walking down a quiet path at sunset...")
    print_pause("Soon, you arrive at a crossroads.")
    print_pause("People say that one path is safe...")
    print_pause("and the other is dangerous.")
    print_pause("But no one knows which is which.")
    print_pause("You must choose.")
    first_choice()


def first_choice():
    x = input(("Enter 1 to take the forest path. \n"
               "Enter 2 to head toward the city."))
    if x == "1":
        forest_path(x)
    elif x == "2":
        city_path(x)
    else:
        print_pause("sorry i did not get it can you tell me again ?")
        first_choice()


def forest_path(x):
    print_pause("You walk into the forest...")
    print_pause("The air feels strange, and it's very quiet.")
    second_choice(x)


def city_path(x):
    print_pause("You walk toward the city...")
    print_pause("The lights are bright, but something feels uncertain.")
    second_choice(x)


def second_choice(x):
    y = input(("Enter 1 to keep going. \n"
               "Enter 2 to go back."))
    if y != "1" and y != "2":
        print_pause("sorry i did not get it can you tell me again ?")
        second_choice(x)
    else:
        last_step(x, y)


def winning():
    print_pause("You made the right choice.")
    print_pause("You continue forward and find a safe place.")
    print_pause("You feel a sense of relief... you are safe.")
    print_pause("You win!")


def losing():
    print_pause("That was not the right choice.")
    print_pause("You realize too late that the path is dangerous.")
    print_pause("There is no way out.")
    print_pause("You lose.")


def last_step(x, y):
    forest = random.choice([True, False])
    if forest:
        if (x == "1" and y == "1") or (x == "2" and y == "2"):
            winning()
        else:
            losing()
    else:
        if (x == "2" and y == "1") or (x == "1" and y == "2"):
            winning()
        else:
            losing()
    end_restart()


def end_restart():
    d = input("Would you like to play again? (yes/no)").lower()
    if d == "yes":
        intro()
    elif d == "no":
        print_pause("Thank you, see you next time :)")
    else:
        print_pause("sorry i did not get it can you tell me again ?")
        end_restart()


intro()
