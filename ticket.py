print("welcome")
height=int(input("what is your height"))
bill=0
if height>120:
    print("you can ride the rollercoster")
    age=int(input("pls enter your age: "))
    if(age>18):
        bill=7
        print("pls buy the 7 dollars ticket")
        wants_photo=input("do you want the photo y or n:")
        if wants_photo=="y":
            print(bill=bill+3)
        
    elif(age>5 and age<=18):
        print("you have to buy the three dollar ticket")
        bill=3
        wants_photo=input("do you want the photo y or n:")
        if wants_photo=="y":
            print(bill=bill+3)
    else:
        print("buy the regular ticket")
else:
    print("dont buy the ticket as of now")

   
#multiple if it checks for multiple if condition 