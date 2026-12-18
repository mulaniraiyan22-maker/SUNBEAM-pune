#Q10. Write a function that takes three sides of a triangle 
#and returns whether the triangle is valid.

def triangle(side1,side2,side3):
    if side1+side2>side3 and side2+side3>side1 and side1+side3>side2:
        return "Triangle is Valid"
    else:
        return "Triangle is Not Valid"
side1=int(input("Enter First Side of Triangle: "))
side2=int(input("Enter Second Side of Triangle: "))
side3=int(input("Enter Third Side of Triangle: "))
res=triangle(side1,side2,side3)
print(f"{res}")