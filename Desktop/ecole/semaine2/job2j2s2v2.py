#def Affichage_Triangle_Creux(height, char="/"):
#    for i in range(1, height + 1):
#        if i == 1:  # Première ligne : 1 caractère
#            print(char)
#        elif i == height:  # Dernière ligne : plein de caractères
#            print(char * height)
#        else:
            # Ligne du milieu : un caractère, puis des espaces, puis un caractère
#            print(char + " " * (i - 2) + char)

#print(Affichage_Triangle_Creux(10))

def my_triangle(height, pier="|"):
    for i in range(1,height + 1 ):
        if i == 1: 
            print(pier)
        elif i == height: 
            print(pier * height)
        else:
            print(pier + " " * (i - 2) + pier)

print(my_triangle(9))


def my_triangle(taille,coté):
    brik = "/\"
    trait = "_"
    for i in range(1,taille + 1):
        if i == 
           