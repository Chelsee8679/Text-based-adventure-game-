import os
os.system("clear")
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pause(seconds):
    time.sleep(seconds)
    
def intro():
    clear_screen()
    print("""
    --------------------------------------------------------
     ~~~~~~~~~~~~  📚    ESCAPE   SCHOOL   📚 ~~~~~~~~~~~~~~
    --------------------------------------------------------
          """)
    
    print("""
    You are so tired, you do not want to be at school. You have a big test today and 
    you did not study even a bit. As you stroll the halls you try to think of a plan
    to escape school. 
    
    """)
    pause(4.5)
    
    choice = input("Do you go to 'class' or 'skip'? ").lower()
    
    if choice == "class":
        classo()
    elif choice == "skip":
        bathroom()
    else:
        print("You stood in the hall the whole day frozen until Mr. Wheathers dragged you out of the school and expelled you. You're so cooked. ")
        game_over()
    
def classo():
    print("You go to Mrs. Osterberg's class and try to think of a way to get out. You feel yourself about to fall asleep. ") 
    pause(3.5)
    
    choice = input("Do you 'run' out of the class or 'ask' politley to leave? ").lower()
    
    if choice == "run":
        run()
    elif choice == "ask":
       ask()
    else:
        print("You walked in the class and froze. Mrs. Osterberg had to get someone to drag you out because you wouldn't do anything and were blocking the door by standing there. You're so cooked. ")
        game_over()
        
def run():
    print("You ran back out into the halls and you can see the exit in front of you. Suddenly a group of people come walking by. ")
    pause(5.5)
    print("IT'S THE 67 KIDS! ")
    pause(2.67)
    print("They block you're path and scream '67!' so loud that Mr. Tillet hears. ")
    pause(6.7)
    print("Mr. Tillet notices that you were trying to escape the school and locks you in the schools dungeon filled with people who won't stop saying '67' and that they're a 'khaby lame mechanism'. You're so cooked. ")
    pause(7.0)
    game_over()
    
def ask():
    print("You go up to Mrs. Osterberg after the first 10 minutes of class. You ask her politely if you can leave the class to go to the bathroom. ")
    pause(3.0)
    print("She looks at you suspicously...")
    pause(2.5)
    print("She said okay! ")
    pause(1.5)
    print("You go out of the class and end up in a hallway you don't recognize with 2 doors infront of you. ")
    pause(2.0)
    
    choice = input("Do you go through the 'left' door or the 'right' door? ").lower()
    
    if choice == "left":
        left()
    elif choice == "right":
        right()
    else:
        print("You went back and returned to class. Everyone looked at you weird since you had been gone for 20 minutes. ")
        pause(2.5)
        print("You stayed stuck at school. You're so cooked. ")
        game_over()

def left():
    print("You go through the left door and see a dark long winding hallway...")
    pause(3.5)
    print("As you go down the hallway you see a bright light at the end. ")
    pause(3.7)
    print("IT'S THE EXIT! ")
    pause(1.5)
    print("You run out of the hallway and through the door that had the light shining. You finally made it out of school. ")
    escaped()
    
def right():
    print("You go through the right door and see a person...")
    pause(3.0)
    print("It's your opp!")
    pause(1.5)
    print("Your opp says they knows your trying to escape school but you can only pass if you answer a question.")
    pause(3.5)
    choice = input("Do you 'answer' the question or 'leave'? ").lower()
    if choice == "answer":
        choice = int(input("Your opp tells you to answer the math equation: 'x - 26 = 41' what does x equal in this equation? "))
        pause(3.0)
        if choice == 67:
            print("You...")
            pause(2.0)
            print("Passed! ")
            pause(1.0)
            print("Your opp is impressed and lets you pass through the hallway and eventually you see the exit! ")
            pause(3.0)
            escaped()
        else:
            print("You got the equation wrong and your opp laughed at you and told Mr. Tillet you were trying to escape. ")
            pause(2.0)
            print("You got sent back to class.")
            game_over()
         
    elif choice == "leave":
        print("Your opp told Mr. Tillet you were trying to escape and you got sent back to class. ")
        game_over()
    else: 
        print("Your opp got mad at you for not answering and got Mr. Tillet to take you back to class. ")
        game_over()
    
def game_over():
    print("You failed your escape.")
    pause(3.0)
    try_again()
    
def escaped():
    print("You escaped school! ")
    pause(3.0)
    try_again()
    
def try_again():
    choice = input("Do you want to play again ('yes' or 'no')? ").lower()
    if choice == "yes":
        intro()
    elif choice == "no":
        print("❌ GAME OVER ❌")
    else: 
        print("You didn't pick 'yes' or 'no'. ")
        try_again()

    




intro()