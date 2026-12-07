print("ATM cash dispenser")
total_100=total_50=total_20=total_10=total_5=total_1=0
serverd=0
total=0
serving=True
while serving:
    name=input("Enter customer name:")
    amount=int(input("Enter your amount for withdrawl:"))
    print("Dispensing ",amount,"units:")
    remaining=amount
    idx=1
    while idx<=6:
        if idx==1: value=100
        elif idx==2: value=50
        elif idx==3: value=20
        elif idx==4: value=10
        elif idx==5: value=5
        else: value=1
        count=remaining//value
        if count>0:
            print(count,"x",value,"-unit notes=",count*value)
            remaining -=count*value
            if value==100:total_100+=count
            elif value==50:total_50+=count
            elif value==20:total_20+=count
            elif value==10:total_10+=count
            elif value==5:total_5+=count
            else: total_1+=count
        idx+=1
    serverd+=1
    total+=amount
    print("Transaction complete!")
    again=input("Next customer?")
    if again!="yes":
        serving=False
        
print("Customer served:",serverd)
print("Good Bye!")
    
    