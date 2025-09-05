from random import randrange
import time

# Initialisation de la cagnotte du joueur
argent = 1000

print("Bienvenue au ZCasino - Jeu de la roulette")
print("-----------------------------------------")

# Boucle principale du jeu
while argent > 0:
    print(f"Vous disposez de {argent} $")
    
    # Demande du numéro sur lequel miser
    while True:
        try:
            mise_numero = int(input("Sur quel numéro misez-vous ? (0-49) "))
            if 0 <= mise_numero <= 49:
                break
            else:
                print("Le numéro saisi n'est pas dans l'intervalle 0-49.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")
    
    # Demande du montant de la mise
    while True:
        try:
            mise_money = int(input("Combien d'argent voulez-vous miser ? "))
            if 0 < mise_money <= argent:
                break
            else:
                print("Vous n'avez pas assez d'argent ou la mise est invalide.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")
    
    # Affichage de la mise
    print(f"Vous avez misé {mise_money} $ sur le numéro {mise_numero}")
    
    # Lancement de la roulette
    print("La roulette tourne...")
    time.sleep(2)
    num_roulette = randrange(50)
    print(f"La roulette tombe sur le numéro : {num_roulette}")
    
    # Vérification des gains
    if mise_numero == num_roulette:
        gain = mise_money * 3
        argent += gain
        print(f"Gagné ! Vous avez gagné {gain} $")
    elif (mise_numero % 2 == 0 and num_roulette % 2 == 0) or (mise_numero % 2 != 0 and num_roulette % 2 != 0):
        gain = int(mise_money * 0.5)
        argent += gain
        print(f"Le numéro misé ({mise_numero}) et le numéro gagnant ({num_roulette}) sont de la même couleur, vous gagnez la moitié de votre mise ({gain} $)")
    else:
        argent -= mise_money
        print("Perdu ! Vous avez perdu votre mise.")
    
    # Affichage du solde
    print(f"Vous disposez maintenant de {argent} $")
    
    # Demande de continuer ou de quitter
    choix = input("Voulez-vous continuer ? (O/N) ").strip().upper()
    if choix != 'O':
        break

print("Au revoir ! Merci d'avoir joué au ZCasino.")   