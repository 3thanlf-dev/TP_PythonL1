
#Exercice1
#1)
def occurences(L):
    dico={}
    for i in L:
        dico[i]=dico.get(i,0)+1
    return dico


#Exercice2
#1)
def sans_doublon(L):
    D=occurences(L)
    return list(D.keys())



#2)


def doublons(L):
    M=[]
    D=occurences(L)
    V=list(D.values())
    C=sans_doublon(L)  
    for i in range(len(V)):
        if V[i]>1:
            M.append(C[i])
    return M


#3)

def majoritaire(L):
    x=-14654585421
    C=sans_doublon(L)
    D=occurences(L)
    y=list(D.values())
    for i in range(len(y)):
        if x<y[i]:
            x=y[i]
            z=C[i]
    return(z)


#exercice3

def syracuse(un):
    L=[un]
    while un!=1:
        if un%2==0:
            un=un//2
        else:
            un=3*un+1
        L.append(un)
    print ("nombre d'iterations ! ",len(L)-1)
    return L


def trouver_nombre_max_temps_vol(max_n):
    max_vol = 0
    nombre_max = 0
    for i in range(1, max_n + 1):
        vol = len(syracuse(i)) - 1  # Nombre d'itérations
        if vol > max_vol:
            max_vol = vol
            nombre_max = i
    print(f'Le nombre avec le plus grand temps de vol est {nombre_max} avec {max_vol} itérations.')

#exercice 4

def recherche_motif(m,s):
    lm=len(m)
    ls=len(s)
    for i in range(ls-lm+1):
        if s[i:i+lm]==m:
            return True
    return False






