#5. Create a set of fruits. Add three new fruits and remove two existing fruits.

def fruits():
    s1={"Apple","Mango","Guava"}
    print(f"Fruits : {s1}")

    #Add Three New Fruits
    s1.add("Pineapple")
    s1.add("Watermelon")
    s1.add("Grape")

    print(f"Fruit Set After Adding 3 New Fruits: {s1}")

    #Remove 2 Existing Fruits
    remove1=s1.remove("Apple")
    remove2=s1.remove("Mango")

    print(f"Set After Removing 2 Fruits: {s1}")

fruits()
