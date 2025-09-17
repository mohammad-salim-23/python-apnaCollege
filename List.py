#a built in data type that stores set of values 
marks = [87,99,76,65,54]
print(marks[0])

student = ["salim","hadi","sabbir"]
student[1] = "Jahid"
print(len(student))
#list slicing
#list name[strt idx,end idx]
print(marks[1:4])
print(marks[-3:-1])
#list methods
list = [2,1,3]
list.append(4)
list.sort()
list.sort(reverse=True)
list.reverse()
list.insert(9,4)
print(list)
list.remove(4) #removes first occurence odf element
list.pop(1) #removes element ad idx

movies= []
mov = input("enter 1st move: ")
movies.append(mov)
mov = input("enter 2nd move: ")
movies.append(mov)
mov = input("enter 3rd move: ")
movies.append(mov)
print(movies)