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

def left():
    print("You ran back out into the halls and you can see the exit in front of you. Suddenly a group of people come walking by. ")
    pause(10.5)
    print("IT'S THE 67 KIDS! ")
    pause(6.7)
    print("They block you're path and scream '67!' so loud that Mr. Tillet hears. ")
    pause(8.0)
    print("Mr. Tillet notices that you were trying to escape the school and locks you in the schools dungeon filled with people who won't stop saying '67' and that they're a 'khaby lame mechanism'. You're so cooked. ")
    pause(10.0)
    
def right():
    print("You go up to Mrs. Osterberg after the first 10 minutes of class. You ask her politely if you can leave the class to go to the bathroom. ")
    pause(3.0)
    print("She looks at you suspicously...")
    pause(2.5)
    print("She said okay! ")
    pause(1.5)
    print("You go out of the class and end up in a hallway you don't recognize with 2 doors infront of you. ")
    pause(2.0)
    
def game_over():
    print("You failed your escape.")
    pause(3.5)
    print("❌ GAME OVER ❌")
    pause(10.0)
    intro()



intro()