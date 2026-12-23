# predefined import modules 
import calendar
import keyword

print(calendar.month(2026,11))
# print(M)
print(keyword.kwlist)

'''
   November 2026
Mo Tu We Th Fr Sa Su 
                   1
 2  3  4  5  6  7  8
 9 10 11 12 13 14 15
16 17 18 19 20 21 22
23 24 25 26 27 28 29
30

['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']
'''
import time
s = time.time()
print("seconds",s)
print(
time.localtime(s))

# gmtime fnc(s)
print(time.gmtime(s),"gmtime()")

# ctime funciton (s)
print(time.ctime(s))

# strf time fnc
# a = day
print(time.strftime("%a"),"short day name")

# A FULL DAY NAME
print(time.strftime("%A"),'full day name')

# d for date
print(time.strftime("%d"),'date')

# y for year yy for two digit and Y for year 
print(time.strftime("%y"),"two digit year")

print(time.strftime("%Y"),"four digit year")


# strtime
x = time.strftime("%d" " " "%m" "%y" "%H" "%M" "%S") 
print(x," ")


# IMPORT MODULE 
import math
print(math.factorial(2),"factorial function of maths")

print(math.floor(2.9),"floor")#floor niche vala integer return 

print(math.ceil(3.2),"ceiling")

print(math.lcm(4,8),"lcm")

print(math.gcd(4,8),"hcf")
`