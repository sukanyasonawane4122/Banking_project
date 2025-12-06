# Banking Application

# Deposit
# Withdraw
# BalanceCheck
# Exit

pin=1212

userPin=int(input("Enter your pin :"))

if userPin==pin:

    print("Pin Verified..✔")

    print("WellCome To In Our Bank")

    print("""                   

    1.Deposit
    2.Withdraw
    3.BalanceCheck
    4.Exit
          
        """)



    balance=5000

    choice=int(input("Enter Your Choice :"))

    if choice==1:
    
        deposit=float(input("Enter the amount to be deposited :"))

        if deposit>0:
            balance+=deposit
            print("Rs",deposit,"has been deposited successfully, New balance is Rs",balance)

        else:
            print("Invalid amount")

    elif choice==2:
        withdraw=float(input("Enter the amount to be withdraw "))

        if withdraw>0:
            if withdraw<=balance:
                balance-=withdraw
                print("Rs",withdraw,"has been withdrawn successfully,New balance Rs",balance)

            else:
                print("Insufficient balance")

        else:
            print("Invalid amount")

    elif choice==3:
        print("Your balance is Rs ", balance)

    elif choice==4:
        print("Thank You!!!! for using our application.")

    else:
        print("Invalid choice")

else:
    print("Incorrect pin...")




