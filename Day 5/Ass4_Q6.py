#Q6. Write a program to count how many even numbers 
#are present in a list.

def count_digits(num):
    num = abs(num)
    count = 0

    if num == 0:
        return 1

    while num > 0:
        if num % 10 % 2 == 0:
            count += 1
        num //= 10

    return count

num = int(input("Enter a number: "))
print("Number of Even digits:", count_digits(num))