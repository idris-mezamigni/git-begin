

def my_rug(n):
        coté = "+"
        for i in range(n+1): coté +="-"
        coté +="+"
        print(coté)
        for i in range(n+1): 
                tapis = ""
                for j in range(n-i): tapis+="#"
                tapis += " "
                for j in range(i): tapis+="#"
                print("|" + tapis + "|")
        print(coté)

my_rug(10)


       
              

              
my_rug
# def tapisserie(n): 
#     # Le bord 
#     bord="+" 
#     for i in range(n+1): bord +="-" 
#     bord+="+" 
  
#     # La boucle d'affichage 
#     print(bord) 
#     for i in range(n+1): 
#         tapis="" 
#         for j in range(n-i): tapis+="#" 
#         tapis+=" " 
#         for j in range(i): tapis+="#" 
#         print("|" + tapis + "|") 
#     # for 
#     print(bord) 
# # tapisserie() 
  
# tapisserie(10)