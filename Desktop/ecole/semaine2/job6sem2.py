# ages = [10, 12, 14, 20, 13, 29]
# fred = ['idris','anton','bob']
# panel = []
# youngest = min(ages)
# oldest = max(ages)
# total = sum(ages)
# slice = fred[:2]
# copy_dla_liste = fred[:]
# print(youngest, oldest,sum(ages))
# print(total)
# print(slice)
# panel.append('marseille')
# panel.append('milano')
# panel.append('brescia')
# panel.append('madrid')
# print(panel)#liste de base 
# panel.insert(0,'fret')
# panel.insert(4 ,'barcelona')#pousse la valeur pour prendre sa place 
# print(panel)#liste de zguegue
# del panel[-2] #enleve le2eme element enpartant de lafin
# panel.remove('fret')#enleve un element par sa valeur
# print(panel)#liste de base car on a enlever les zggerie
# dernier_metro = panel.pop()#fait pop le dernier element de la liste
# print(dernier_metro)#imprime le dernier element de la liste 
# premier_metro = panel.pop(0)#pop l'element 0 de la liste 
# print(premier_metro)#imprime le metro 0..marseille dans la liste
# nombre_de_graffeur = len(fred)#donne la longueur de la liste 
# print("on a", str(nombre_de_graffeur), "graffeur")#systemboy
# for graffeur in fred:#pour n(une valeur) dans la liste 
#     print("yo", graffeur, "!")
# print("c'est des kingz")

# print("mais lui c'etait le king:")
# le_boss = fred[:2]#ca prend pas la 2eme?
# for le_boss in fred:
#     print(le_boss, "sah un crack")

# fred.insert(0,'zola')
# print(fred)#liste de zgg
# del fred[-1]#enleve la valeur -1 ici bob, a la fin
# del fred[0]#enleve la valeur 0 ici zola
# print(fred)#liste sans les zgg 
# #definir un tuple
# les_dimensions =(800,600)
# for dimension in les_dimensions:
#     print(dimension)#boucle dans le tupple les dimension

# print("_______________________")
# les_dimensions =(1200,300)#ecrire un tuple sur\apres un tuple 
# for dimension in les_dimensions:
#     print(dimension)#nouvelles dimensions 

# first_name = 'albert'
# last_name = 'einstein'
# full_name = first_name+" "+last_name#concatener
# print(full_name)
# carrés = []
# for x in range(1, 11):
#     carrés.append(x**2)#faire liste avec  une boucle en mettant chaque valeur au carre
# print(carrés)
# for x in range(1,11):#boucle de 1 a 11 
#     print(x+1)#qui affiche valeur +1 = juska 11
# blaze = input("quel est ton age?:")
# print("ta",blaze,"ans!")
# score = input("ta combien de metro?:")
# print("ouah",score,"tu peux mieux faire lol")

# print("___________________")
# print("dictionnaire")
# bekso ={'style':'hardd','force':'10'}#un simple dictionnaire 
# print("whens style is",bekso["style"])#acceder a une valeur
# bekso['nombre de systeme']=input("how many systems u got?:") 
# #bekso['nombre de serrage']= print(input("combien de fois tu t'es fais serrer?:"))
# bekso["nombre de serrage"]= input("how many times did u get nicked?:")
# print("bekso il a",bekso["nombre de systeme"],"system")
# print("when got nicked", bekso["nombre de serrage"],"times haha")
# fav_number ={'eric':17,'ramzy':10}#un dictio
# for name, number in fav_number.items():#prendre les clef/valeurs par paire 
#     print(name + 'loves'+ str(number))#boucler a traver les clef etvaleur par paire
# for name in fav_number.keys():
#     print(name + 'loves a number')#boucler a traver les clef
# for number in fav_number.values():
#     print(str(number) + 'est un favori')#boucler a traver les valeur seulement

# n = 18
# age = input("t'a quel age?")
# age = int(age)
# if age < n:
#     print("tu peux pas voter")
# elif age > n:
#     print("va voter!!")
# else:
#      input("en vrai")
#      age = int(age)
#      if age < n:
#         print("tu peux pas voter ")
#      elif age > n:
#         print("t'attend quoi?")
# valeur_courante = 1
# while valeur_courante <= 5:#boucle simple pour aller de 1 a 5
#     print(valeur_courante)
#     valeur_courante += 1
# def acceuil_mze():#une simple fonction
#     """salut."""
#     print("hello!")

# acceuil_mze()
# def acceuil_mze(blaze):#ajouter un argument
#     """salut."""
#     print("hello", blaze,"!")
# acceuil_mze('jessie')

# def faire_une_pizza(supplement ='bacon'):#mettre des valeurs par defaut
#     """faire une pizza simple"""
#     print("prend une pizza au:", supplement)
# faire_une_pizza()
# faire_une_pizza('peperoni')#rajouter une valeur 

# def ajout_nombre(x, y):#defini une fonction d'addition
#     return x + y#defini le calcul
# somme = ajout_nombre(2, 5)#resumer la fonction avec les chiffres 
# print(somme)

# a=4
# b=7
# c=1
# d=9
# for i in [1, 98, 36, 5, 33, 42, 77, 48, 70, 31]:
#     a=b
#     b=c
#     c=d
#     d=i
# print(a)
def my_n(n):
    p=1
    for k in range(1, n+1):
        p = k
        return p 
my_n(3)

a = [1,2,3]
b = ['3']
c =7*a
print(c)
