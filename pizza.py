print("welcome to python pizza deliveries")
size=input("what size pizza do you want s,m,l:")
pepproni=input("do you want pepporoni y or n")
extra_cheese=input("do you want extra cheese: ")
bill=0
if size=="S":
    bill+=15
elif size=="M":
    bill+=20
elif size=="L":
    bill+=25
else:
    print("pls type between S,L,M sizes of pizza only ")

if pepproni=="y":
    if size=="S":
        bill+=2
    else:
        bill+=3
if extra_cheese == "Y":
    bill += 1

print(f"your final bill is ${bill}")

    

        
