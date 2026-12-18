#Q7. Write a function that takes a year as input 
#and returns whether it is a leap year.

def leap_year(year):
    if year%400==0 and year%100==0:
        return "Leap Year"
    elif year%4==0:
        return "Leap Year"
    else:
        return "Not Leap Year"
year=int(input("Enter a Year: "))
res=leap_year(year)
print(f"{year} is {res}")