brik = "#"
n = input("quel est votre chiffre:")
def my_truc(n,brik):
    print("|",brik, * n,"|")
    print("|",brik,* n-1, "|")

while n != 0:
    print(my_truc(n,brik))



#print(my_truc(10,brik))