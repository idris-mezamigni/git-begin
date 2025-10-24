def moyenne(note1,note2,note3):
    if note1 and note2 and note3 in range(15,20):
        print("tres bon eleve!!")
    elif note1 and note2 and note3 in range(11,14):
        print("bon eleve")
    elif note1 and note2 and note3 in range(7,11):
        print("eleve moyen")
    elif note1 and note2 and note3 in range(0,7):
        print("eleve devant faire des efforts")
    
moyenne(1,5,1)
      