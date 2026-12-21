### LIST ### 
mylist = [1,2,3,4,5]

# for i in mylist:
#     print(i);

# for i in range(len(mylist)):
#     print(i)

# for i in range(len(mylist)):
#     print(mylist[i])

# counter = 0
# while (counter< len(mylist)):
#     print('item at :' + str(counter) +' is '+str(mylist[counter]))
#     counter+=1

filterdList = [neededItem for neededItem in mylist if neededItem < 4 ] #this called list comperhinsion for filtering 
print(filterdList)
