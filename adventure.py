# welcome to the treasure island
print('''█   █ █████ █      ███   ███  █   █ █████    █████  ███     █████ ████  █████  ███   ████ █   █ ████  █████    ███  ████ █      ███  █   █ ████  
█   █ █     █     █     █   █ ██ ██ █          █   █   █      █   █   █ █     █   █ █     █   █ █   █ █         █  █     █     █   █ ██  █ █   █ 
█ █ █ ████  █     █     █   █ █ █ █ ████       █   █   █      █   ████  ████  █████  ███  █   █ ████  ████      █   ███  █     █████ █ █ █ █   █ 
██ ██ █     █     █     █   █ █   █ █          █   █   █      █   █  █  █     █   █     █ █   █ █  █  █         █      █ █     █   █ █  ██ █   █ 
█   █ █████ █████  ███   ███  █   █ █████      █    ███       █   █   █ █████ █   █ ████   ███  █   █ █████    ███ ████  █████ █   █ █   █ ████  ''')

print("welcome to the treasure island")
direction=input("enter the direction you want to move to:")
if(direction=="left" or direction=="right"):
    if direction=="right":
        print("Game over")
    elif direction=="left":
        decision=input("do you want to swim or wait:")
        if(decision=="swim"):
            print("game over")
            exit()
        elif(decision=="wait"):
            door=input("enter which door you want to enter from red ,blue,yellow:")
            if(door=="red" or door=="blue"):
                print("Game over")
            elif(door=="yellow"):
                print("you win actually congrats")
            else:
                print("only select from the right operations")
else:
    print("pls select only from the left or right direction ")

