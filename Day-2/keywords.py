Python 3.13.5 | packaged by Anaconda, Inc. | (main, Jun 12 2025, 16:37:03) [MSC v.1929 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
import keyword
>>> print(keyword.kwlist)
['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
>>> import keyword
>>> print(len(keyword.kwlist))
35
>>> 
========================================= RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 2/numerical datatypes.py ========================================
>>> type(a)
<class 'int'>
>>> type(b)
<class 'float'>
>>> 
========================================= RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 2/sequntial datatypes.py ========================================
>>> type(s)
<class 'str'>
>>> type(l)
<class 'list'>
>>> l
[1, 2, 3, 4, 5]
>>> type(t)
<class 'tuple'>
>>> t
(1, 2, 3, 4)
>>> 
========================================== RESTART: C:/Users/POOJITHA/Desktop/PFS 73/DAY 2/mapping datatypes.py =========================================
>>> type(s)
<class 'set'>
>>> s
{1, 2, 3, 4}
>>> type(d)
<class 'dict'>
>>> d
{1: 1, 2: 2, 3: 3}
>>> type(status)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    type(status)
NameError: name 'status' is not defined. Did you mean: 'satus'?
>>> type(satus)
<class 'bool'>
