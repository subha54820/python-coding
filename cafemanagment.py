menu={
    'pizza':40,
    'pasta':30,
    'burger':70,
    'coffee':40,
    'momo':30,
}

print("welcome to pradhan resturant")

print("pizza:RS40\n pasta:RS30\n burger:RS70 \ncoffee \:RS40 \n momo:RS30")

order_total=0
item_1=input("enter the name of item you want to order=")
if item_1  in menu:
    order_total+=menu[item_1]
    print(f"your item{item_1}has been added to your order")

else:

    print(f"ordrred item {item_1}is not available yet!")

    another_order=input("do you want add another order item?(yes\no)")
    if another_order=="yes":
        item_2=input("enter the name of second item=")
        if item_2 in menu:
            order_total+=menu[item_2]
            print("ordered item {item_2} is not available!")
            print("the total amount of items to pay is{ordered_total}")