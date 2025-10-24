# def cesar(message, decalage):
#     resultat = ""
#     for char in message:
#         if char.isalpha():
#             # Détecter si c'est une majuscule ou une minuscule
#             base = ord('A') if char.isupper() else ord('a')
#             # Calculer la position relative dans l'alphabet (0-25)
#             pos = ord(char) - base
#             # Appliquer le décalage avec gestion du dépassement
#             pos_decale = (pos + decalage) % 26
#             # Convertir en caractère final
#             resultat += chr(base + pos_decale)
#         else:
#             # On garde les caractères non alphabétiques inchangés
#             resultat += char
#     return resultat

# # Exemple d'utilisation
# message = "Jules César, général et stratège romain."
# decalage = 3
# print(cesar(message, decalage))

def cesar_simple(message, decalage):
    resultat = ""
    for char in message:
        if 'a' <= char <= 'z':
            pos = ord(char) - ord('a')
            pos_decale = (pos + decalage) % 26
            resultat += chr(ord('a') + pos_decale)
        else:
            resultat += char
    return resultat

# Exemple
message = "jules césar, général et stratège romain."
decalage = 3
print(cesar_simple(message, decalage))