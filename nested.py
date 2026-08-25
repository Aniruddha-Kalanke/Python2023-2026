print("welcome")
height=int(input("what is your height"))
if height>120:
    print("you can ride the rollercoster")
    age=int(input("pls enter your age: "))
    if(age>18):
        print("pls buy the 7 dollars ticket")
    elif(age>5 and age<=18):
        print("you have to buy the three dollar ticket")
    else:
        print("buy the regular ticket")
else:
    print("dont buy the ticket as of now")
    