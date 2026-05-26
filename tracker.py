expenselist=[]
print("===========---------------MENU------------============")
while(True):
    print("\n======= MENU =======")
    print("1️⃣Add Expense")
    print("2️⃣View All Expenses")
    print("3️⃣View Total Spending")
    print("4️⃣View Spending by Category")
    print("5️⃣Exit")
    print("=====================")
    
    choice = input("Enter your choice = ");
    if(choice=="1"):
        print("Add Expenses\n\n")
        date=(input("Enter the Date "))
        category=input("Enter the types of expenses like food,trip,stationary,Clothes,makeup things etc  ")
        description=input("Enter about them ")
        amount=float(input("Enter amount spending "))

        expense = {
            "date": date,
            "cat": category,
            "description": description,
            "amount": amount
            }
        expenselist.append(expense);
        print("\n============================Expense Added Successful=========================\n\n")
    #View All expenses-----------------------------------------------
    elif(choice=="2"):
        if len(expenselist)==0:
            print("\n-----------⚠️No expense rocorded yet-------")
        else:
            print("---------View All Expenses--------")      
            i=1
            for e in expenselist:
                print(f"e{i}.{e['date']} | {e['cat']} | {e['description']} | ₹{e['amount']}")
                i+=1;
            
            print("===============================================================================\n\n")
    #view total spending----------------------------
    elif(choice=="3"):
        if(len(expenselist)==0):
            print("\n---------⚠️No Expenses yet-------");
        else:
            Total=0;
            for e in expenselist:
                Total+=e['amount']
            print("Total Expenses ",Total)
            print("==============================================================================\n\n") 




    #spending category
    elif(choice=="4"):
        if(len(expenselist)==0):
            print("\n---------⚠️No expense rocorded yet-------");
        else:
            summary = {}
            for e in expenselist:
                cat = e["cat"]
                if cat in summary:
                    summary[cat]+=e["amount"]
                else:
                    summary[cat]=e["amount"]  
            print("\n📊 Spending by Category:") 

            for cat, amt in summary.items():
                print(f"{cat}: ₹{amt}")
            print("==============================================================================\n\n")    



    # 5️⃣Exit
    elif choice == "5":
        print("\n👋 Thanks for using Expense Tracker! Bye!")
        break
    else:
        print("\n❌ Invalid choice. Please try again.")























 





  


    
    
