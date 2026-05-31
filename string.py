Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="codegnan"
len(a)
8
b="python"
len(b)
6
c=""
len(c)
0
#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count(twinkle)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a.count(twinkle)
NameError: name 'twinkle' is not defined
a.count("twinkle")
2
a.count(""0
        
SyntaxError: '(' was never closed
a.count("")
        
28
#find a string
        
a="python"
        
a.find("t")
        
2
a.find("n")
        
5
b="hello"
        
b.find("l")
        
2
#escape sequences
        
#\n->new line
        
#\t->tab space
        
a="name\nmalilid\tmobileno"
        
print(a)
        
name
malilid	mobileno
b="name:abraham\nmailid:palleabraham@043.com\tmobileno:8008346228"
        
print(b)
        
name:abraham
mailid:palleabraham@043.com	mobileno:8008346228
#replace()
        
a="wait until you succeed"
        
a.replace("wait","work")
        
'work until you succeed'
b="wait until you succeed"
        
b.replace("until","run")
        
'wait run you succeed'
#upper()
        
a="code"
        
a.upper()
        
'CODE'
#lower()
        
b="PYTHON"
        
b.lower()
        
'python'
c="abraham"
        
C.upper()
        
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    C.upper()
NameError: name 'C' is not defined. Did you mean: 'c'?
c.upper("a")
        
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    c.upper("a")
TypeError: str.upper() takes no arguments (1 given)
c.capitalize()
        
'Abraham'
d="python course"
        
d.tittle()
        
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    d.tittle()
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
d.title()
        
'Python Course'
#conditions
        
a="hello"
        
a.isupper()
        
False
a.islower()
        
True
a.isdigit()
        
False
c="helloworld"
        
c.isalpha()
        
True
a="abraham123"
        
a.isalnum()
        
True
b="abraham@12"
        
b.islnum()
        
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    b.islnum()
AttributeError: 'str' object has no attribute 'islnum'. Did you mean: 'isalnum'?
>>> b.isalnum()
...         
False
>>> c="java"
...         
>>> c.startswith("j")
...         
True
>>> c.endswith("a")
...         
True
>>> #strip()
...         
>>> #lstrip(),rstrip()
...         
>>> a="     abraham   "
...         
>>> a.strip()
...         
'abraham'
>>> a.lstrip()
...         
'abraham   '
>>> a.rstrip()
...         
'     abraham'
>>> #split()
...         
>>> a="python java c c++"
...         
>>> a.split()
...         
['python', 'java', 'c', 'c++']
>>> b="pythonjava"
...         
>>> b.split()
...         
['pythonjava']
>>> c=" i am learning python coures"
...         
>>> c.split()
...         
['i', 'am', 'learning', 'python', 'coures']
