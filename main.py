# Projet GestionTaches - Etudiante A + Etudiant B

taches = []

def afficher_taches():
    if not taches:
        print("Aucune tâche pour le moment.")
    else:
        for i, t in enumerate(taches, 1):
            statut = "✅ Terminée" if t["terminee"] else "⏳ En cours"
            print(f"{i}. {t['titre']} - {t['description']} [{statut}]")

def ajouter_tache():
    titre = input("Titre de la tâche: ")
    description = input("Description: ")
    taches.append({"titre": titre, "description": description, "terminee": False})
    print("Tâche ajoutée !")

def rechercher_tache():
    mot = input("Rechercher: ")
    trouve = False
    for t in taches:
        if mot.lower() in t["titre"].lower():
            print(f"- {t['titre']} : {t['description']}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")

# --- PARTIE ETUDIANT B : A AJOUTER ---

def modifier_tache():
    afficher_taches()
    if not taches:
        return
    try:
        num = int(input("Numéro de la tâche à modifier: ")) - 1
        if 0 <= num < len(taches):
            taches[num]["titre"] = input("Nouveau titre: ")
            taches[num]["description"] = input("Nouvelle description: ")
            print("Tâche modifiée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Entre un nombre valide.")

def supprimer_tache():
    afficher_taches()
    if not taches:
        return
    try:
        num = int(input("Numéro de la tâche à supprimer: ")) - 1
        if 0 <= num < len(taches):
            taches.pop(num)
            print("Tâche supprimée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Entre un nombre valide.")

def marquer_terminee():
    afficher_taches()
    if not taches:
        return
    try:
        num = int(input("Numéro de la tâche terminée: ")) - 1
        if 0 <= num < len(taches):
            taches[num]["terminee"] = True
            print("Tâche marquée comme terminée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Entre un nombre valide.")

# --- MENU PRINCIPAL ---

while True:
    print("\n--- GESTION DES TACHES ---")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("7. Quitter")

    choix = input("Choix: ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        marquer_terminee()
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")