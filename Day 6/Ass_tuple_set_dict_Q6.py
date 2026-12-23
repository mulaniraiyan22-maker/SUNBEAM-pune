#6.Create a set of even numbers from 1 to 20 using a loop.

def even_num():
    s1 = set()
    for i in range(1, 21, 1):
        if i % 2 == 0:
            s1.add(i)
    print(f"Set is: {s1}")

even_num()
