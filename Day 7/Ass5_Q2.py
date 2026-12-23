# Q2.Use map() to convert a list of integers into a list of strings.

def fun1():
  list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

  to_str = lambda n: str(n)

  str_list = list(map(to_str, list1))

  print(f"String List from List1 is : {str_list}")


fun1()
