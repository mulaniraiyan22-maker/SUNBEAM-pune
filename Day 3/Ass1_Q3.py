#3] Write a program to accept a 4 digit number and
#a. Display face value of each decimal digit
#b. Display place value of each decimal digit
#c. Display no in reverse order by changing decimal place values.
#If user enters a 4 digit number 9361 output should be
#a. 9 3 6 1
#b. 9361 = 9 000 + 300 + 60 + 9
#c. 1639

num=int(input("Enter a number : "))
a=num//1000
b=(num//100)%10
c=(num//10)%10
d=num%10
print("face value of each decimal digit is : ",a,b,c,d)
a1=a*1000
b1=b*100
c1=c*10
d1=d*1
print("place value of each decimal digit is : ",a1,b1,c1,d1)
reverse=d*1000+c*100+b*10+a*1
print("no in reverse order by changing decimal place values : ",reverse)