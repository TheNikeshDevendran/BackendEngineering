name='john'
age=20

a,b,c=0,1,2
a=b=c=0
print(a)
print(b)
print(c)
print(f"name:{name} and age:{age}")

length=float(input("enter length"))
width=float(input("enter width"))
area=length*width
print(int(area))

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

