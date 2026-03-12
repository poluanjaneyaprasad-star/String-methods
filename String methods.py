Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#length-len()
a="codegnan"
len(a)
8
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1

# count
a="twinkle twinkle little star"
a.count("twinkkle")
0
a.count("twinkle")
2
a.count("T")
0
a.count("t")
5
a.count("i")
3
a.count(" ")
3

#find a string
a="python"
a.find(y)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    a.find(y)
NameError: name 'y' is not defined
a="python"
a.find("y")
1
a.find("th")
2
b="codegnan"
b.find("n")
5



#escape sequances
#\n->new line
#\t->tab space
a="name\nmobileno\tmailid\ncity
SyntaxError: unterminated string literal (detected at line 1)
a="name\nmobileno\tmailid\ncity"
print(a)
name
mobileno	mailid
city
a="name:anji\nmobileno:9988007700\tmailid:anji@gmail.com\ncity:vijaywada"
print(a)
name:anji
mobileno:9988007700	mailid:anji@gmail.com
city:vijaywada
#replace

a="wait until you succes"
a.replace("wait","work")
'work until you succes'
b="wait wait until you succes"
b.replace("wait","work")
'work work until you succes'
b.replace("wait","work",1)
'work wait until you succes'
#Upper()
a="hello"
a.upper()
'HELLO'
#lower()
a="HELLO"
a.lower()
'hello'
c="python"
c.capitalize()
'Python'
d=" iam in class"
d.title()
' Iam In Class'
#conditions
a="code"
a.isupper()
False
a.islower()
True
a.endwithe()
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    a.endwithe()
AttributeError: 'str' object has no attribute 'endwithe'. Did you mean: 'endswith'?
a.endwith("e")
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    a.endwith("e")
AttributeError: 'str' object has no attribute 'endwith'. Did you mean: 'endswith'?
a.endswith("e")
True
a.startswith("c")
True
b="python course"
b.isalnum()
False
b.isalpha()
False
c="anji@123"
c.isalnum()
False
d="anji1234"
c.isalnum()
False
c.isalphanum()
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    c.isalphanum()
AttributeError: 'str' object has no attribute 'isalphanum'. Did you mean: 'isalnum'?
c.isalnum()
False
d.isalnum()
True
#strips
#lstrip
#rstrip
a="   anji     "
a.strip()
'anji'
a.lstrip()
'anji     '
a.rstrip()
'   anji'
#split
a="python course"
a.split()
['python', 'course']
a="java python c c++"
a.split()
['java', 'python', 'c', 'c++']
b="iam learning python"
b.split()
['iam', 'learning', 'python']
#join
a="python","java","c","c++"
"".join(a)
'pythonjavacc++'
a="python","java","c","c++"
" ".join(a)
'python java c c++'
#concatenation
a="code"
b="gnan"
print(a+b)
codegnan
a="python
SyntaxError: unterminated string literal (detected at line 1)
a="python"
b="course"
print(a+" "+b)
python course
fname="polu"
lname="anjaneya prasad"
print(fname+" "+lname)
polu anjaneya prasad
print((fname+" "+lanem).title())
Traceback (most recent call last):
  File "<pyshell#104>", line 1, in <module>
    print((fname+" "+lanem).title())
NameError: name 'lanem' is not defined
print((fname+" "+lname).title())
Polu Anjaneya Prasad

#formatting
a=3
b=6
print(a+b)
9
print("the sum is",a+b)
the sum is 9
name=anji
Traceback (most recent call last):
  File "<pyshell#112>", line 1, in <module>
    name=anji
NameError: name 'anji' is not defined
name="anji"
print("the name is",anji)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    print("the name is",anji)
NameError: name 'anji' is not defined
print("the name is",name)
the name is anji
city="vijaywada"
print("the city is",city)
the city is vijaywada

#format method
a="motu"
b="patlu"
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello {}hello {}".format(a,b))
hello motuhello patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu


#fstring
a=sita
Traceback (most recent call last):
  File "<pyshell#129>", line 1, in <module>
    a=sita
NameError: name 'sita' is not defined
a="sita"
b="ram"
print(f"hello {a}{b}")
hello sitaram
print(f"hello {a} {b}")
hello sita ram
print(f"hello {a} hello {b}")
hello sita hello ram

 

#list
a=[3,4.5,"python",2+3j,True,False]
print(a)
[3, 4.5, 'python', (2+3j), True, False]
type(a)
<class 'list'>
b=9
type(b)
<class 'int'>
#append()
a=["python","java","c","C++"]
a.append(["ml","ai"])


#extend
a=["html","css")
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
a=["html","css"]
a.extend(["python","java"])
a
['html', 'css', 'python', 'java']


a=["apple","banana","grapes","mango"]
a.index("grapes")
2
a.copy()
['apple', 'banana', 'grapes', 'mango']
a.clear()
b=[]a.copy()
SyntaxError: invalid syntax



#pop
a=["hi","hello","you","are"]
a.pop()
'are'
a
['hi', 'hello', 'you']
a.pop.(3)
SyntaxError: invalid syntax
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#168>", line 1, in <module>
    a.pop(3)
IndexError: pop index out of range
>>> a.pop(2)
'you'
>>> #sort
>>> a=["java","python","ml","ai"]
>>> a.sort()
>>> a
['ai', 'java', 'ml', 'python']
>>> b=[9,8,6,44,6,0]
>>> b.sort()
>>> b
[0, 6, 6, 8, 9, 44]
>>> #reverse
>>> a=["red","white","black"]
>>> a.reverse()
>>> a
['black', 'white', 'red']
>>> a=[1,3,4,5,6,7]
>>> a.reverse()
>>> a
[7, 6, 5, 4, 3, 1]
>>> #remove
>>> a=["java","python","ai"]
>>> a.remove("ai")
>>> a
['java', 'python']
>>> #it will not work in pop for direct string - in pop we need to give index no
>>> 
>>> #lenght and count
>>> a=["mango","banana","grape"]
>>> len(a)
3
>>> b="mango"
>>> len(b)
5
>>> c=["mango"]
>>> c.count
<built-in method count of list object at 0x000002379B03A500>
