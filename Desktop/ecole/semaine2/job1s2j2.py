def Affichage_Rectangle(width, height, tirer ="-", trait = "|"):
    for i in range(height):
        if i == 0 or i == height -1:
          print(tirer * width)
        else :
           print(trait +  " "  * (width -2) + trait)
    
Affichage_Rectangle(9,9)

