"""k=1 
i=1
while i<=5:
    b=1
    while b<=5-i:
        print(" ",end=" ")
        b=b+1
    j=1
    while j<=k:
        print("*",end=" ")    
        j=j+1 
    k=k+2 
    print()
    i=i+1"""
'''n=int(input("enter no of row"))
i=1
while(n>0):
    b=1
    while(b<i):
        print(" ",end="")
        b=b+1
    j=1
    while(j<=(n*2)-i):
        print("*",end="")#value print ke (""no,(i/j/n,end=""))
        j=j+1 
    print()
    n=n-1
    i=i+1''' 
# nested for loop
"""for i in range(2,21,2):
    print(i)"""
'''for i in range(10,0,-1):
    print(i)'''
# table 
"""x=int(input("enter number to find table:"))
for y in range(1,11):
    print(x*y)""" 
# with  argument 
'''def oddeve (a):
  if (a%2==0):
    print("even")
  else:
    print("odd")
oddeve(6) #ya
m=int(input("enter no to check"))
oddeve(m) '''
"""def add():
    a = int(input("Enter 1st number: "))
    b = int(input("Enter 2nd number: "))
    c = a + b
    return c
sum_result = add()
print("Addition =", sum_result)"""
# break and continue
'''i=0
while(i<=5):
    if(i==3):
        break
    print(i)
    i=i+1 '''
"""i=0
while(i<=5):
    i=i+1
    if(i==3):
        break # continue/break
    print(i)""" 
# string slicing 
'''a="Hello World"
print(a[4:-2]) '''
"""a="Hello World"
print(a[6:],a[:6]) """
'''str="Hello World"
print(str[6:10])  '''
#string built in function
"""a="ram kumar"
print(len(a)) """ #or
'''a=input("enter your name:")
print("Length of the string=",len(a)) '''
"""a=input("enter your name:")
for i in range(0,len(a)): 
    print(a[i],end="") # ya print(a[i]) """
'''a="shyam kumar"
print(a.capitalize()) '''
"""a = "RAM IS GOING TO MARKET"
b = "TO"
print (a.find(b, 0, len(a)-1)) """
# reverse of a string
'''a=input("enter string:")
print(a[-1::-1]) ''' # ya
"""a=input("enter string:")
for i in range((len(a)-1),-1,-1):
    print(a[i],end="") """
# program to count total vowel & constants in a string 
'''a=input("enter your name:")
vowel=0
cons=0
for i in range(0,len(a)):
    if(a[i]!=' '):
        if(a[i]=='a' or a[i]=='e' or a[i]=='i' or a[i]=='o' or a[i]=='u' or a[i]=='A' or a[i]=='E' or a[i]=='I' or a[i]=='O' or a[i]=='U'):
            vowel=vowel+1
    else:
        cons=cons+1
        print("total vowel=",vowel)
        print("total constant=",cons)  '''
#check a string is palindrome(reverse same) or not
"""a=input("enter string:")
b=a[-1::-1]
if(a==b):
    print("palindrome string")
else:
    print("not palindrome string") """
# List updating 
'''a=["ram",10,"shyam",12.5]
print(a[1])
a[1]=100
print(a)'''
# list slicing 
"""a=["ram",10,"shyam",12.5]
print (a[0:])
print(a[:])""" 
# deleting list
'''a=["ram",10,"shyam",12.5]
del a[1]
print(a) ''' 
#list traversal
"""a=["ram",10,"shyam",12.5]
for i in a:
    print(i) """ #or
'''a=["ram",10,"shyam",12.5]
for i in range(len(a)):
    print(a[i]) '''
"""a=[1,2,3,"ram","shyam",9.2]
print(len(a))"""
'''a=["ram",10,"shyam",12.5]
b=len(a)
print("length of the list=",b)#or
a=["ram",10,"shyam",12.5]
print("length of the list=",len(a))'''
"""a=[10,20,30,40,50]
b=max(a)
print("max value in the list=",b) #or
a=[10,20,30,40,50]
print("max value in the list=",max(a)) """
'''a=[10,20,30,40,50]
b=min(a)
print("min value in the list=",b) #or
a=[10,20,30,40,50]
print("min value in the list=",min(a)) '''
"""a=["ram","shyam","sita","gita"]
a.append("mita")
print(a)"""
# implement method (int is not a string)
'''a=[]
for i in range(2):
    x=(input("enter number"))
    a.append(x)
    print(a)#or
for i in range(2):
    print(a[i])#or
for i in a:
    print(i) ''' 
"""a=["ram","shyam","ram","gita"]
x=a.count("ram")
print("frequency=",x) """
'''a=[]
for i in range(5):
    x=input("enter item to add in the list:")
    a.append(x)
x=input ("enter value whose frequency you want")
f=a.count(x)
print("frequency of ",x,"is=",f) '''
"""a=[]
for i in range (5):
    x=input("enter value:")
    a.append(x)
x=input("enter value to find index:")
z=a.index(x)
print("index=",z) #or 
a=["ram","shyam","ram","sita"]
x=a.index("ram")
print("index of ram",x)  """
'''a=[5,"ram",10]
a.insert(2,"shyam")
print(a) #or 
a=[]
for i in range(5):
    x=input("enter value:")
    a.append(x)
print("original list is:",a)
index=int(input("enter index where you want to insert:"))
value=input("enter value to insert:")
a.insert(index,value)
print("list after insertion:",a) '''
"""a=[5,"ram",10,"ravi",10]
a.remove(10)
print(a) #or
a=[]
for i in range(5):
    x=input("enter value:")
    a.append(x)
print("original list is:",a)
value=input("enter value to remove:")
a.remove(value)
print("list after deletion:",a) """
'''a=[5'"ram",10,"ravi",10]
a.reverse()
print(a) #or 
a=[]
for i in range(5):
    x=input("enter item to add in the list:")
    a.append(x)
a.reverse()
print(a) #ya
#note:if you write here like:
#c=a.reverse()
#print(c)  
a=[]
for i in range(5):
    x=int(input("enter number:"))
    a.append(x)
print("original list is:",a)
a.reverse()
print("list after reverse is:",a) '''
"""a=[5,2,8,3,7]
a.sort()
print(a) #ya
a=[]
for i in range(5):
    x=int(input("enter item to add in the list:"))
    a.append(x)
a.sort()
print(a)  #ya
#note:if you write here like:
#c=a.sort()
#print(c)  
a=[]
for i in range(5):
    x=int(input("enter number:"))
    a.append(x)
print("original list is:",a)
a.sort()  ascending #a.sort(reverse=True) descending 
print("list after sort is:",a) """ 
'''a=[5,2,8,3,7]
a.pop()
print(a) ''' 
"""a=[]
x=int(input("enter max size:"))
for i in range(x):
    val=input("enter value:")
    a.append(val)
print ("original list is:",a)
print("length of list is:",len(a))
print("max value in the list is:",max(a))
print("min value in the list is:",min(a))
b=a 
print("content of list a is:",a)
print("content of list b is:",b)
z=input("enter value to count:")
y=a.count(z)
print(z,"appears in the list",y,"times") 
z=input("enter value whose index you want to get:")
index=a.index(z)
print(z,"found at",index,"index")
val=input("enter value to insert:")
ind=int(input("enter index where you want to insert:"))
a.insert(ind,val)
print(a)
val=input("enter value to remove from the list:")
a.remove(val)
print(a)
print("original list is:",a)
a.reverse()
print("list after reverse is:",a)
a.sort ()
print("list after sorted is:",a)
a.pop()
print("last element popped is:",a) """
#sum of element of the list 
'''a=[]
size=int(input("how many element you want to enter"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
sum=0
for i in range(size):
    sum=sum+a[i]
print("sum of list element=",sum) '''
#count total num of odd&even in the list
"""a=[]
size=int(input("how many element you want to enter"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
even=0
odd=0
for i in range(size):
    if(a[i]%2==0):
        even=even+1
else:
    odd=odd+1
print("total even=",even,"total odd=",odd) """
#find min&max num in list
'''a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
    max=a[0]
for i in range(size):
    if(a[i]>max): #<min
        max=a[i]
print("max number=",max)
#reverse the list itself '''
"""a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
i=0
j=size-1
while(i<j):
    t=a[i]   
    a[i]=a[j]
    a[j]=t
    i=i+1
    j=j-1
    print("list after reverse=")
    for i in range(size):
        print(a[i]) """
#min&max value #max ki jagah min
'''a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
maxval=max(a) 
print("max value in the list is:",maxval)
a.remove(maxval)
smax=max(a)
print("second max value in the list=",smax)'''
"""a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
a.sort()
print("min num=",a[0])#max,a[size-1]
print("second min num=",a[1])#max,a[size-2]"""
# left shift
'''a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
print("original list is:",a)
first_element=a[0]
for i in range(1,size):
    a[i-1]=a[i]
a[size-1]=first_element
print("list after change=",a) '''
# right shift
"""a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
print("original list is:",a)
last_element=a[size-1]
for i in range(size-2,-1,-1):
    a[i+1]=a[i]
a[0]=last_element
print("list after change=",a) """
# insert element at a given position in a list
'''a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter number:"))
    a.append(val)
print("original list is:",a)
a.append(None)
pos=int(input("enter position:"))
key=int(input("enter element to insert:")
for i in range(size-1,pos-2,-1):
    a[i+1]=a[i]
a[pos-1]=key
print("list after insertion is:",a) ''' 
#delete a given number from the list 
"""a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter element:"))
    a.append(val)
print("unsorted list is:",a)
key=int(input("enter number to delete:") )
flag=0
for i  in range(size):
    if a[i]==key:
        pos=i
        flag=1
        break
if flag==0:
    print("element not found")
else:
    for i in range(pos,size-1):
        a[i]=a[i+1]
    a.pop(size-1)#a.pop()
    print("list after deletion:",a) """
#  n times left shift 
'''a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter element:"))
    a.append(val)
print("the original list is:",a)
n=int(input("enter how many position you want to shift"))
for count in range (n):
    x=a[0]
    for i in range (1,size):
        a[i-1]=a[i]
    a[size-1]=x
print("list after shifting:",a)  '''
# n times right shift 
"""a=[]
size=int(input("enter size of the list:"))
for i in range(size):
    val=int(input("enter element:"))
    a.append(val)
print("the original list is:",a)
n=int(input("enter how many position you want to shift"))
for count in range (n):
    x=a[size-1]
    for i in range (size-2,-1,-1):
        a[i-1]=a[i]
    a[0]=x
print("list after shifting:",a)  """
#traversing tuple
'''tuple1=(1,2,3,4)
for t in tuple1:
    print(t) #or
tuple1=(1,2,3,4)
for i in range(len(tuple1)):
    print(tuple1[i]) '''
#joining tuple 
"""tuple1=(1,2,3,4,5)
tuple2=(6,7,8)
tuple3=tuple1+tuple2
print(tuple3) """
#repeating or replicating tuples
"""tuple1=(1,2,3)
tuple2=tuple1*3
print(tuple2)"""
#slicing the tuple
'''tuple1=(10,11,12,13,14,15)
tuple2=tuple1[3:5]
print(tuple2) #or
tuple1=(10,11,12,13,14,15)
tuple2=tuple1[0:5:2]
print(tuple2) '''
#len()
"""employee=('ram','shyam',101,1.56)
print(len(employee)) """
#max()&min()&index&count
'''a=(10,20,30,45,20,30)
print(max(a))
print(min(a))
print(a.index(30))
print(a.count(30)) '''
#creating empty tuple
"""tuple() """
#creating tuple from a list
'''t=tuple([1,2,3])
print(t) '''
#creating tuple from string
"""t=tuple("xyz")
print(t) """
#creating tuple from key of dictionary
'''t=tuple({1:"m",2:"n"})
print(t) '''
#convert the tuple into a list to be able to change it
"""x=('apple','banana','cherry')
y=list(x)
y[1]='kiwi'
x=tuple(y)
print(x) """
#check if item exists
'''tuple=('ram','shyam','sita','gita')
if 'ram' in tuple:
    print('element is present in the tuple')
else:
    print('element is not present in the tuple')  '''
#add items
"""tuple=('apple','banana','cherry')
tuple[3]='orange'#this will raise an error
print(tuple) """
#delete tuple element
'''tuple=('ram','shyam','sita','gita')
print(tuple)
del(tuple)
print('after deleting tuple:')
print(tuple) ''' 
'''tuple1 = ('ram', 'shyam', 'sita', 'gita')
# Convert tuple to list
list1 = list(tuple1)
# Remove 'sita'
list1.remove('sita')
# Convert list back to tuple
tuple1 = tuple(list1)
# Print the updated tuple
print('Tuple after removing sita:', tuple1)  '''
#dictionary
"""dict={'brand':'suzuki','model':'dzire','year':2020}
print(dict)
x=dict['model']
print(x)
y=dict.get('model')
print(y) """
#loop through a dictionary
'''dict={'brand':'suzuki','model':'dzire','year':2020}
for x in dict:
    print(x) ''' #this will print the index value   
"""dict={'brand':'suzuki','model':'dzire','year':2020}
for x in dict:
    print(dict[x])#this will print the value #ya
    dict={'brand':'suzuki','model':'dzire','year':2020}
for x in dict.values():
    print(x) """
'''dict={'brand':'suzuki','model':'dzire','year':2020}
for x,y in dict.items():
    print(x,y) '''
#change values
"""dict={'brand':'suzuki','model':'dzire','year':2020}   
dict['year']=2018
print(dict) """
# adding new element in the dictionary
'''dict={'brand':'maruti','model':'dzire','year':2020}
print(dict)
dict['color']='white'
print(dict) '''
#program implemention 
"""dict={'brand':'maruti','model':'dzire','year':2020}
x=len(dict)
print("length of the dictionary=",x) """
'''dict={'brand':'maruti','model':'dzire','year':2020}
dict.pop('model')
print(dict) '''
"""dict={'brand':'maruti','model':'dzire','year':2020}
dict.popitem()
print(dict) """
'''dict={'brand':'maruti','model':'dzire','year':2020}
del dict['year']
print(dict) '''
"""dict={'brand':'maruti','model':'dzire','year':2020}
del dict
print(dict) """
'''dict={'brand':'maruti','model':'dzire','year':2020}
dict.clear()
print(dict) '''
"""dict={'brand':'maruti','model':'dzire','year':2020}
x=dict.copy()
print(x) """
'''x=('firstkey','secondkey','thirdkey')
y=0
dict=dict.fromkeys(x,y)
print(dict) '''
"""dict={'brand':'suzuki','model':'dzire','year':2020}
x=dict.setdefault('brand','toyota')
print(x) """
'''dict={'brand':'suzuki','model':'dzire','year':2020}
x=dict.setdefault('place','new delhi')
print(x) 
print(dict) ''' 
"""dict={'brand':'suzuki','model':'dzire','year':2020}
dict.update({'color':'white'}) 
print(dict) """
'''student_DB={}
#ask input from user or 'q' to exit
while True:
    line=input("please input the ID and name separated by comma or q to exit:")
    if line =='q':
        break
    id,name=line.split(',')
    student_DB.update({id:name})
#output 
for x,y in student_DB.items():
    print(x,y)
#searching a key
key=input('enter ID to search:')
if key in student_DB:
    print('key=',key,'value=',student_DB[key])
else:
    print('key not found') ''' 
"""mySet ={"apple","banana","cherry"}
mySet.add("orange")
print(mySet) """
'''mySet ={"apple","banana","cherry"}
mySet.remove("banana") 
print(mySet)  '''
"""mySet ={"apple","banana","cherry"}
mySet.discard("banana") 
print(mySet) """
'''mySet ={"apple","banana","cherry"}
mySet.clear() 
print(mySet) '''
"""a={1,2,3}
b={3,4,5}
print(a|b) """
'''a={1,2,3}
b={3,4,5}
print(a&b) '''
"""a={1,2,3}
b={3,4,5}
print(a-b) """
'''a={1,2,3}
b={3,4,5}
print(a<=b) '''
"""a={1,2,3}
b={3,4,5}
print(a>=b) """
'''set1 = {"apple", "banana", "cherry"}
set1.pop()
print(set1) '''
"""set1 = {"apple", "banana", "cherry"}
set2 = {"mango", "pineapple", "banana"}
set3 = set1.union(set2)
print(set3) """
