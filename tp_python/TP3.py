#exercice 1
#1)
def absolue(a):
    if a<0:
        a=a*(-1)
    else:
        a=a
    return(a)

#2)
def fact(n):
    b=1
    for i in range(1,n+1):
       b=b*i
    return(b)

#3)
def puissance(x,y):
    z=x**y
    return(z)


#Exercice 2
#1)
def max2(c,d):
    if c<d:
        return(d)
    else:
        return(c)

#2)
def max3(e,f,g):
    if max2(e,f)<g:
        return(g)
    else:
        return(max2(e,f))

#3)
def max_liste(L):
    h=-169854985245
    for i in range(len(L)):
        h=max2(h,L[i])
    return(h)

#exercice3
#1)

   



#exercice4
#1)
from random import randint
def nombre_au_hasard():
    return randint(1,1000)

#2)
def juste_prix():
    n=0
    x=nombre_au_hasard()
    while x!=n:
        n=int(input('entrez une valeur'))
        if x<n:
            print('le chiffre est plus petit')
        elif x>n:
            print('le chiffre est plus grand')
        else:
            print('bravo vous avez trouvé, le chiffre était  {}', n)
    o=int(input('voulez vous rejouer? Taper 1 si oui taper 2 si non.'))
    if o==1:
        juste_prix()
    elif o==2:
        print('A une prochaine fois.')


#exercice5
#1)
def carres(n):
    L=[]
    for i in range(n):
        i=i*i
        L.append(i)
    print(L)

#2)
def non_div_3(n):
    return [i for i in range(n) if i%3!=0]
print(non_div_3(100))