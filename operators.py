Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
# str list tuple set dict
s = 'python programming'
'python' in s
True
'm' in s
True
'z' in s
False
'y' not in s
False
l = [1,2,3,4]
4 in l
True
5 is not in l
SyntaxError: invalid syntax
5 not in l
True
1 in l
True
t = (10,20,30,40)
40 in t
True
50not in t
True
s = {1,2,3}
3 in s
True
4 not in s
True
d = {1:10,2:20,3:30,4:40}
1 in d
True
3 in d
True
40 in d
False
10 in d
False
c = 'code'
'o' in c
True
k = 'mini'
'm' in k
True
membership operator is in up
SyntaxError: invalid syntax
identity operator
SyntaxError: incomplete input
l = [1,2,3,4,5]
m = [1,2,3,4,5]
l == m
True
l is m
False
id(l)
1595442205376
id(m)
1595409796096
n = l
n
[1, 2, 3, 4, 5]
l == n
True
l is n
True
id(l)
1595442205376
id(n)
1595442205376
n
[1, 2, 3, 4, 5]
n.append(10)
n
[1, 2, 3, 4, 5, 10]
l is not m
True
l is not n
False
#bitwise opearator
& | ^ << >> ~
SyntaxError: invalid syntax
1 = 0001
SyntaxError: leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
'''1 =0001
2 = 0010
3 = 0011
4 = 0100
5 = 0101
6 = 0110
7 = 0111
8 = 1000
9 = 1001
10 = 1010
11 = 1011
12 = 1100
13 = 1101
14 = 1110
15 = 1111

&
00 10 01 = 0
11 = 1

... |
... 00 = 0
... 01 10 11 = 1
... 
... ^
... 00 11 = 0
... 10 01 = 1
... 
... 7 - 0111
... 14 -1110
... --------
... 6 - 0110 '''
'1 =0001\n2 = 0010\n3 = 0011\n4 = 0100\n5 = 0101\n6 = 0110\n7 = 0111\n8 = 1000\n9 = 1001\n10 = 1010\n11 = 1011\n12 = 1100\n13 = 1101\n14 = 1110\n15 = 1111\n\n&\n00 10 01 = 0\n11 = 1\n\n|\n00 = 0\n01 10 11 = 1\n\n^\n00 11 = 0\n10 01 = 1\n\n7 - 0111\n14 -1110\n--------\n6 - 0110 '
>>> 2&3
2
>>> 8&9
8
>>> 7|14
15
>>> 7^14
9
>>> 2<<4
32
>>> 32>>2
8
>>> ~12
-13
>>> ~4
-5
>>> 4|8
12
>>> 4^8
12
>>> 4<<8
1024
>>> 8>>4
0
