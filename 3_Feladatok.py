#1
print("1 Feladat")
a = int(input())
b = int(input())
S=0
if a%3 == 0:
    S=S+a
if b%3 == 0:
    S=S+b
print(S)

#2
print("2 Feladat")
c = int(input())
d = int(input())
e = int(input())
P=0
if c%5 == 0:
    P=P
else:
    P=P+c
if d%5 == 0:
      P=P
else:
    P=P+d
if e%5 == 0:
  P=P
else:
    P=P+e
print(P)

#3
print("3 Feladat")
x = int(input())
y = int(input())
z = int(input())
v = int(input())
O=0
if x%2 == 0 and x>5:
    O=O+x
if y%2 == 0 and y>5:
    O=O+y
if z%2 == 0 and z>5:
    O=O+z
if v%2 == 0 and v>5:
    O=O+v
print(O)

#4
print("4 Feladat")
f = int(input())
g = int(input())
h = int(input())
L=1
if f%2 != 0 and f%7 != 0:
    L=L*f
if g%2 != 0 and g%7 != 0:
    L=L*g
if h%2 != 0 and h%7 != 0:
    L=L*h
print(L)

#5
print("5 Feladat")
A = int(input())
B = int(input())
C = int(input())
N=0
if A%4 == 0 and A<10:
    N=N+A
if B%4 == 0 and B<10:
    N=N+B
if C%4 == 0 and C<10:
    N=N+C
print(N)

#6
print("6 Feladat")
D = int(input())
E = int(input())
F = int(input())
G = int(input())
J=0
if D%3 == 0 or D%5 == 0:
    J=J+1
if E%3 == 0 or E%5 == 0:
    J=J+1
if F%3 == 0 or F%5 == 0:
    J=J+1
if G%3 == 0 or G%5 == 0:
    J=J+1
print(J, "darab 3mal vagy 5tel oszthato szam van")

#7
print("7 Feladat")
num1 = int(input())
num2 = int(input())
num3 = int(input())
Sum = 1
if num1%2 == 0 and 100>num1>9:
    Sum = Sum * num1
if num2%2 == 0 and 100>num2>9:
    Sum = Sum * num2
if num3%2 == 0 and 100>num3>9:
    Sum = Sum * num3
print(Sum)

#8
print("8 Feladat")
num4 = int(input())
num5 = int(input())
num6 = int(input())
num7 = int(input())
K=0
if num4%2 == 0 and num4%3 == 0:
    K=K+num4
if num5%2 == 0 and num5%3 == 0:
    K=K+num5
if num6%2 == 0 and num6%3 == 0:
    K=K+num6
if num7%2 == 0 and num7%3 == 0:
    K=K+num7
print(K)