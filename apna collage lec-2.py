#run string to next line
str1="This is a stringa \n  we are creating it in python"
print(str1)
#================================================================================

#adding string
firstname=str(input("enter your first name:"))
lastname=str(input("enter your last name:"))
Name=firstname+" "+lastname
print(Name)
print(firstname)
#================================================================================


#print by indexing
name="Rohit Das"
print(name[6])
print(name[1:7])#slide i.e getting part of string
print(name[1:])# for both it getting indexing from 1 to the last
print(name[1:len(name)]) 
#================================================================================ 

#String function
place="aerial bay is my birth place"
placecap=place.capitalize()
print(placecap)
placeend=place.endswith("ay")
print(placeend)
placerep=place.replace("bay", "Bay")
print(placerep)
print(place.find("ay" ))
print(place.count("m"))
#================================================================================


#practice
#WAP to input user's first name & print its length
first_name=input("Enterc your first name: ")
print("length of your first name",len(first_name))
#WAP to find the occurrence of '$' in a string
income="my annual income is $65k /n but sometimes it reaches to $70k"
print("occurance of '$' is ",income.count("$"))
#================================================================================

#conditional statement
#if
age=int(input("enter your age:"))
if (age >= 18):
    print("your eligible for having licence")
else:
    print("bada hone ka baad aa ja")

marks=int(input("enter your marks:"))
if(marks>=90):
    print("Your grade is A")
elif(marks<90 and marks>80):
    print("your grade is B")
elif(marks<80 and marks>70):
    print("your grade is C")
elif(marks<70):
    print("your grade is C")
else:
    print("you are fail i.e F")

#nesting
eye=input("Is your vision is proper (Y/N)- ")
health=input("do you have any health problem (Y/N)- ")
if(age>18):
    if(eye=="y" or eye=="Y"):
        if(health=="N" or health=="n"):
            print("you can drive")
        else:
            print("your not allowed to drive")
    else:
        print("your not allowed to driv")
else:
  print("your not allowed to drive")
================================================================================

#PRACTICE
#WAP to check if a number entered by the user is odd or even
number=int(input("enter a number-"))
if(number%2==0):
    print("the number is even")
else:
    print("the number is odd")

#find the greatest of 3 numbers entered by the user
number1=int(input("enter your number1-"))
number2=int(input("enter your number2-"))
number3=int(input("enter your number3-"))
if(number1>number2 and number1>number3):
    print("the greatest number is number1")
elif(number2>number3):
    print("the greatest number is number2")
else:
     print("the greatest number is number3")

#check if a number is a multiple of 7 or not
number=int(input("enter your no.-"))
if(number%7==0):
    print("the multiple is 7")
else:
    print("the multiple is not 7")




















