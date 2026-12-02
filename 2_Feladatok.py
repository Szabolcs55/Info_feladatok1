#1 feladat
print("1 Feladat")
a = int(input())
b = int(input())
S = 0
if a%2==0 and a>0:
    S=S+a
if b%2==0 and b>0:
    S=S+b
print(S)

#2 feladat
print("2 Feladat")
x = int(input())
y = int(input())
z = int(input())
S = 1
if x%2 == 0 or x%3 == 0:
    S = S*x
if y%2 == 0 or y%3 == 0:
    S = S*y
if z%2 == 0 or z%3 == 0:
    S = S*z
print(S)