L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]
prod = 0
for i in range(1,90):
    if L[i] % 3 == 0:
        prod = prod +L[i]
        print(" entier entre de la liste:",prod)
