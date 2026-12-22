#10.Create a tuple of 15 numbers and display only the even numbers.

def even_numbers():
    tp1=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)
    tp2=set()
    print(f"Tuple is {tp1}")

    for n in tp1:
        if n%2==0:
            tp2.add(n)
    print(f"tp2 is {tp2}")
even_numbers()