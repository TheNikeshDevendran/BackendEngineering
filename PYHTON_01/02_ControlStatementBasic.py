
# Input
"""
 function is used to take values from the user
 by default it stores value in string in it
"""
# fname=input("Enter first name:")
# lname=input("Enter last name:")

# print(fname[0:3]+lname[0:3])


#control flow statement
"""
1.Conditional Statement
2.loops
3.Control transfer statement
"""

# conditional statement:
"""
1.if :condition is true then it executes the block of code
2.elif :if we want to check multiple condition we will use elif
3.else : else block will only execute when the if or elif condition is false
"""

if 5>2:
    print("yes")
elif 5<2:
    print("smaller")
else:
    print("none")

while True:
    marks=int(input("Enter the marks"))
    if marks>=0 and marks<=34:
        print("fail")
    elif marks>=35 and marks<=50:
         print("Pass D grade")
    elif marks>50 and marks<=60:
        print("PasandB grade")
    elif marks>60 and marks<=70:
        print("PasandB+ grade")
    elif marks>70 and marks<=80:
        print("PasandA grade")
    elif marks>80 and marks<=90:
        print("Pass O+ grade")

