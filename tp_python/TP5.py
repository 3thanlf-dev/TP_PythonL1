#EXERCICE1

def terme(a,n):
    un=a
    for i in range(0,n):
        un=un+3*un-2*i+4
    return un



def termev2(a, n):
    if n == 0:
        return a
    else:
        return 4 * termev2(a, n-1) - 2 * (n-1) + 4


#EXERCICE2

def indice_min(L):
    z=0
    x=2148521458632145863214586324562456
    for i in range(len(L)):
        if x>L[i]:
            z=i
            x=L[i]
    return(z)


def tri_rec(L):
    if len(L)<=1:
        return L
    return L[indice_min(L):indice_min(L)+1] + tri_rec(L[:indice_min(L)]+L[indice_min(L)+1:])


#exercice3

def sdc(n):
    i=str(n)
    if(len(i)<=1):
        return n
    return int(i[0])+sdc(int(i[1:]))


import matplotlib.pyplot as plt
import numpy as np
from math import *
def sinus():
    # Définition de l'intervalle [0, 2π]
    x = np.linspace(0, 2 * np.pi, 100000)  # 100 points entre 0 et 2π
    y = np.sin(x)  # Calcul des valeurs du sinus

    # Création du graphique
    plt.plot(x, y, label="sin(x)", color='b')

    # Ajout de titres et labels
    plt.title("Représentation de la fonction sinus sur [0, 2π]")
    plt.xlabel("x")
    plt.ylabel("sin(x)")
    plt.axhline(0, color='black', linewidth=0.5)  # Axe horizontal
    plt.axvline(0, color='black', linewidth=0.5)  # Axe vertical
    plt.grid(True, linestyle='--', linewidth=0.5)

    # Affichage de la légende
    plt.legend()

    # Affichage du graphique
    plt.show()

def cercle(x,y,r):
    plt.axis('equal') #permet de tracer dans un repere orthonorme (par defaut le repere est orthogonal)
    if r<=0:
        print("le rayon doit etre superieur a 0")
        return 
    t = np.linspace(0, 2 * np.pi, 1000000)
    plt.plot(x +r*np.cos(t), y +r*np.sin(t))

def fig1(n):
    rayon=1
    x=0
    y=0
    cercle(x,y,rayon)
    while(n!=0):
        rayon=rayon/2
        x=x+rayon+rayon*2
        cercle(x,y,rayon)
        n=n-1
        
    plt.show()
    
def fig456(n):
    plt.axis('equal')
    rayon=1
    x=0
    y=0
    cercle(x,y,rayon)
    while(n!=0):
        x=x+rayon+rayon*2
        cercle(x,y,rayon)
        n=n-1
        y=y+rayon+rayon*2
        cercle(x,y,rayon)
        n=n-1
    plt.show()

def fig2(n,t):
    plt.axis('equal')
    y=0
    col=n
    rayon=2
    for i in range(t):
        x=i*rayon
        while(n>0):
            cercle(x,y,rayon)
            x=x+rayon*2
            n=n-1
        y=y+rayon*2-rayon/4
        n=col-1-i
    plt.show()

def tapis_sierpinski(n):
    plt.axis('equal')
    
    def aux(x, y, c, n):
        c2 = c / 3
        plt.fill([x + c2, x + c2, x + 2 * c2, x + 2 * c2],
                 [y + c2, y + 2 * c2, y + 2 * c2, y + c2], "k")
        
        if n > 0:
            for dx in range(3):
                for dy in range(3):
                    if dx != 1 or dy != 1:
                        aux(x + dx * c2, y + dy * c2, c2, n - 1)
    
    aux(0, 0, 1, n)
    plt.show()
def triangle_sierpinski(n):
    plt.axis('equal')
    
    def aux(A, B, C, n):
        if n == 0:
            return
        else:
            AB = (A + B) / 2
            AC = (A + C) / 2
            BC = (B + C) / 2
            
            plt.fill([AB[0], AC[0], BC[0]], [AB[1], AC[1], BC[1]], "k")
            
            aux(A, AB, AC, n - 1)
            aux(AB, B, BC, n - 1)
            aux(AC, BC, C, n - 1)
    
    aux(np.array([0, 0]), np.array([1, 0]), np.array([0.5, 3**0.5 / 2]), n)
    plt.show()
    
    
    
def flocon(k):
    fig, ax = plt.subplots()   #sous graphique
    ax.set_aspect('equal')
    ax.axis('off')
    
    #sommets
    p1 = [0, 0]
    p2 = [0.5, np.sqrt(3)/2]
    p3 = [1, 0]
    
    #coté du flocon
    cotés(ax, p1, p2, k)
    cotés(ax, p2, p3, k)
    cotés(ax, p3, p1, k)
    
    plt.show()

def cotés(ax, p1, p2, k):
    if k == 0:
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], 'b')
    else:
        p1 = np.array(p1)
        p2 = np.array(p2)
        
        z = (p2 - p1) / 3
        pA = p1 + z
        pB = p2 - z
        
        #sommet du triangle
        angle = np.pi / 3
        sommet_du_triangle = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        pC = pA + np.dot(sommet_du_triangle, z)
        
        cotés(ax, p1, pA, k - 1)
        cotés(ax, pA, pC, k - 1)
        cotés(ax, pC, pB, k - 1)
        cotés(ax, pB, p2, k - 1)




flocon(4)