initial_balance = 5000
n = int(input("enter the amount:"))
if n < initial_balance:
    print(initial_balance - n)
else:
    print("Insufficient balance")
