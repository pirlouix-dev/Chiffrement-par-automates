import matplotlib.pyplot as plt
import numpy as np
import sys
import itertools

""" Paramètres """
AFFICHER_GRILLE = False
DESACTIVER_AVERTISSEMENT = True
QUATRE_COULEURS = False
DIMENSION = (30, 30)
ENCODAGE_MINUSCULE = False
RETIRER_CONTOUR = False
DEMO_COULEUR = False

""" Variables globales """
PLOT = [(255, 255, 255), (0, 0, 0), (237, 27, 36), (241, 100, 33), (253, 223, 20), (6, 160, 77), (33, 64, 155), (128, 63, 153), (128, 128, 128)]
ETATS = [i for i in range(len(PLOT))]
VOISINAGEV = [(0, -1), (0, 0), (0, 1)]
VOISINAGEH = [(-1, 0), (0, 0), (1, 0)]
COUNT = len(PLOT)
DIMLIGNE = DIMENSION[0] * DIMENSION[1]

if QUATRE_COULEURS:
    PLOT = PLOT[:5:]
    COUNT = 5
if DESACTIVER_AVERTISSEMENT:
    plt.rcParams.update({'figure.max_open_warning': 0})
if ENCODAGE_MINUSCULE == True:
     def NumEnChar(Num):
            return chr((Num-97)%26+97)
else:
     def NumEnChar(Num):
            return chr((Num-33)%94+33)
if AFFICHER_GRILLE and RETIRER_CONTOUR:
            print("ERREUR :\nImpossible d'afficher la grille : le contour est caché")
            sys.exit(0)
            
""" Création de l'automate """

def NouvelAutomate(Dim, Func, VoisType):  
    Espace = [ETATS[0] for i in range(Dim[0] * Dim[1])]
    if VoisType == 0:
        Voisinage = VOISINAGEV
    else:
        Voisinage = VOISINAGEH
    return {"Etats":ETATS, "Espace":Espace, "Func":Func, "Voisinage":Voisinage, "Dim":Dim}

def Reshape(List, Dim):
    DimX, DimY = Dim
    NewList = []
    for i in range(DimX):
        Line = []
        for j in range(DimY):
            Line.append(List[j + DimY * i])
        NewList.append(Line)
    return NewList

def EtatsEnPlot(Etats, Dim):
    Plot = Reshape(Etats, Dim)
    for i, Line in enumerate(Plot):
        for j, _ in enumerate(Line):
            Plot[i][j] = PLOT[Plot[i][j]]
    return Plot

def AfficherAutomate(Automate):
    DimX, DimY = Automate["Dim"]
    Plot = EtatsEnPlot(Automate["Espace"], (DimX, DimY))

    plt.figure()
    ax = plt.gca()
    plt.tick_params(which='both', left=False, bottom=False, labelleft = False, labelbottom=False,)
    if AFFICHER_GRILLE:
        plt.grid(linewidth=2)
    if RETIRER_CONTOUR:
        plt.axis('off')
    ax.set_xticks(np.arange(-.5, 10, 1))
    ax.set_yticks(np.arange(-.5, 10, 1))
    plt.imshow(Plot, interpolation='nearest')
    
""" Évolution de l'automate """
    
def EtatSuivant(Automate, Espace, Cellule):
    Func = Automate["Func"]
    Voisinage = Automate["Voisinage"]
    DimX, DimY = Automate["Dim"]
    MaxID = DimX * DimY - 1
    
    ListeVoisin = []
    for Vx, Vy in Voisinage:
        ID = Cellule + Vx + DimY * Vy
        if ID < 0 or ID > MaxID:
            ListeVoisin.append(0)
        else:
            ListeVoisin.append(Espace[ID])
    
    return Func(ListeVoisin)

def GenSuivante1D(Automate, Espace):
    DimX, DimY = Automate["Dim"]
    NvEspace = Espace.copy()
    
    for i in range(DimX * DimY - 1):
        Etat = EtatSuivant(Automate, Espace, i)
        NvEspace[i] = Etat
        
    return NvEspace

def GenSuivante2D(Automate):
    Automate1 = Automate["Automate1"]
    Automate2 = Automate["Automate2"]
    Espace1 = Automate["Espace"]
    Espace2 = GenSuivante1D(Automate1, Espace1)
    Espace3 = GenSuivante1D(Automate2, Espace2)
    return Espace3

def Composition(Automate1, Automate2):
    Espace = Automate1["Espace"]
    Dim = Automate1["Dim"]
    return {"Espace":Espace, "Automate1":Automate1, "Automate2":Automate2, "Dim":Dim}
    
""" Encodage du texte """

def ConversionBase(Num, Base):
    Resultat = []
    while Num != 0:
        Resultat.append(Num%Base)
        Num = Num // Base
    return Resultat

def CompleteEspace(Espace):
    return Espace + [0] * (DIMLIGNE - len(Espace) + 1)

def TexteEnEspace(Texte):
    Ords = [ord(a) for a in Texte]
    Vals = []
    for Char in Ords:
        for Num in ConversionBase(Char, COUNT - 2):
            Vals.append(Num + 1)
        Vals.append(0)
    return CompleteEspace(Vals)

def EspaceEnTexte(Espace):
    Message = ""
    SpaceChar = 0
    Base = COUNT - 2
    Nombre = 0
    Puissance = 0
    DernierEspace = False
    for i in Espace:
        if i == SpaceChar:
            if DernierEspace == True:
                continue
            Message += NumEnChar(Nombre)
            Nombre = 0
            Puissance = (-1)
            DernierEspace = True
        else:
            Nombre += (i - 1) * (Base ** Puissance)
            DernierEspace = False
            
        Puissance += 1
    Message += NumEnChar(Nombre)
    return Message

""" Exemple d'utilisation """

def AutomateArbitraire(Dim, Espace):
    A = NouvelAutomate(Dim, lambda x: 0, 0)
    B = NouvelAutomate(DIMENSION, lambda x: 0, 1)
    C = Composition(A,B)
    C["Espace"] = Espace
    AfficherAutomate(C)
    
if DEMO_COULEUR:
    AutomateArbitraire((1,9), [0,1,2,3,4,5,6,7,8])
    sys.exit(0)
    
def TrouverMemeHash(Automate, LongueurMax, NombreGen, TypeCaractere):
    Maj = [chr(i) for i in range(65, 91)]
    Min = [chr(i) for i in range(97, 123)]
    Speciaux = ["!", "#", "$", "%", "@"]
    Caracteres = [Maj, Min, Speciaux, Maj + Min + Speciaux][TypeCaractere]
    ListeHash = []
    CompteurUnique = 0
    CompteurNonUnique = 0
    
    for Longueur in range(1, LongueurMax + 1):
        Produit = [Caracteres] * Longueur
        for Combinaison in itertools.product(*Produit):
            Automate["Espace"] = TexteEnEspace(''.join(Combinaison))   
            print("En train de faire évoluer pour " + ''.join(Combinaison))
            for Gen in range(NombreGen):
                Automate["Espace"] = GenSuivante2D(Automate)
            if not Automate["Espace"] in ListeHash:
                ListeHash.append(Automate["Espace"])
                CompteurUnique += 1
            else:
                CompteurNonUnique += 1

    print("Ratio de mdp non unique : ", CompteurNonUnique/(CompteurNonUnique+CompteurUnique))
    
# STAT pour 3 lettres / 5 itérations
# - 38.5% de non unique pour 4 couleurs / grille 3x3 / Majuscules
# - 28.5% de non unique pour 5 couleurs / grille 3x3 / Majuscules
# - 0.6% de non unique pour 4 couleurs / grille 3x4 / Majuscules
# - 66.6% de non unique pour 4 couleurs / grille 3x3 / Tous caractères
# - 0.0% de non unique pour 5 couleurs / grille 4x4 / Tous caractères / 50 itérations


A = NouvelAutomate(DIMENSION, lambda x: (x[0] + x[1] + x[2])%COUNT, 0)
B = NouvelAutomate(DIMENSION, lambda x: (x[0] + x[1] + x[2])%COUNT, 1)
C = Composition(A,B)


C["Espace"] = TexteEnEspace("TIPE")

MAX = 100

MAX = MAX if MAX <= 200 else 200
for i in range(MAX):
    print("Mot de passe chiffré : " + EspaceEnTexte(C["Espace"]))
    AfficherAutomate(C)
    C["Espace"] = GenSuivante2D(C)
    print(str(i+1) + "/" + str(MAX))
