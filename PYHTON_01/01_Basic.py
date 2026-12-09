name='john'
age=20

a,b,c=0,1,2
a=b=c=0
print(a)
print(b)
print(c)
print(f"name:{name} and age:{age}")

# length=float(input("enter length"))
# width=float(input("enter width"))
# area=length*width
# print(int(area))

"""
Rules for defining variable 
1.It should start with letters not numbers 
2.It can be alpha numerical ex:RoomNo1=101
3.It should not contain special characters
4.It can has underscore ex:RoomNo_1=101
"""

""" In pyton we define multiWord Varible so for that we follow some naming convention
1.camelCase 
2.PascalCase
3.Snake_Case
"""

"""camelCase Here when we deinfe a varibale
   we write the first letter in lowercase and remaining word first charater will start as uppercase

   ex:userName='john'
      userPhoneNumber=00000000
      userPermanentAddress='xyz'
"""

"""PascalCase when we define a variable 
   we write all the words first charcater as uppercase
   
   ex:UserName='john'
   UserPhoneNumber=00000000
   UserPermananentAddress='xyz'
"""

"""Snake_case when we define a varibale 
   we use (_ underscore ) between the words

   ex:User_Name='john'
      user_address='xyz'

    NOTE:In python pep8 it uses snake_case for deining function varibale and packages 
    where as it use PascalCase for defining class 
    ex: variable ,function and packages declaration
       user_age=20

       def user_info():
         pass
         
       user_data.py -> this is the package name where we us the snake_case convention
      
       class UserDb() ->here it has used PascalCase
         
"""


"""
---Datatypes---
In python there are different Datatypes 
1.Integer
2.Float
3.Complex
"""

"""
INTEGER: Means a whole number without any decimal or fraction
        It will we either (+,- or 0)
        it does not have a fixed size limit in python 

        num1=200
        print(type(num1))
"""

"""
FLOAT:Means Decimal values it can also be positive or negative
     scientific numbers(e) is also considered as float 
     ex: 2e2 here e2 means e^2 and here e=10 so it will be  10^2
        =2*10^2
        =200.0
    num=2e2
    print(type(num))
"""


"""
COMPLEX: Its a data where it will be combination of real and imaginary numbers
       any number containing (j) is conisdered as imaginary ex: 5j , 6j, 9j ...
       it also dosent have an fixed size

       num1=7+5j
       num2=4+4j
       print(num1+num2)
"""


"""
STRING:The values which are stores in single '' or double quotes"" are known as string
       strings are arrays because we can perform indexing on them
       strings are immutable in nature 
"""

# slicing
""" its a way of getting substring from the string [start:end:step]
st="virat kohli"
print(st[0:])   # it means we will get the char from 0 till the last index value
print(st[:])    # it will give us the complete value from the string
print(st[::-1]) # it will reverse the string
print(st[:50])  # it will start from 0 till the last index value 
print(st[0:11:2]) #here we have also mentioned the step value that means it will consider the 2 character after every value
"""

# String Modification
"""
1.Lower():it will make the string in lower case
2.Upper():it will make the string in upper case
3.Capitalize():it will make the first char in string as capital
4.strip():it will remove spaces between the characters
5.split(seperator,maxsplit):split the string and return the list as a outptut 
6.join():it will add the element to all the char in the string 
7.replace():it will replace the old value with new value w  
"""

st="john"
print(st.lower())
print(st.upper())
print(st.capitalize())
print(st.strip())
print("_".join(st))
print("The Specific Ocean Sea".split()) #it by default takes space as a seperator value
print("The Specific Ocean Sea".split(" ",2)) # here i have given the maxsplit=2 so it will split the string into two parts no matter how many times the space are there in the string

#FORMAT
"""Its a way of fromating or presenting the string where we can inject variable into the string 
   {} we use curly bracket as a placeholder to inject the value along with format function
"""

txt="Hi i am {} and i have completed my Graduation from {} with {} CGPA"
name="John"
clg="orchids"
cgp=9.0
print(txt.format(name,clg,cgp))

# True values in Python
"""
1.any string values are true except empty string
2.empty list[],tuple(),dict(),set() are considered and false value
3.any positive or negative number are true except zero
"""

print(bool("")) #empty string
print(bool("abc")) #string with value
print(bool([])) # empty list
print(bool([0])) # list with value
print(bool(-1))


#operators
"""
1.arithmetic +,-,*,**,/,%,//
2.assignment =,+=,*=,-=,/=,//=,%=
3.comparison ==,!=, >,<,>=,<=
4.logical and,or,not
5.identity is,isnot
6.membership in , notin
7.bitwise &(and),|(or),^(xor),~(not),>>left shit,<< right shift
"""

# 1 2 4 8 16
# 00100
# 01000
print(4>>2)


