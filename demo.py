# python in print funtion
'''print("hello papa") '''
 #check the age of voter
"""a=int(input("bhai apni age bta"))
if(a>=18):
    print("bhai vote dal dwa ke")
else:
    print("mummy ka dud pio bacche ho abhi") """
#addition two num
''' a=5;
    b=8;
    c=a+b;
# print(c);
# print ("addition ="c);
# print("addition of ",a,"and",b,"=",c); '''
""" a=int(input("enter 1st number:"));
b=int(input("enter 2nd number:"));
c=a+b;
print("addition=",c); """
#identity operator/program implementation
'''  x=5.2
if (type(x) is not int):
     print("correct")
else:
     print("incorrect") ''' 
"""a=int(input("enter 1st number:"));
b=int(input("enter 2nd number:"));
add=a+b;
mui=a*b;
div=a/b;
sub=a-b;
print("addition=",add);   
print("subtraction=",sub);
print("division=",div); """ 
#control statement/if 
'''a=int(input("enter number to check:"));
if a%2==0:
    print("the number is even");
else:
    print("the number is odd"); '''
""" a=int(input("enter 1st number"));
b=int(input("enter 2nd number"));
c=int(input("enter 3rd number"));
if a>b and a>c:
    print("max number=",a);
elif b>a and b>c:
    print("max number=",b);
else:
    print("max number=",c); """
"""a=int(input("enter 1st number:"));
if a>0:
    print("number is positive:");
elif a<0:
    print("number is negative:");
else:
    print("zero"); """
''' a=int(input("enter number:"))
b=int(input("enter number:"))
c=int(input("enter number:"))
if (a>b and a<c)or(a<b and a>c):
    print("middle number=",a)
elif (b>a and b<c)or (b<a and b>c):
    print("middle number=",b)   
else:
    print("middle number=",c)'''
# percentage of marks
"""a=int(input("enter number:"))
b=int(input("enter number:"))
c=int(input("enter number:"))
d=int(input("enter number:"))
e=int(input("enter number:"))
total=a+b+c+d+e
percent=(total/500)*100
print("total marks=",total,"percentage=",percent)
if percent>=80:
    print("grade a")
elif percent>=60:
    print("grade b")
elif percent>=40:
    print("grade c")
else:
    print("grade d")"""
#leaP year 
'''year=2024
if (year%4==0 and year%100!=0) or (year%400==0):
    print("is a leap year") 
else:
    print(f"{year} is not a leap year")'''
#if/elif/else
'''name="saurav"
if name.endswith("v"):
   print("{name}yes it end with'v'")
else:
    print("{name}not end with 'v'")'''
"""num=int(input("enter a number"))
if num>0:
    print("+ve")
elif num<0:
    print("-ve")
else:
    print("zero")""" 
# while loop  
"""i=1
while(i<=10):
    print(i)
    i=i+1"""
'''n=int(input("enter number upto which you want to print"))
i=1
while(i<=n):
    print(i)
    i=i+1'''
"""i=10
while(i>=1):
    print(i)
    i=i-1"""
'''n=int(input("enter number:"))
while(n>=1):
    print(n)
    n=n-1'''
"""n=int(input("enter number upto which you want to sum"))
i=1
sum=0
while(i<=n):
    sum=sum+i
    i=i+1
    print("sum=",sum)"""
'''n=int(input("enter number upto which you want to sum"))
i=1
sum=0
while(i<=n):
    sum=sum+(i*i)
    i=i+1
    print("sum of squre=",sum)'''
"""n=int(input("enter number:"))
i=1
sum=0
while(i<=n):
    sum=sum+(i*i*i)
    i=i+1
    print("sum of cube=",sum)"""
'''n=int(input("enter number upto which you want to sum"))
i=2
while(i<=n):
    print(i)
    i=i+2'''
"""n=int(input("enter number upto which you want to sum"))
i=1
while(i<=n):
    if i%2==0:
          print(i)
    i=i+1"""
'''n=int(input("enter number upto which you want to add even number"))
i=2
sum=0
while(i<=n):
    sum=sum+i
    i=i+2
    print("sum of even number=",sum)'''
"""n=int(input("enter number upto which you want to add even number"))
i=1
sum=0
while(i<=n):
    if i%2==0:
          sum=sum+i
    i=i+1
print("sum of even number=",sum)"""
'''n=int(input("how many even number you want to add:"))
i=1
sum=0
count=0
while(count<n):
    if(i%2==0):
        sum=sum+1
        count=count+1
    i=i+1
print("sum of even number=",sum)'''
"""i=int(input("enter to find sum of squre of digits"))
sum=0
while(i>0):
    sum=sum+(i%10)*(i%10)
    i=i//10
    print("sum of square of each digits=",sum)"""
'''i=int(input("enter to find sum of squre of digits"))
sum=0
while(i>0):
    sum=sum+(i%10)*(i%10)*(i%10)
    i=i//10
    print("sum of cube of each digits=",sum)'''
#armstrong /153 ka cube siprit jaise 1 5 3 and add return same value 153
"""i=int(input("enter number to check for armstrong"))
orig=i
sum=0
while(i>0):
    sum=sum+(i%10)*(i%10)*(i%10)
    i=i//10
if orig==sum:
    print("number is armstrong")
else:
    print("number is not armstrong")"""
# product of digit 234so 2*3*4 the value24
'''i=int(input("enter number:"))
prod=1
while(i>0):
    prod=prod*(i%10)
    i=i//10
    print("product of digit=",prod)'''
#reverse number
"""i=int(input("enter number:"))
rev=0
while(i>0):
    rev=(rev*10)+i%10
    i=i//10
    print("reverse=",rev)"""
# indexing 
'''str3="hello world"
print(str3[10])'''
"""str1="hello world"
print(str1[-11])"""
#slicing 
'''str="hell0 world"
print(str[0:4]) '''
"""str="hell0 world"
print(str[-11:-7])"""
#skiping characters
'''s="hello world"
print(s[6:1:-2]) '''
#reverse
"""s="hello world"
print(s[: :-1])"""
'''s="complex slicing"
print(s[2:10:3])'''
# memvership operator with string 
"""name='kannu'
print('a' in name) """
#comarision operator
'''print ('delhi'!='Delhi') '''
#funtion related to string
"""name='anshika'
print(max(name))
print(min(name))
print(len(name))
print(sorted(name)) """
'''name='Anshika'
print(sorted(name,reverse=True))'''
"""name='sAuRaV gUpTa'
print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.title())
print(name.swapcase()) """
#Count/Find/Index
'''s='name is nitish'.count('i')
print(s)
s='name is nitish'.find('y')
print(s)
s='name is nitish'.index('t')
print(s) '''
# Ends with/Start with
"""s='my name is kannu'.endswith('kannu') 
print(s) """
#Format 
'''name='Lucky'
gender='Female'
print(f"my name is {name} and my gender is {gender}")'''
#isalnum()/include num and alpha
"""s='kannu123'
print(s.isalnum())"""
#isidentifier
'''s='firstname'
print(s.isidentifier())'''
#join $split funtion
"""a='my name is kannu'.split()
print(a)"""
'''a = ' '.join(['my', 'name', 'is', 'kannu'])
print(a)  '''
#replace funtion
"""s='my name is anshi'.replace('anshi','anshika')
print(s)"""
#strip funtion
'''name ='saurav'
print(name.strip())'''
# strings/break down the code step by step 
"""num = 123   # Initialize num with 123
a = num % 10   # Get the last digit (123 % 10 = 3)
num = num // 10  # Remove the last digit (123 // 10 = 12)
b = num % 10   # Get the new last digit (12 % 10 = 2)
c = num // 10  # Get the remaining digit (12 // 10 = 1)
print(a + b + c)  # Sum of the digits (3 + 2 + 1)"""
'''num='123'
num=str(num)
a=int(num[0])
b=int(num[1])
c=int(num[2])
print(a+b+c)'''
#syntax of for loop
"""for i in [1,4,7]:
    print(i) """
#range of for loop
'''for i in range (0,6):
    print(i)'''
"""for i in range (2,11,2):
    print(i) """
#list of for loop
'''list =[30,48,74,85,25,21,12]
for i in list:
    if i<30:
        continue
    print (i)'''
"""num=[1,2,3,4,5]
for i in num:
    if i%2==0:
        print("even")
    else:
        print("odd") """
 # find the first negative num 
'''num_list =[1,5,9,-4,-8]
for num in num_list:
    if num<0:
        print(num)
        break'''
#palindromic/revese same digit        
"""num_list = [415, 121, 454]
for num in num_list:  # Looping through the numbers in the list
    num_str = str(num)  # Convert the number to a string
    if num_str == num_str[::-1]:  # Check if it's the same when reversed
        print(f"{num} is palindromic")
    else:
        print(f"{num} is not palindromic")"""
#nesterd loop
'''for i in range (1,11):
    for j in range (1,6):
        print(f"{i}*{j}={i*j}",end="\t")
        print()'''
#while loop
"""num=0
while num<1: #condition
    print('a')  #statement"""
#sum of n natural num
'''n=int(input("enter a num:"))
sum=(n*(n+1))//2
print("sum of first n natural num",sum)'''
# total sum of digit
"""n = int(input("Enter a number: "))  # Get input from the user
total = 0  # Initialize sum
while n > 0:
    digit = n % 10  # Extract last digit
    total = total + digit  # Add digit to sum
    n = n // 10  # Remove last digit
print("The total sum of digits:", total)  # Print final result"""
#reverse num
'''n=int(input("enter num"))
rev=0
while(n>0):
    dig=n%10
    rev=rev*10+dig
    n=n//10
    print("reverse of the num:",rev)'''
#adding element to list 
#append
"""l=[1,2,3,4]
l.append(5)
print(l)"""
#extend
'''l=[1,2,3,4,5]
l.extend([6,7,8,9,10])
print(l)'''
#insert funtion
"""l=[1,2,3,4,5,6,7,8,9,10]
l.insert(4,"anshi")
print(l)"""
'''l=[1,2,3,4,"anshi",5,6,7,8,9,10]
l[4]="anshika"
print(l)'''
#delete funtion
"""l=[1,2,3,4,5,6,7,8,9,10]
del l[4]
print(l)"""
'''l=[1,2,3,4,5,6,7,8,9,10]
del l[2:6]
print(l)'''
#remove
"""l=[1,2,3,4,5,6,7,8,9,10]
l.remove(4)
print(l)"""
#pop
'''l=[1,2,3,4,5,6,7,8,9,10]
l.pop(4)
print(l)'''
#clear
"""l=[1,2,3,4,5,6,7,8,9,10]
l.clear()
print(l)""" 
#break down the indexing step by step
'''j=[[[1,2,3,[4,5]]]]
print(j[0][0][3][1]) ''' 
#both list are combined into a single list
"""l=[1,2,3]+[1,2,3]
print(l)"""
# list is repeated 3 times
'''l=[1,2,3]*3
print(l)'''
#operator checks an element in list
"""l=['a','b','c']
print('c' in l)"""
'''l=['a','b','c']
print('d' not in l)'''
#l is list and i is for loop variable
"""l=[[1,2,3],[1,2,3]]
for i in l:
    print(l)"""
'''l = [1, 2, 3, 4, 5]
print(len(l))  # Output: 5 (length of the list)
print(max(l))  # Output: 5 (maximum value in the list)
print(min(l))  # Output: 1 (minimum value in the list)
print(sorted(l))  # Output: [1, 2, 3, 4, 5] (returns a new sorted list in ascending order)
print(sorted(l, reverse=True))  # Output: [5, 4, 3, 2, 1] (returns a new sorted list in descending order)
print(l.sort(reverse=True))  # Output: None (sorts `l` in place and returns `None`)
print(id(l))  # Outputs the memory address of `l`
print(id(sorted(l, reverse=True)))  # Outputs a different memory address, since `sorted()` returns a new list'''
"""s="pythonprogramming"
print(s[2:10:2])"""
#s.cap() convert the first character to uppercase to lowercase htoH
#.swaps uppercaseletters to lowercase and vice versa
'''s="helloworld"
print(s.capitalize().swapcase())'''
#squre of a list
"""l=[1,2,3,4,5]
sqr = []
for i in l:
    sqr.append(i**2) 
    print(sqr)"""
'''l=[1,2,3,4,5]
l=[i**2 for i in l if i%2==0]#Filtering even num:-l: [2, 4] of Squaring them:
print(l)'''
"""print([num for num in range(1,51) if num%5==0])"""
'''My_list = ["ireland", "india", "newzealand", "pakistan"]
l = [i for i in My_list if i.endswith("land")]
print(l)'''
"""basket = ["banana", "apple", "grapes", "kiwi"]
my_list = ["apple", "banana", "kiwi", "mango"]  
new_list = [i for i in basket + my_list if i.startswith("a")]
print(new_list)"""
'''l1=[1,2,3]
l2=["a","b","c"]
new_list=[i*j for i in l1 for j in l2]
print(new_list)'''
"""l1=[1,2,3,4]
l2=[-1,-2,-3,-4]
new_list=[(i+j) for i,j in zip(l1,l2)]# list comprehension & adds the paired
print(new_list)"""
'''count=0
string=input("enter a string:")
char_to_find=input("enter a char to find:")
for i in string:
    if i==char_to_find:
        count+=1
        print("char found",count,"times")''' 
        #---------------------#
"""def is_palindrome(s: str) -> bool:
    # Remove spaces and convert to lowercase
    cleaned_s = ''.join(s.lower().split())
    # Check if cleaned string is equal to its reverse
    return cleaned_s == cleaned_s[::-1]
# Example usage
print(is_palindrome("A man, a plan ,a canal: Panama"))  # True
print(is_palindrome("Hello"))  # False"""
'''def reverse_words(sentence: str) -> str:
    # Split the sentence into words, reverse each word, and join them back
    return ' '.join(word[::-1] for word in sentence.split())
# Example usage
print(reverse_words("Hello World"))  # "olleH dlroW" '''
"""def longest_word(sentence: str) -> str:
    # Split the sentence into words
    words = sentence.split()
    # Return the longest word using max with key=len, or an empty string if no words exist
    return max(words, key=len, default="")
# Example usage
sentence = "Find the longest word in this sentence easily"
print("The longest word is:", longest_word(sentence))  # Output: "sentence" """
'''def remove_duplicates(s):
    seen = set()
    result = []
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    return ''.join(result)
# Example usage
input_string = "programming"
output_string = remove_duplicates(input_string)
print("Input String:", input_string)
print("Output String:", output_string)  '''
"""def compress_string(s):
    if not s:
        return ""
    
    compressed = []
    count = 1
    
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            compressed.append(s[i - 1] + (str(count) if count > 1 else ""))
            count = 1
    
    compressed.append(s[-1] + (str(count) if count > 1 else ""))
    
    return ''.join(compressed)

# Example usage
input_string = "aaabbcddd"
output_string = compress_string(input_string)
print("Input String:", input_string)
print("Compressed String:", output_string)  """
'''def first_non_repeating_char(s):
    char_count = {}
    
    # Count the frequency of each character
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Find the first character with a count of 1
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None  # Return None if all characters are repeating

# Example usage:
print(first_non_repeating_char("swiss"))  # Output: 'w'  '''
"""def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count

# Example usage:
print(string_length("hello"))  # Output: 5 """
'''def extract_username(email):
    return email.split('@')[0]

# Example usage:
email = "nitish24singh@gmail.com"
username = extract_username(email)
print(username)  # Output: 'nitish24singh'  '''
"""def count_char_frequency(string, char):
    return string.count(char)

# Example usage
text = "hello how are you"
char_to_count = 'h'
frequency = count_char_frequency(text, char_to_count)

print(f"The frequency of '{char_to_count}' in the string is {frequency}") """
'''def remove_character(string, char):
    return string.replace(char, '')

# Example usage
text = "hello how are you"
char_to_remove = 'h'
new_text = remove_character(text, char_to_remove)

print(f"String after removing '{char_to_remove}': {new_text}") '''
"""def count_words(string):
    count = 0
    in_word = False

    for char in string:
        if char.isalnum():  # Checks if the character is part of a word
            if not in_word:
                count += 1  # A new word starts
                in_word = True
        else:
            in_word = False  # End of a word

    return count

# Example usage
text = "Hello, how are you?"
word_count = count_words(text)

print(f"The number of words in the string is: {word_count}")  """
'''def to_title_case(string):
    result = ""
    capitalize_next = True  # To capitalize the first letter of each word

    for char in string:
        if char.isalpha():
            if capitalize_next:
                result += char.upper()  # Convert first letter of word to u  '''
"""def int_to_string(number):
    return str(number)

# Example usage
num = 12345
string_num = int_to_string(num)

print(f"Integer: {num}, Type: {type(num)}")
print(f"Converted String: '{string_num}', Type: {type(string_num)}") """
'''def transform_string(s):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    seen = set()
    transformed = []
    
    # Step 1 & Step 2: Replace vowels with uppercase and remove duplicates while preserving order
    for char in s:
        new_char = char.upper() if char in vowels else char
        if new_char not in seen:
            seen.add(new_char)
            transformed.append(new_char)
    
    # Step 3: Reverse the final string
    return ''.join(transformed[::-1])

# Example usage:
s = "programming"
print(transform_string(s))  # Output: "GnMOrP"  '''
'''def remove_odd_indices(s):
    return s[::2]  # Select characters at even indices (0, 2, 4, ...)

# Example usage:
s = "programming"
print(remove_odd_indices(s))  # Output: "pormig"  '''
#sum of even & odd digits
"""i=int(input("enter number:"))
sum=0
prod=1
while(i>0):
    d=i%10
    if d%2==0:
        sum=sum+d
    else:
        prod=prod*d
    i=i//10
    print("sum of digit=",sum,"product of digit=",prod)"""
# number is palindrome or not (reverse value are same value -525=525)
'''i=int(input("enter number:"))
rev=0
x=i
while(i>0):
    rev=(rev*10)+i%10
    i=i//10
    if(x==rev):
        print("palindrome number")
    else:
        print("not palindrome")'''
"""n=int(input("enter number:"))
count=0
i=1
while(i<=n):
    if(n%i==0):
        count=count+1
    i=i+1
if(count==2):
    print("prime number")
else:
    print("not prime")"""
'''i=int(input("enter number:"))
fac=1
while(i>0):
    fac=fac*1 
    i=i-1
print("factorial=",fac)'''
# fibonacci series 
"""n=int(input("enter number:"))
x=0
y=1
z=0
while(z<=n):
    print(z)
    x=y
    y=z
    z=x+y"""
# Nested while loop 
'''i=1
while i<=5:
    j=1
    while j<=i:
        print('*',end='')
        j=j+1
    print ()
    i=i+1
#revese print *  '''
"""   i=1
    while i<=5: #count no of row 
        b=1
        while b<=5-i: #blank space
            print(" ",end="")
            b=b+1
        j=1#star printing
        while j<=i:
            print("*",end="")
            j=j+1
        print()
        i=i+1 """ 
