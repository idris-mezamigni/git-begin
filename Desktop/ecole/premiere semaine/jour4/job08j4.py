def article(type,saison):
    if type == "fruit" and saison == "hiver":
        print("orange, mandarine, kiwi")
    elif type == "fruit" and saison == "été":
        print("poire,fraise,cassis")
    elif type == "legume" and saison == "hiver":
        print("carotte, topinambour, endive")
    elif type == "legume" and saison == "été":
        print("artichaut,aubergine,navet et c'est tout")

article("fruit","été")
    