name=input("enter your  name:")
user_input=" "
pin=int(input("enter you pin:"))

if user_input==pin:
     print(pin)

def balance(a):
    amount=50000
    print("your balance :",amount)
def display():
    print("* * * W E L C O M E * * *")

def withdrawl():
     amt1=int(input("enter your amount you want:"))
     balance=50000
     if amt1>balance:
          print("invalid") 
          return balance
     else:
          balance=balance-amt1
          print("withdrawl successfully")
          print("remaining balance:",balance)
          return balance

def deposit():
     amt2=int(input("enetr your deposit amount:"))
     balance=50000

     if amt2>0:
          balance=balance+amt2
          print("added successfully")
          print("total_balance:",balance)
          return balance
     else:
          print("your balance:",balance)           
while True:
        print("-----------------")
        print("1.check balance")
        print("2.withdrawl")
        print("3.deposit")
        print("4.exit")
        choice=int(input("enter your choice(1/2/3/4)"))
        if choice==1:
            
            display()
            balance(500000)
        if choice==2:
             withdrawl()

        if choice==3:
             deposit()
            
        if choice==4:
             print("exit")
             print("thanks for coming")
             
            

            