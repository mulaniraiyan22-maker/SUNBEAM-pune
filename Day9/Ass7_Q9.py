#Q9.Given two lists of equal length, use map() to create a new list 
#containing the product of corresponding elements.

def fun1():
    list1 = [1, 2, 3, 4, 5]
    list2 = [6, 7, 8, 9, 10]

    print(f"List1 is {list1}")
    print(f"List2 is {list2}")

    product = lambda n1, n2: n1 * n2
    product_lists = list(map(product, list1, list2))

    print(f"Product of Both List1 and List2 is {product_lists}")

fun1()
