# #basic list
# marks=[94.4,87.5,95.2,66.4,45.1,"karan","rohit"]
# print(type(marks))
# print(marks[1])
# marks[4]="karan" #changing list comp.
# print(marks)

# #slicing
# print(marks[1:5])#printing a slice of component

# #list method
# list=[2,3,5,2,1,5]
# list.append(23)#add 23 to last. i.e change list value
# print(list)
# list.sort()#list=list.sort is not right because list.sort is not a value but assignment same goes to other methods
# print(list)
# list.sort(reverse=True)#softing of alphanet are also possible according to alphabet number
# print(list)
# list.reverse()
# print(list)#reverses the last modified list value
# list.insert(3,"rohit das")
# print(list)
# list.remove(2)#remove the first occurance of 2 data
# print(list)
# list.pop(2)#remove the data in posit. 2
# print(list)

#practice
#ask the user to enter names of their 3 fav. movies & store them in a list
fav_movie=[]
fav_mov=input("enter your fav movie 1")
fav_mov2=input("enter your fav movie 2")
fav_mov3=input("enter your fav movie 3")
fav_movie.append(fav_mov)
fav_movie.append(fav_mov2)
fav_movie.append(fav_mov3)
print(fav_movie)

#check if a list contains a palindrome of elements
