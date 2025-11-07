#EXERCICE 2
#1)
somme_liste=0
L=[0,-1,3,5,9,11,2,1]
N=len(L)
for i in range(N):
    somme_liste+=L[i]
print(somme_liste)


#2)
maximum_liste=0
for i in range(N):
    a=L[i]
    if a>maximum_liste:
        maximum_liste=a
print(maximum_liste)


#3)
maximum_liste=0
indice_max=0
for i in range(N):
    a=L[i]
    if a>maximum_liste:
        maximum_liste=a
        indice_max=i
print(maximum_liste)
print(indice_max)


#4)
for i in range (0,N-1):
    if L[i]<L[i+1]:
        liste_croissante=True
    else:
        liste_croissante=False
    print(liste_croissante)


#EXERCICE 3
#1)

L123=[]
for i in range (100):
    L123.append(0)
print(L123)

#2)

L2=[]
for i in range(100):
    L2.append(i)
print(L2)

#3)

L3=[]
for i in range(100):
    L3.append(i)
    L3.append(i)
    L3.append(i)
print(L3)

#4)

L4=[]
L12=[]
L13=[]
for i in range(100):
    L12.append(i)
for i in range(99):
    L13.append(i)
L13.reverse()
L4=L12+L13
print(L4)
print(len(L4))

#5)

L5=[2**x for x in range(20)]
print(L5)

#6)

L6=[x for x in range(100) if (x%3==0 or x%5==0) and x%15!=0]
print(L6)

#EXERCICE 4
   
#1)
a=0
b=0
for i in range (N):
    if L[i]==0 :
        a+=1
    if L[i]==1:
        b+=1
print("le nombre de zeros est :", a)
print("le nombre de uns est :", b)

#2)

i=0
while i in L:
    i+=1
print(i)

# exercice 5
def crible_eratosthene(n):
    if n<2:
        return[]
    L=[True]*n
    L[0]=False
    L[1]=False
    for i in range (2,n-1):
        if L[i]:
            for multiple in range(i*i,n,i):
                L[multiple]=False
    return[i for i , is_prime in enumerate(L) if is_prime]

prime_1000 = crible_eratosthene(10**3)
print(f"nombre de nombre premier inferieur a 10**3:{len(prime_1000)}")
print(prime_1000)

prime_1000000 = crible_eratosthene(10**6)
print(f"nombre de nombre premier inferieur a 10**6:{len(prime_1000000)}")
print(prime_1000000)

# exercice 6

#1)

m=1
L=[1,2,3,4,5,6,7,8,9,10]
for i in range (len(L)):
    m=m*L[i]
print(m)

#2)
N=50
fraction=1
denominateur=0
import math as math
denoms=[]
for i in range(N):
    denominateur=math.sqrt(2+denominateur)
    denoms.append(denominateur)

print(denoms)
numerateur=2**N

