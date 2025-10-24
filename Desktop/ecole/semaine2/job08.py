L = [8, 24, 27, 48, 2, 16, 9, 7, 84, 91]
long = len(L)
somp = 0
for i in range(long):
    if L[i] %2 == 0:
        somp = somp + L[i]
        print("somme des valeurs pair est de:", somp)

