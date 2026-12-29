Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# int datatypes
# int float str tuple dict set bool list
name = input()
abc
name
'abc'
name = input("Enter the name:")
Enter the name: abc
name
' abc'
name = input("Enter the namr:")
Enter the namr:1234567890
name
'1234567890'
 marks = int(input("Enter the marks:"))
 
SyntaxError: unexpected indent

marks = int(input("Enter the marks:"))
Enter the marks: 44
marks
44
type(marks)
<class 'int'>
price = float(input("Enter the price:"))
Enter the price:44.4
price
44.4
type(price)
<class 'float'>
names = input()
names
a,b,c,d
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    a,b,c,d
NameError: name 'a' is not defined
# how to take integer,float,string values
names = input()
a b c d
names
'a b c d'
names = input().split(' ')
a bc dcd fjgh
names
['a', 'bc', 'dcd', 'fjgh']
names = input().split()
fufj ioew qehr oekt
names
['fufj', 'ioew', 'qehr', 'oekt']
marks = input().split()
1 2 3 4 5 6 
marks
['1', '2', '3', '4', '5', '6']
map(int,input().split())
5 6 7 8 9
<map object at 0x000002F9897A9150>
marks = list(map(int(input().split()))
1 32 43 654 7543
             
SyntaxError: '(' was never closed
marks = list(map(int(input().split())))
1 32 43 654 7543
             
SyntaxError: multiple statements found while compiling a single statement
marks = list(map(int,input().split()))
1 32 43 654 7543
             
SyntaxError: multiple statements found while compiling a single statement
marks = list(map(int,input().split()))
             
1 2 34 456 789
marks
             
[1, 2, 34, 456, 789]
prices = list(map(int,input().split()))
             

22.3 44.5 456.5 24.7
             
SyntaxError: invalid syntax
>>> prices = list(map(int,input().split(' ')))
...              
12 34.5 44.4 56
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    prices = list(map(int,input().split(' ')))
ValueError: invalid literal for int() with base 10: '34.5'
>>> prices = list(map(int,input().split(' ')))
...              
1 2 3 4 5
>>> prices
...              
[1, 2, 3, 4, 5]
>>> prices = list(map(float,input().split()))
...              
12 22.2 44.4 56
>>> prices
...              
[12.0, 22.2, 44.4, 56.0]
>>> prices = set(map(int,input().split()))
...              
1 2 3 4 5
>>> prices
...              
{1, 2, 3, 4, 5}
>>> prices = tuple(map(int,input().split()))
...              
1.1 2.2 3.3 4.4
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    prices = tuple(map(int,input().split()))
ValueError: invalid literal for int() with base 10: '1.1'
>>> prices = tuple(map(float,input().split()))
...              
1.1 2.2 3.3 4.4
>>> prices
...              
(1.1, 2.2, 3.3, 4.4)
