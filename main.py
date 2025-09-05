import random

# Simulation d'une roulette française : 0 (vert), 1-36 (rouges et noirs alternés)
roulette = ["green"]
roulette.extend("red" for i in range(1, 37, 2))
roulette.extend("black" for i in range(2, 37, 2))

def tirage_roulette():
    """Retourne la couleur et le numéro sortant."""
    num = random.randint(0, 36)
    if num == 0:
        return 0, "green"
    elif num % 2 == 1:
        return num, "red"
    else:
        return num, "black"

def jouer_roulette_francaise(budget_initial=1000, mise_chances_simples=50, tours_max=100):
    """Simule une session de roulette française avec règle du Partage (sans En Prison)."""
    budget = budget_initial
    tours = 0

    while tours < tours_max and budget >= mise_chances_simples:
        # Mise sur une chance simple, par exemple "rouge"
        budget -= mise_chances_simples
        numero, couleur = tirage_roulette()
        tours += 1

        if numero == 0:
            # Règle du Partage : récupération de la moitié de la mise
            remboursement = mise_chances_simples / 2
            budget += remboursement
            print(f"Tour {tours}: Zéro sort. Demi-mise remboursée. Budget: {budget}")
        elif couleur == "red":
            # Gain pour une mise gagnante sur rouge
            budget += mise_chances_simples * 2  # mise + gain égal à la mise
            print(f"Tour {tours}: Rouge gagne ! Budget: {budget}")
        else:
            # Perte totale si noir sort (et non zéro)
            print(f"Tour {tours}: Noir sort. Perte. Budget: {budget}")

    print(f"Session terminée après {tours} tours. Budget final: {budget}")
    return budget

# Exécution de la simulation
jouer_roulette_francaise()   
