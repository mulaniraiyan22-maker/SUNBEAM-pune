#Q4. Write a function that takes the length 
#and width of a rectangle and returns its area.

def rectangle(length,breadth):
    area=length*breadth
    return area
length=int(input("Enter a Length: "))
breadth=int(input("Enter a Breadth: "))
res=rectangle(length,breadth)
print(f"Area of Rectangle is {res}")