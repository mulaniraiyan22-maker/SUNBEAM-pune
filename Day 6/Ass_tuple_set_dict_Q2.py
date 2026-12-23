#2.Product Inventory
#•Create a dictionary containing product names and quantities.
#•Allow the user to purchase products.
#•Reduce the available quantity.
#•Display products that are out of stock.

def fun1():
    e1 = {}
    
    # empty dictionary using dict()
    e1 = dict()
    
    #Create a person dictionary with key-value pairs
    inventory = {
            "Apple" : 5,
            "Orange" : 10,
            "Banana" : 8,
            "Mango" :10,
    }
    print("Inventory Details: ")
    print(f"Apple : {inventory['Apple']} ")
    print(f"Orange : {inventory['Orange']}")
    print(f"Banana : {inventory['Banana']} ")
    print(f"Mango : {inventory['Mango']}")

    item=input("Enter the Product to Purchase: ")
    if item in inventory:
        qty=int(input("Enter Quantity to Purchase: "))
        if qty in range(1, inventory[item] + 1):
            inventory[item]=inventory[item]-qty
            print(f"{item} is Purchased")
        else:
            print(f"{item} is not purchased(out of stock)")
    else:
        print(f"{item} is not purchased")

    print("-"*80)

    print("Updated Inventory Details: ")
    print(f"Apple : {inventory['Apple']} ")
    print(f"Orange : {inventory['Orange']}")
    print(f"Banana : {inventory['Banana']} ")
    print(f"Mango : {inventory['Mango']}")

    print("Out of Stock Details: ")
    for item in inventory:
        if inventory[item] == 0:
            print(f"{item} is out of stock")
            break
    else:
        print(f"{item} is not out of stock")


fun1()