#7.Create a set containing the squares of numbers from 1 to 10.

def square_num():
    s1 = set()
    for i in range(1, 11, 1):
            s1.add(i**2)
    print(f"Set is: {s1}")

square_num()