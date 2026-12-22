#Q13. Write a program to reverse a list without using slicing or reverse().

# Q13. Write a program to reverse a list without using slicing or reverse().

def reverse_list():
    list1 = []
    for i in range(5):
        num = int(input("Enter a number: "))
        list1.append(num)

    # positive index : 0 to len-1 :
    print(f"List using positive index :")
    print(f"num0 :{list1[0]}")
    print(f"num1 :{list1[1]}")
    print(f"num2 :{list1[2]}")
    print(f"num3 :{list1[3]}")
    print(f"num4 :{list1[4]}")

    print("-" * 80)
    # Negative index : -1 to -len
    print(f"List using negative index :")
    print(f"num4 = {list1[-1]}")
    print(f"num3 = {list1[-2]}")
    print(f"num2 = {list1[-3]}")
    print(f"num1 = {list1[-4]}")
    print(f"num0 = {list1[-5]}")

    result = [list1[-1], list1[-2], list1[-3], list1[-4], list1[-5]]
    print(f"List1 is {list1}")
    print(f"Reverse List1 is : {result} ")
    return result

reverse_list()
