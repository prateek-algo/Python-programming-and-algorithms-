a=int(input("Enter 0 to open Flashlight  " ""))
if a==0:
    print("Torch opend")
else:
    print("first Enter --> 0  to open flashlight")
b=int(input("to turn off flashlight Enter 5 "" "))
if b==5:
    print("Pay 500$ to turn off flashlight")
    c=str(input(" "))
    if c=="500$":
        print("Torch offed")
    else:
        print("first Enter 5")