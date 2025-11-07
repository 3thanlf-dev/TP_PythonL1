#exercice 3

from math import *

#1)

x=sqrt(1+sqrt(1+sqrt(1+sqrt(1))))-(1-sqrt(5))/2
print(x)


y=(sqrt(3/2)-exp(1)/pi)
print(y)


ra=2
rb=4
x_a,y_a=1,1.5
x_a0,y_a0=0,0
x_b,y_b=5,2
x_b0,y_b0=1,3
dista=sqrt((x_a-x_a0)**2+(y_a-y_a0)**2)
distb=sqrt((x_b-x_b0)**2+(y_b-y_b0)**2)
if dista<ra:
    print("A est a l'interieur du cercle")
else:
    print("a est a l'exterieur du cercle")

if distb<rb:
    print("B est a l'interieur du cercle")
else:
    print("B est a l'exterieur du cercle")




#exercice 4

#1)
u=1/5
N=10**2
for n in range(N):
    u=6*u-1
print(u)

#exercice 5 

z=0
for i in range (1,10000):
    z+=1/i**2

print(z)
print((pi**2)/6)

#3)

t=0
for n in range (10000):
    t+=((-1)**n)/(n+1)

print(t)
print(log(2))

r=0
for n in range (10000):
    r+=((-1)**n)/(2*n+1)

print(r)
print(pi/4)


a=0
for n in range (10000):
    a+=1/((4*n+1)*(4*n+3))
print(a)
print(pi/8)

#exercice 6

def calcul_suite(n_max):
    u = [0] * (n_max + 1)
    u[0] = 2
    u[1] = -4
    for n in range(1, n_max):
        u[n+1] = 111 - (1130 / u[n]) + (3000 / (u[n] * u[n-1]))
    return u

suite = calcul_suite(100)
print("u_100 =", suite[100])


