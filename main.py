import json
import os

FICHIER = "taches.json"
taches = []


def charger():
    """Recharge les tâches depuis le fichier JSON s'il existe."""
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as f:
            taches.extend(json.load(f))
        print(f"{len(taches)} tâche(s) chargée(s) depuis {FICHIER}.")


def sauvegarder():
    """Enregistre les tâches dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(taches, f, ensure_ascii=False, indent=2)
    print(f"Tâches enregistrées dans {FICHIER}.")


def ajouter():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append({"titre": titre, "terminee": False})
        print("Tâche ajoutée avec succès.")


def afficher():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i in range(len(taches)):
            if taches[i]["terminee"]:
                etat = "Terminée"
            else:
                etat = "À faire"
            print(f"{i + 1}. {taches[i]['titre']} [{etat}]")


def rechercher():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i]["titre"].lower():
            print(f"{i + 1}. {taches[i]['titre']}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")


def choisir_numero():
    """Demande un numéro de tâche et renvoie son indice dans la liste, ou -1."""
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
        return -1
    afficher()
    saisie = input("Numéro de la tâche : ").strip()
    if not saisie.isdigit():
        print("Erreur : veuillez saisir un numéro valide.")
        return -1
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print(f"Erreur : la tâche n°{numero} n'existe pas.")
        return -1
    return numero - 1


def modifier():
    indice = choisir_numero()
    if indice != -1:
        nouveau = input("Nouveau titre : ").strip()
        if nouveau == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches[indice]["titre"] = nouveau
            print("Tâche modifiée avec succès.")


def supprimer():
    indice = choisir_numero()
    if indice != -1:
        titre = taches[indice]["titre"]
        reponse = input(f"Supprimer « {titre} » ? (o/n) : ").strip().lower()
        if reponse == "o":
            taches.pop(indice)
            print("Tâche supprimée.")
        else:
            print("Suppression annulée.")


def terminer():
    indice = choisir_numero()
    if indice != -1:
        if taches[indice]["terminee"]:
            print("Cette tâche est déjà terminée.")
        else:
            taches[indice]["terminee"] = True
            print("Tâche marquée comme terminée.")


charger()
choix = ""
while choix != "0":
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche   2. Afficher   3. Rechercher")
    print("4. Modifier   5. Supprimer   6. Marquer comme terminée   0. Quitter")
    choix = input("Votre choix : ")
    if choix == "1":
        ajouter()
    elif choix == "2":
        afficher()
    elif choix == "3":
        rechercher()
    elif choix == "4":
        modifier()
    elif choix == "5":
        supprimer()
    elif choix == "6":
        terminer()
    elif choix == "0":
        sauvegarder()
        print("Au revoir !")
    else:
        print("Choix invalide, veuillez réessayer.")
