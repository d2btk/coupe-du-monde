import random

# Les 48 equipes qualifiees pour la Coupe du Monde 2026
equipes = [
    "Mexique", "Coree du Sud", "Tchequie", "Afrique du Sud",
    "Suisse", "Canada", "Qatar", "Bosnie-Herzegovine",
    "Bresil", "Maroc", "Ecosse", "Haiti",
    "Etats-Unis", "Turquie", "Australie", "Paraguay",
    "Allemagne", "Equateur", "Cote d'Ivoire", "Curacao",
    "Pays-Bas", "Japon", "Suede", "Tunisie",
    "Belgique", "Iran", "Egypte", "Nouvelle-Zelande",
    "Espagne", "Uruguay", "Arabie Saoudite", "Cap-Vert",
    "France", "Senegal", "Norvege", "Irak",
    "Argentine", "Autriche", "Algerie", "Jordanie",
    "Portugal", "Colombie", "RD Congo", "Ouzbekistan",
    "Angleterre", "Croatie", "Panama", "Ghana"
]

# Nombre de coupes du monde gagnees par equipe (a modifier librement)
coupes_gagnees = {
    "Mexique": 0, "Coree du Sud": 0, "Tchequie": 0, "Afrique du Sud": 0,
    "Suisse": 0, "Canada": 0, "Qatar": 0, "Bosnie-Herzegovine": 0,
    "Bresil": 5, "Maroc": 0, "Ecosse": 0, "Haiti": 0,
    "Etats-Unis": 0, "Turquie": 0, "Australie": 0, "Paraguay": 0,
    "Allemagne": 4, "Equateur": 0, "Cote d'Ivoire": 0, "Curacao": 0,
    "Pays-Bas": 0, "Japon": 0, "Suede": 0, "Tunisie": 0,
    "Belgique": 0, "Iran": 0, "Egypte": 0, "Nouvelle-Zelande": 0,
    "Espagne": 1, "Uruguay": 2, "Arabie Saoudite": 0, "Cap-Vert": 0,
    "France": 2, "Senegal": 0, "Norvege": 0, "Irak": 0,
    "Argentine": 3, "Autriche": 0, "Algerie": 0, "Jordanie": 0,
    "Portugal": 0, "Colombie": 0, "RD Congo": 0, "Ouzbekistan": 0,
    "Angleterre": 1, "Croatie": 0, "Panama": 0, "Ghana": 0
}

# Code drapeau (flagcdn) pour chaque equipe
drapeaux = {
    "Mexique": "mx", "Coree du Sud": "kr", "Tchequie": "cz", "Afrique du Sud": "za",
    "Suisse": "ch", "Canada": "ca", "Qatar": "qa", "Bosnie-Herzegovine": "ba",
    "Bresil": "br", "Maroc": "ma", "Ecosse": "gb-sct", "Haiti": "ht",
    "Etats-Unis": "us", "Turquie": "tr", "Australie": "au", "Paraguay": "py",
    "Allemagne": "de", "Equateur": "ec", "Cote d'Ivoire": "ci", "Curacao": "cw",
    "Pays-Bas": "nl", "Japon": "jp", "Suede": "se", "Tunisie": "tn",
    "Belgique": "be", "Iran": "ir", "Egypte": "eg", "Nouvelle-Zelande": "nz",
    "Espagne": "es", "Uruguay": "uy", "Arabie Saoudite": "sa", "Cap-Vert": "cv",
    "France": "fr", "Senegal": "sn", "Norvege": "no", "Irak": "iq",
    "Argentine": "ar", "Autriche": "at", "Algerie": "dz", "Jordanie": "jo",
    "Portugal": "pt", "Colombie": "co", "RD Congo": "cd", "Ouzbekistan": "uz",
    "Angleterre": "gb-eng", "Croatie": "hr", "Panama": "pa", "Ghana": "gh"
}


def tirer_deux_equipes():
    return random.sample(equipes, 2)


def simuler_match(equipe1, equipe2):
    score1 = random.randint(0, 5)
    score2 = random.randint(0, 5)
    return score1, score2


def afficher_resultat(equipe1, equipe2, score1, score2):
    print(f"{equipe1} {score1} - {score2} {equipe2}")

    if score1 > score2:
        gagnant = equipe1
    elif score2 > score1:
        gagnant = equipe2
    else:
        gagnant = None

    if gagnant:
        print(f"Vainqueur : {gagnant} !")
    else:
        print("Match nul !")


def ajouter_equipe():
    nom = input("Nom de l'equipe a ajouter : ")
    titres = int(input("Nombre de titres : "))
    equipes.append(nom)
    coupes_gagnees[nom] = titres


def afficher_palmares():
    print("\nPalmares (nombre de coupes gagnees) :")
    for equipe, total in coupes_gagnees.items():
        print(f"- {equipe} : {total}")


def simuler_tournoi():
    print("\nSimulation du tournoi :")

    equipes_en_lice = equipes.copy()
    random.shuffle(equipes_en_lice)
    numero_tour = 1

    while len(equipes_en_lice) > 1:
        qualifies = []
        print(f"\nTour {numero_tour} ({len(equipes_en_lice)} equipes) :")

        i = 0
        while i < len(equipes_en_lice):
            if i + 1 == len(equipes_en_lice):
                # nombre impair d'equipes : la derniere passe directement
                print(f"{equipes_en_lice[i]} qualifie directement (pas d'adversaire)")
                qualifies.append(equipes_en_lice[i])
                i += 1
                continue

            equipe1 = equipes_en_lice[i]
            equipe2 = equipes_en_lice[i + 1]
            score1, score2 = simuler_match(equipe1, equipe2)

            if score1 > score2:
                gagnant_match = equipe1
            elif score2 > score1:
                gagnant_match = equipe2
            else:
                gagnant_match = equipe1

            print(f"{equipe1} {score1} - {score2} {equipe2}  ->  {gagnant_match}")
            qualifies.append(gagnant_match)
            i += 2

        equipes_en_lice = qualifies
        numero_tour += 1

    gagnant = equipes_en_lice[0]
    coupes_gagnees[gagnant] = coupes_gagnees.get(gagnant, 0) + 1

    print("\ngagnant du tournoi : " + gagnant)
    return gagnant


if __name__ == "__main__":
    print("Match du jour de la Coupe du Monde !\n")

    simuler_tournoi()