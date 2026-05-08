class Bank:
  def __init__(self,name,age,balance):
    self.name=name
    self.age=age
    self.balance=balance

  def withdraw(self,amount):
    if amount <= self.balance:
      self.balance -= amount

      print("withdraw successful",amount)
    else:
      print("Insufficient balance")

  def deposit(self,amount):
    self.balance +=amount
    print("Deposite Successfull",amount)

  def check_balance(self):
    print('Your current balance is:',self.balance)
name=input("Enter the name:")
age=int(input("Enter the age:"))
balance=int(input("Enter the balance:"))
user=Bank(name,age,balance)

while True:
  print("======Menu====")
  print("1.Check Balance")
  print("2.Deposit")
  print("3.Withdraw")
  print("4.Exit")
  choice=int(input("Enter the choice:"))
  if choice==1:
    user.check_balance()
  elif choice==2:
    dep=int(input("Enter the amount to deposit:"))
    user.deposit(dep)
  elif choice==3:
    wtd=int(input("Enter the amount to Withdraw:"))
    user.withdraw(wtd)
  elif choice==4:
    break
  else:
    print("Invalid Choice")