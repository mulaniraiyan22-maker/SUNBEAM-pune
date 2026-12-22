#9. Tuple Unpacking
#- Create a tuple containing a person's name, age, and city.
#- Unpack the tuple into three variables.
#- Display each variable.

def person_info():
    tp1=("Raiyan",20,"Sangli")

    name,age,city=tp1

    print(f"Tuple is {tp1}")

    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"City: {city}")

person_info()