taches = []

def ajouter_tache():
    titre = input("Titre de la tâche : ")
    description = input("Description : ")
    tache = {"titre": titre, "description": description, "terminee": False}
    taches.append(tache)
    print("Tâche ajoutée !")

def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche.")
    else:
        for i, t in enumerate(taches):
            statut = "Terminée" if t["terminee"] else "En cours"
            print(f"{i+1}. {t['titre']} - {t['description']} - {statut}")

def rechercher_tache():
    mot = input("Mot à rechercher : ")
    trouve = False
    for t in taches:
        if mot.lower() in t["titre"].lower():
            print(f"{t['titre']} - {t['description']}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")

while True:
    print("\n--- MENU ---")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Quitter")
    choix = input("Choisis : ")

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")