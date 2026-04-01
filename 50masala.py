# 1
name = input("Ism: ")
print("Salom,", name)

# 2
a = int(input())
b = int(input())
print(a + b)

# 3
n = int(input())
print("Juft" if n % 2 == 0 else "Toq")

# 4
a, b, c = map(int, input().split())
print(max(a, b, c))

# 5
for i in range(1, 101):
    print(i)

# 6
n = int(input())
print(sum(range(1, n+1)))

# 7
n = int(input())
f = 1
for i in range(1, n+1):
    f *= i
print(f)

# 8
n = int(input())
print(n**2)

# 9
s = input()
print(len(s))

# 10
s = input()
print(sum(1 for c in s if c in "aeiou"))

# 11
n = int(input())
print("Musbat" if n > 0 else "Manfiy")

# 12
a, b = 5, 10
a, b = b, a

# 13
n = input()
print(n[::-1])

# 14
for i in range(2, 51, 2):
    print(i)

# 15
n = int(input())
for i in range(1, n+1):
    if n % i == 0:
        print(i)

        # 16
lst = [1, 5, 3]
print(max(lst))

# 17
print(min(lst))

# 18
print(sum(lst))

# 19
print(lst[::-1])

# 20
s = input()
print(s[::-1])

# 21
s = input()
print("Ha" if s == s[::-1] else "Yo‘q")

# 22
a, b = 0, 1
for _ in range(10):
    print(a)
    a, b = b, a+b

# 23
a = [1,2]
b = [3,4]
print(a + b)

# 24
lst = [1,1,2,3]
print(list(set(lst)))

# 25
from collections import Counter
s = input()
print(Counter(s).most_common(1))

# 26
n = int(input())
print(all(n%i for i in range(2,n)))

# 27
for n in range(2,101):
    if all(n%i for i in range(2,n)):
        print(n)

# 28
s = input()
print(len(s.split()))

# 29
lst = [1,2,3,4]
print([x for x in lst if x%2==0])

# 30
d = {'a':1,'b':2}
print(sum(d.values()))

# 31
s = input()
print(s.lower())

# 32
a = input()
b = input()
print(sorted(a)==sorted(b))

# 33 (oddiy sort)
lst = [3,1,2]
for i in range(len(lst)):
    for j in range(i+1,len(lst)):
        if lst[i]>lst[j]:
            lst[i],lst[j]=lst[j],lst[i]
print(lst)

# 34
lst = [1,5,3,4]
lst.sort()
print(lst[-2])

# 35
s = input()
print(s.title())


# 36 Bubble sort
lst = [5,3,1]
for i in range(len(lst)):
    for j in range(len(lst)-1):
        if lst[j] > lst[j+1]:
            lst[j], lst[j+1] = lst[j+1], lst[j]
print(lst)

# 37 Binary search
def binary_search(arr, x):
    l, r = 0, len(arr)-1
    while l <= r:
        m = (l+r)//2
        if arr[m] == x:
            return m
        elif arr[m] < x:
            l = m+1
        else:
            r = m-1
    return -1

# 38 Fayl o‘qish
with open("file.txt") as f:
    print(len(f.read().split()))

# 39 Faylga yozish
with open("file.txt","w") as f:
    f.write("Hello")

# 40 Parol tekshirish
p = input()
print(len(p)>=8 and any(c.isdigit() for c in p))

# 41 O‘yin
import random
n = random.randint(1,10)
g = int(input())
print("Topdingiz!" if g==n else "Xato")

# 42 Kalkulyator
a,b = int(input()), int(input())
op = input()
if op=='+': print(a+b)
elif op=='-': print(a-b)

# 43 Class
class Talaba:
    def __init__(self,name):
        self.name = name

# 44 Bank
class Bank:
    def __init__(self):
        self.balance=0
    def deposit(self,x):
        self.balance+=x
    def withdraw(self,x):
        self.balance-=x

# 45 API (misol)
import requests
print(requests.get("https://api.github.com").status_code)

# 46 JSON
import json
data = '{"a":1}'
print(json.loads(data))

# 47 CSV
import csv
with open("file.csv") as f:
    for row in csv.reader(f):
        print(row)

# 48 Chatbot
s = input()
if "salom" in s:
    print("Salom!")

# 49 GUI
from tkinter import *
root = Tk()
Label(root, text="Hello").pack()
root.mainloop()

# 50 To-Do (oddiy)
tasks = []
tasks.append(input("Task: "))
print(tasks)