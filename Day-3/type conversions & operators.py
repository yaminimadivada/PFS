Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a = 10
a
10
float(a)
10.0
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
dict(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    dict(a)
TypeError: 'int' object is not iterable
str(a)
'10'
set(a)
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    set(a)
TypeError: 'int' object is not iterable
bool(a)
True
bool(0)
False
b = 10.3
int(b)
10
complex(b)
(10.3+0j)
str(b)
'10.3'
list(b)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
bool(b)
True
c = 10+2j
int(c)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
str(c)
'(10+2j)'
s = 'codegnan'
a = '123'
int(s)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    int(s)
ValueError: invalid literal for int() with base 10: 'codegnan'
int (a)
123
float(a)
123.0
complex(a)
(123+0j)

complex(s)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    complex(s)
ValueError: complex() arg is a malformed string
list(a)
['1', '2', '3']
list(s)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
tuple(s)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
set(s)
{'d', 'e', 'o', 'g', 'n', 'a', 'c'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(d)
Traceback (most recent call last):
  File "<pyshell#42>", line 1, in <module>
    bool(d)
NameError: name 'd' is not defined. Did you mean: 'id'?
bool(s)
True
l = [1,2,3,4,5}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
l = [1,2,3,4,5]
int(l)
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
complex(l)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
str(l)
'[1, 2, 3, 4, 5]'
bool(l)
True
t = (1,2,3,4,4)
int(t)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
complex(t)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
str(t)
'(1, 2, 3, 4, 4)'
list(t)
[1, 2, 3, 4, 4]
set(t)
{1, 2, 3, 4}
bool(t)
True
dict(t)
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    dict(t)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
s = {1,2,3,4,4}
s
{1, 2, 3, 4}
int(s)
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
complex(s)
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    complex(s)
TypeError: complex() first argument must be a string or a number, not 'set'
dict(s)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    dict(s)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(t)
True
d = {1:2,2:4,3:6,4:8,5:10}
int(d)
Traceback (most recent call last):
  File "<pyshell#68>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
complex(d)
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    complex(d)
TypeError: complex() first argument must be a string or a number, not 'dict'
list(d)
[1, 2, 3, 4, 5]
set(t)
{1, 2, 3, 4}
tuple(t)
(1, 2, 3, 4, 4)
bool(t)
True
int(k)
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    int(k)
NameError: name 'k' is not defined
float(k)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    float(k)
NameError: name 'k' is not defined
dict(k)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    dict(k)
NameError: name 'k' is not defined
complex(k)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    complex(k)
NameError: name 'k' is not defined
str(d)
'{1: 2, 2: 4, 3: 6, 4: 8, 5: 10}'
.......................................
SyntaxError: invalid syntax

myvar = 10
MYVAR = 10
myVar = 10
my_var =10
my_var123 = 10
my var = 19
SyntaxError: invalid syntax
my.var = 10
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    my.var = 10
NameError: name 'my' is not defined
m = 10
M = 10
_ = 10
l = 10
1my = 10
SyntaxError: invalid decimal literal
 my = 10
 
SyntaxError: unexpected indent
m = 10
M = 10
m
10
M = 20
M
20
if = 10
SyntaxError: invalid syntax
arithmetical operator
SyntaxError: incomplete input
# + - * % / // **
a = 10
b = 20
a+b
30
a-b
-10
a*b
200
a/b
0.5
a%b
10
a//b
0
a**b
100000000000000000000
comparision operator
SyntaxError: incomplete input
# < > >=
# < > >= <= == !=
a<b
True
a>b
False
a<=b
True
a>=b
False
a==b
False
a!=b
True
assignment operator
SyntaxError: incomplete input
 += -= <= >= /= *= %= //= **=
 
SyntaxError: unexpected indent
c = 10
b = 20
a = 30
a
30
b
20
c
10
a=b=c=10
a
10
b
10
c
10
a,b,c = 10,20,30
a
10
b
20
c
30
a,b,c = c,b,a
a
30
b
20
c
10
a,b,c=c,b,a #swapping the values
a,b = b,a
a
20
b
10
a,c = c,a
a
30
c
20
a = a+10
a
40
b = b+10
b
20
c - c+10
10
c=c+109
c
129
>>> a += 20
>>> a
60
>>> a// =2
SyntaxError: invalid syntax
>>> a
60
>>> a//=2
>>> a
30
>>> a *=30
>>> a
900
>>> a **=0.4
>>> a
15.194870523363548
>>> logical operator
SyntaxError: incomplete input
>>> # and or not
>>> a
15.194870523363548
>>> a=10
>>> a%2==0 and a<20
True
>>> a=11
>>> a%2==0 and a<20
False
>>> a%2==0 or a<20
True
>>> a=31
>>> a%2==0 or a<20
False
>>> not a%2==0
True
>>> not a%2!=0
False
>>> 
