

from math import m

#EXERCICE_3
a=m.sqrt(1+m.sqrt(1+m.sqrt(1+m.sqrt(1))))-(1-m.sqrt(5))/2
print(a>0)

b=(m.sqrt(3))/2-m.exp(1)/m.pi
print(b>0)

ra=2
rb=4
x_a,y_a=1,1.5
x_a0,y_a0=0,0
x_b,y_b=5,2
x_b0,y_b0=1,3
dista=m.sqrt((x_a-x_a0)**2+(y_a-y_a0)**2)
distb=m.sqrt((x_b-x_b0)**2+(y_b-y_b0)**2)
#print(dista>ra)
#print(distb>rb)
if dista<ra:
    print("A est a l'interieur du cercle")
else:
    print("a est a l'exterieur du cercle")

if distb<rb:
    print("B est a l'interieur du cercle")
else:
    print("B est a l'exterieur du cercle")

#EXERCICE_5
s=0
for n in range(1,10000):
    s=s+(1/n**2)
print(s)
print((m.pi)**2/6)


s2=0
for n in range(100000):
    s2=s2+((-1)**n)/(n+1)
print(s2)
print(m.log(2))


s3=0
for n in range(100000):
    s3=s3+(-1)**n/(2*n+1)
print(s3)
print(m.pi/4)

s4=0
for n in range(100000):
    s4=s4+1/((4*n+1)*(4*n+3))
print(s4)
print(m.pi/8)