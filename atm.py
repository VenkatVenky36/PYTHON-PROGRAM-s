#atm
bal = 50
a=4730
a=int(input("Enter Your Pin:"))
if a==4730:
    print("welcome to State Bank Of India!")
    print("1.check balance")
    print("2.withdraw")
    print("3.deposit")
    print("4.exit")
    
    while True:
        choose=input("choose your operation:")
        if choose == "1":
            print(bal)
        elif choose =="2":
            amount =int(input("enter the amount to withdraw:"))
            if amount <= bal:
                bal -= amount
                print("withdrawn successfullu, balance is amount:",bal)
            else:
                print("insufficient balance:",bal)
        elif choose=="3":
            amount =int(input("enter the amount to deposit:"))
            bal += amount
            print("congratulations deposit successfully, balance :",bal)
        elif choose=="4":
            print("thank you visit again")
            break
        else:
            print("invalid operation, please try again")
else:
    print("invalid pin, please check your pin")