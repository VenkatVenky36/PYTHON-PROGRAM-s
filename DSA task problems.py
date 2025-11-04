#from array import *

array1 = array('i', [5, 15, 25, 35, 45])
for ravi in array1:  # Array creation
    print(ravi)

array1 = array('i', [10,20,30,40,50]) 
 
#array1.remove[3] 
array1[2] = 80
for x in array1: 
    print(x)    
    #print(array1.index(40))

# To print frist and last element 
print("First:", array1[0])
print("Last:", array1[-1])

for i in range(len(array1)):             # Array iteration
    print("Index", i, "Value", array1[i])  # Printing each element
    from array import *



list1 = ['physics', 'chemistry', 1997, 2000] 
list2 = [1, 2, 3, 4, 5 ] 
list3 = ["a", "b", "c", "d"] 

for list in list1, list2, list3:
    print(list)




list2 = [10, 20, 30, 40, 50, 60]

print("First 3:", list2[:3])       # [10, 20, 30]
print("Last 2:", list2[-2:])       # [50, 60]
print("Middle:", list2[2:5])       # [30, 40, 50]

list1 = ['physics', 'chemistry', 1997, 2000] 
list2 = [1, 2, 3, 4, 5, 6, 7 ] 
print ("list1[0]: ", list1[0]) 
print ("list2[1:5]: ", list2[1:5])



list = ['physics', 'chemistry', 1997, 2000] 
print("Value available at index 2 : ") 
print(list[2]) 
del list[2] 
print(len(list))
list[2] = 2001 
print("New value available at index 2 : ")
print(list[2])



tup = (1, 2, 3)
x = list(tup)
x.insert(2,4)
print(x)
x[1] = 20
y = tuple(x)
print(y)


dict = {'NAME1' : 'RAVI', 'NAME2' : 'RAMA'}
#del dict['NAME2'];
dict.clear()
print(dict)
#print('NAME1 = ', dict['NAME'])
#print('NAME2 = ', dict['NAME'])


tup = ('rama', 'ravi', 1, 2, 1.5, 3.5)
print(type(tup))
print(type('rama'))
print(type(tup[0]))
print(tup[:3:-1])
x = list(tup)
print(x)
del x[2]
del x[4]
for y in x:
    print('deleted items and this is remaining items :-', y)
