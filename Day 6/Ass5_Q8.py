#8. Tuple Creation
#- Create a tuple containing 10 numbers.
#- Display the first and last elements.
#- Display the tuple in reverse order.
#- Find its length.

def tuple():
    tp1 = (10,20,30,40,50,60,70,80,90,100)

    print(f"Tuple List is : {tp1}")

    n1=tp1[0]
    n2=tp1[9]

    print(f"First Element Of Tuple is {n1}")

    print(f"Last Element Of Tuple  is {n2}")

    print(f"Tuple in Reverse Order is {tp1[::-1]}")
    
    print(f"Length Of Tuple is {(len(tp1))}")

tuple()