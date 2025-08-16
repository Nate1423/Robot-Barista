name = input("What is your name?\n ")
if name == "Cllevio" or "Bjorn":
    Location = input("Are you from US (y/n)")
    if Location == "n":
     print("You are not welcome\n") and print("Because we only accept US people")
     exit()
    if not Location == "y":
        print("Answer only with y and n")
else:
  print("Welcome " + name)
menu = "ekspress, tea, makiato, latte, frappucino, cappucino, redbull\n"
print (name + " What do you want to order ?\n" + menu)
order = input()
if order == "ekspress":
    price = 5
elif order == "tea":
    price = 6
elif order == "makiato":
    price = 5
elif order == "latte":
    price = 9
    Cream = input("Do you want it with cream (y/n)")
    if Cream == "y":
        print("Ok than, that adds 2$")
        price = 11
    else:
        print("Ok than")
elif order == "frappucino":
    price = 8
elif order == "cappucino":
    price = 8
elif order == "redbull":
    price = 10
else:
    print("We dont have that here")
quantity = input("How many do you want ?\n")
total = price * int(quantity)
print("Thank you the total is: $" + str(total))
print("The "+ quantity + order + " is coming in 5 minutes " + name)
