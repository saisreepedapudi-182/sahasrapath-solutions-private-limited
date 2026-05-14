number=10
while number!=0:
    n=int(input("enter the value:"))
    if n==number:
        print("You Win")
    elif n>number:
        print("Too High")
    else:
        print("Too Low")
