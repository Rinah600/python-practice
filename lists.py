#lists - used to store multiple items
'''x = [1, 2, 3, 4]
#x[1] = 8  #used to change an item in a list
x.insert(1, 7) #1 is the index, 7 is the number to be added in the list and it will be added to index one
x.append(6) #adds 6 to the end of the list
tropical = ("mango", "pineapple", "papaya")
x.extend(tropical) #adds items in tropical to x
x.remove('mango') #removes mango from the list
x.pop(6) #removes item index 6 from the list
del x[0] #deletes 1
# del x #deletes the entire list
x.clear() #empties the list
print(x)
print(len(x)) #used to print the number of items in a list
print(x[0]) #use index numbers to access items in a list
print(x[-1])
print(x[0:2])
if 6 in x:
    print('Yes, 1 is in x')
else:
    print('No')'''
    
    
#looping through a list 
'''tropical = ["mango", "apple","pineapple", "papaya"]
for x in tropical:
  print(x) '''
  
#looping through items in a list by referring to their indexes
'''for i in range(len(tropical)):
    print(tropical[1])
    
 #while loop to go through all the index numbers
i = 0
while i < len(tropical):
  print(tropical[i])
  i = i + 1'''
#fruits  = tropical.copy() #copy() is used to copy items of one list to another
#fruits  = list(tropical) #also used to copy items in one list to another
#fruits  = tropical[:] #also used to copy items in one list to another
#tropical.sort()
#tropical.sort(reverse=True) #sort the list in descending order
#tropical.reverse() #starts from the last item in the list

#print(fruits)

#joining two lists
list1 = [1,2,3,4,5]
list2 = ['banana', 'apple', 'mango']
#z = list1 + list2
for x in list1:
    list2.append(x)
    list1.extend(list2)
    print(list2)
    
