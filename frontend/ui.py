"""
UI console : centralise toutes les interactions utilisateur.
L'objectif est de pouvoir remplacer ce fichier par une UI web ou mobile
sans toucher aux services backend.

Chaque fonction fait UNE action précise pour faciliter la maintenance.
"""

import random


def afficher_menu():
    """
    Affiche le menu principal et retourne le choix utilisateur.
    Si vous ajoutez une option, mettez à jour aussi UI.executer_menu().
    """
    print("\n===== Randomizer de films =====")
    print("1. Tirer un film par genre")
    print("2. Rechercher par nom")
    print("3. Rechercher par durée")
    print("4. Mode vote (plusieurs personnes)")
    print("5. Quitter")
    return input("Sélection : ").strip()


def afficher_genres(genres):
    """
    Affiche la liste numérotée des genres disponibles.
    Utilisé dans plusieurs contextes (menu principal, sélection vote).
    """
    print("\n📽️  Genres disponibles :")
    for index, genre in enumerate(genres, 1):
        print(f"  {index}. {genre}")
    print("  0. Tous les genres")


def demander_genre(genres):
    """
    Demande à l'utilisateur de choisir un genre.
    Accepte : numéro, nom exact, ou "tous".
    Retourne None si "tous" ou si aucun genre valide.
    """
    if not genres:
        return None

    afficher_genres(genres)
    print("\n💡 Tapez un numéro, un nom ou 'tous'.")

    choix = input("\nVotre choix : ").strip()

    try:
        index = int(choix) - 1
        if 0 <= index < len(genres):
            return genres[index]
        if index == -1:
            return None
    except ValueError:
        pass

    if choix.lower() == "tous":
        return None

    if choix in genres:
        return choix

    print("❌ Genre invalide. Utilisation de tous les films.")
    return None


def afficher_liste_films_complete(films, titre):
    """
    Affiche TOUS les films d'une liste (utilisé pour l'affichage par genre).
    Différent de afficher_propositions qui limite à quelques films.
    """
    print(f"\n{titre}")
    print(f"Total : {len(films)} film(s)\n")
    for index, film in enumerate(films, 1):
        presentation = f"  {index}. {film.get('nom')} ({film.get('genre')})"
        duree = film.get("duree")
        if isinstance(duree, int):
            presentation += f" - {duree} min"
        print(presentation)


def afficher_propositions(propositions, titre):
    """
    Affiche une liste limitée de films (pour sélection rapide).
    Utilisé quand on propose un sous-ensemble aléatoire.
    """
    print(f"\n{titre}")
    for index, film in enumerate(propositions, 1):
        presentation = f"  {index}. {film.get('nom')} ({film.get('genre')})"
        duree = film.get("duree")
        if isinstance(duree, int):
            presentation += f" - {duree} min"
        print(presentation)
    print("  0. Surprise aléatoire / Terminer")


def choisir_un_film(propositions, titre):
    """
    Permet de choisir UN film dans une liste.
    Retourne le film choisi ou None si "surprise" ou choix invalide.
    """
    if not propositions:
        return None
    afficher_propositions(propositions, titre)
    choix = input("\nVotre sélection : ").strip()
    if choix.lower() == "surprise":
        return None
    try:
        index = int(choix)
        if index == 0:
            return None
        if 1 <= index <= len(propositions):
            return propositions[index - 1]
    except ValueError:
        pass
    print("Choix invalide.")
    return None


def choisir_plusieurs_films(propositions, titre):
    """
    Permet de choisir PLUSIEURS films dans une liste.
    L'utilisateur peut entrer plusieurs numéros séparés par des virgules.
    Retourne une liste de films (peut être vide).
    """
    if not propositions:
        return []
    
    afficher_propositions(propositions, titre)
    print("\n💡 Entrez un ou plusieurs numéros séparés par des virgules (ex: 1,3,5)")
    print("   Ou 0 pour terminer sans choisir")
    
    choix = input("\nVos sélections : ").strip()
    
    if choix == "0" or not choix:
        return []
    
    films_choisis = []
    try:
        indices = [int(x.strip()) for x in choix.split(",")]
        for index in indices:
            if 1 <= index <= len(propositions):
                film = propositions[index - 1]
                if film not in films_choisis:
                    films_choisis.append(film)
            elif index == 0:
                return []
    except ValueError:
        print("Format invalide. Utilisez des numéros séparés par des virgules.")
        return []
    
    return films_choisis


def afficher_film(film):
    """
    Affiche les détails d'un film de manière formatée.
    Utilisé pour afficher le résultat final d'une sélection.
    """
    if film is None:
        print("\n❌ Aucun film trouvé.")
        return

    print("\n" + "=" * 50)
    print("🎬 FILM SÉLECTIONNÉ")
    print("=" * 50)
    print(f"📌 Nom    : {film.get('nom', 'Inconnu')}")
    print(f"🎭 Genre  : {film.get('genre', 'Non spécifié')}")
    duree = film.get("duree")
    if isinstance(duree, int):
        print(f"⏱️ Durée  : {duree} min")
    print("=" * 50)


def demander_recherche_nom():
    """
    Demande un mot-clé pour rechercher dans les titres.
    Retourne la chaîne saisie (peut être vide).
    """
    return input("\nMot-clé du titre : ").strip()


def saisir_entier_optionnel(message):
    """
    Demande un entier positif ou une chaîne vide.
    Retourne l'entier ou None si vide (pour indiquer "pas de borne").
    Boucle jusqu'à obtenir une valeur valide.
    """
    while True:
        valeur = input(message).strip()
        if not valeur:
            return None
        try:
            entier = int(valeur)
            if entier <= 0:
                print("Entrez une valeur positive.")
                continue
            return entier
        except ValueError:
            print("Valeur invalide.")


def demander_filtre_duree():
    """
    Demande une durée minimale et maximale (optionnelles).
    Retourne (min, max) avec None si non renseigné.
    Inverse automatiquement si min > max.
    """
    print("\n⏱️ Filtrer par durée (laisser vide pour ignorer)")
    minimum = saisir_entier_optionnel("Durée minimale (minutes) : ")
    maximum = saisir_entier_optionnel("Durée maximale (minutes) : ")
    if minimum and maximum and minimum > maximum:
        minimum, maximum = maximum, minimum
    if minimum is None and maximum is None:
        print("Aucun filtre saisi.")
    return minimum, maximum


def demander_nombre_personnes():
    """
    Demande le nombre de personnes qui vont voter.
    Minimum 2 personnes requis.
    Retourne l'entier saisi (valide).
    """
    while True:
        valeur = input("\nNombre de personnes : ").strip()
        try:
            nombre = int(valeur)
            if nombre < 2:
                print("Il faut au moins 2 personnes pour voter.")
                continue
            return nombre
        except ValueError:
            print("Valeur invalide.")


def demander_nom_personne(numero):
    """
    Demande le nom d'une personne.
    Si vide, retourne un nom par défaut "Personne X".
    """
    nom = input(f"\nNom de la personne {numero} : ").strip()
    if not nom:
        return f"Personne {numero}"
    return nom


def afficher_menu_selection_vote():
    """
    Menu pour choisir comment sélectionner des films dans le mode vote.
    Chaque personne peut choisir son mode de sélection.
    """
    print("\n📋 Comment voulez-vous choisir vos films ?")
    print("1. Par genre")
    print("2. Par nom (recherche)")
    print("3. Par durée")
    print("4. Sélection rapide (10 films aléatoires)")
    return input("Votre choix : ").strip()


def proposer_films_aleatoires(films, limite=10):
    """
    Retourne un sous-ensemble aléatoire de films.
    Si la liste est plus petite que la limite, retourne tout.
    Utilisé pour la sélection rapide dans le vote.
    """
    if len(films) <= limite:
        return films
    return random.sample(films, limite)


def selectionner_films_par_genre(film_service):
    """
    Permet de sélectionner des films en choisissant d'abord un genre.
    Affiche TOUS les films du genre choisi.
    Retourne une liste de films (peut être vide).
    """
    genres = film_service.obtenir_genres()
    genre_choisi = demander_genre(genres)
    films_filtres = film_service.filtrer_par_genre(genre_choisi)
    
    if not films_filtres:
        print("\n❌ Aucun film trouvé pour ce genre.")
        return []
    
    afficher_liste_films_complete(films_filtres, f"📽️ Films du genre '{genre_choisi or 'Tous'}':")
    return choisir_plusieurs_films(films_filtres, "✨ Choisissez un ou plusieurs films :")


def selectionner_films_par_nom(film_service):
    """
    Permet de sélectionner des films en recherchant par nom.
    Affiche tous les résultats de la recherche.
    Retourne une liste de films (peut être vide).
    """
    mot_cle = demander_recherche_nom()
    if not mot_cle:
        print("Recherche vide.")
        return []
    
    resultats = film_service.rechercher_par_nom(mot_cle)
    if not resultats:
        print("\n❌ Aucun film ne correspond.")
        return []
    
    afficher_liste_films_complete(resultats, f"🔎 Résultats pour '{mot_cle}':")
    return choisir_plusieurs_films(resultats, "✨ Choisissez un ou plusieurs films :")


def selectionner_films_par_duree(film_service):
    """
    Permet de sélectionner des films en filtrant par durée.
    Affiche tous les résultats du filtre.
    Retourne une liste de films (peut être vide).
    """
    minimum, maximum = demander_filtre_duree()
    if minimum is None and maximum is None:
        return []
    
    resultats = film_service.filtrer_par_duree(minimum, maximum)
    if not resultats:
        print("\n❌ Aucun film ne correspond à cette durée.")
        return []
    
    afficher_liste_films_complete(resultats, "⏱️ Films correspondant à la durée :")
    return choisir_plusieurs_films(resultats, "✨ Choisissez un ou plusieurs films :")


def selectionner_films_aleatoires(film_service):
    """
    Propose une sélection rapide de 10 films aléatoires.
    Utilisé pour un choix rapide sans filtres.
    Retourne une liste de films (peut être vide).
    """
    tous_films = film_service.obtenir_tous_films()
    propositions = proposer_films_aleatoires(tous_films, limite=10)
    return choisir_plusieurs_films(propositions, "✨ Sélection rapide (10 films aléatoires) :")


def gerer_selection_vote_personne(nom_personne, film_service):
    """
    Orchestre la sélection de films pour une personne dans le mode vote.
    Affiche le menu de sélection, puis appelle la fonction appropriée.
    Retourne une liste de films choisis par cette personne.
    """
    print(f"\n🎬 {nom_personne}, choisissez vos films :")
    choix_mode = afficher_menu_selection_vote()
    
    if choix_mode == "1":
        return selectionner_films_par_genre(film_service)
    elif choix_mode == "2":
        return selectionner_films_par_nom(film_service)
    elif choix_mode == "3":
        return selectionner_films_par_duree(film_service)
    elif choix_mode == "4":
        return selectionner_films_aleatoires(film_service)
    else:
        print("Choix invalide. Sélection rapide par défaut.")
        return selectionner_films_aleatoires(film_service)


def afficher_resultats_vote(statistiques, film_gagnant):
    """
    Affiche les résultats du vote : statistiques et film gagnant.
    Les statistiques sont triées par nombre de votes décroissant.
    """
    print("\n" + "=" * 50)
    print("📊 RÉSULTATS DU VOTE")
    print("=" * 50)
    print("\nVotes reçus :")
    for film, votes in sorted(statistiques.items(), key=lambda x: x[1], reverse=True):
        print(f"  {film} : {votes} vote(s)")
    print("\n" + "=" * 50)
    print("🏆 FILM SÉLECTIONNÉ")
    print("=" * 50)
    if film_gagnant:
        print(f"📌 Nom    : {film_gagnant.get('nom', 'Inconnu')}")
        print(f"🎭 Genre  : {film_gagnant.get('genre', 'Non spécifié')}")
        duree = film_gagnant.get("duree")
        if isinstance(duree, int):
            print(f"⏱️ Durée  : {duree} min")
    print("=" * 50)


class UI:
    """
    Coordonne les interactions utilisateur sans connaître les détails du backend.
    
    Responsabilités :
    - film_service : accès aux données (films, genres, filtres)
    - vote_service : coordination des votes (ajout, calcul résultat)
    
    Pour ajouter une nouvelle fonctionnalité :
    1. Créer une méthode gerer_xxx() dans cette classe
    2. L'appeler dans executer_menu()
    3. Mettre à jour afficher_menu() si besoin
    """

    def __init__(self, film_service, vote_service):
        self.film_service = film_service
        self.vote_service = vote_service

    def gerer_selection_par_genre(self):
        """
        Mode 1 : Sélection d'un film par genre.
        Affiche TOUS les films du genre choisi (pas seulement 10).
        """
        genre_choisi = demander_genre(self.film_service.obtenir_genres())
        films_filtres = self.film_service.filtrer_par_genre(genre_choisi)
        if not films_filtres:
            print("\n❌ Aucun film trouvé.")
            return
        
        afficher_liste_films_complete(films_filtres, f"📽️ Films du genre '{genre_choisi or 'Tous'}':")
        film = choisir_un_film(films_filtres, "✨ Choisissez un film :")
        if film is None:
            film = random.choice(films_filtres)
        afficher_film(film)

    def gerer_recherche_par_nom(self):
        """
        Mode 2 : Recherche d'un film par nom.
        Affiche tous les résultats de la recherche.
        """
        mot_cle = demander_recherche_nom()
        if not mot_cle:
            print("Recherche vide.")
            return
        resultats = self.film_service.rechercher_par_nom(mot_cle)
        if not resultats:
            print("\n❌ Aucun film ne correspond.")
            return
        afficher_liste_films_complete(resultats, f"🔎 Résultats pour '{mot_cle}':")
        film = choisir_un_film(resultats, "✨ Choisissez un film :")
        if film is None:
            film = random.choice(resultats)
        afficher_film(film)

    def gerer_recherche_par_duree(self):
        """
        Mode 3 : Recherche d'un film par durée.
        Affiche tous les résultats du filtre.
        """
        minimum, maximum = demander_filtre_duree()
        if minimum is None and maximum is None:
            return
        resultats = self.film_service.filtrer_par_duree(minimum, maximum)
        if not resultats:
            print("\n❌ Aucun film ne correspond à cette durée.")
            return
        afficher_liste_films_complete(resultats, "⏱️ Films correspondant à la durée :")
        film = choisir_un_film(resultats, "✨ Choisissez un film :")
        if film is None:
            film = random.choice(resultats)
        afficher_film(film)

    def gerer_mode_vote(self):
        """
        Mode 4 : Vote multi-utilisateurs.
        
        Chaque personne peut :
        - Choisir son mode de sélection (genre/nom/durée/aléatoire)
        - Sélectionner UN ou PLUSIEURS films
        - Les films choisis sont comptabilisés comme votes
        
        L'algorithme sélectionne le film avec le plus de votes.
        """
        nombre_personnes = demander_nombre_personnes()
        self.vote_service.reinitialiser()
        
        for i in range(1, nombre_personnes + 1):
            nom_personne = demander_nom_personne(i)
            films_choisis = gerer_selection_vote_personne(nom_personne, self.film_service)
            
            if films_choisis:
                for film in films_choisis:
                    self.vote_service.ajouter_vote(film)
                print(f"✅ {nom_personne} a choisi {len(films_choisis)} film(s).")
            else:
                print(f"⚠️ {nom_personne} n'a pas choisi de film.")

        film_gagnant = self.vote_service.obtenir_resultat()
        statistiques = self.vote_service.obtenir_statistiques()
        afficher_resultats_vote(statistiques, film_gagnant)

    def executer_menu(self):
        """
        Boucle principale : tant que l'utilisateur ne choisit pas "Quitter",
        on reste dans l'application.
        
        Pour ajouter une nouvelle option :
        1. Créer une méthode gerer_xxx() dans cette classe
        2. Ajouter un print dans afficher_menu()
        3. Ajouter un elif choix == "X" ici
        """
        while True:
            choix = afficher_menu()
            if choix == "1":
                self.gerer_selection_par_genre()
            elif choix == "2":
                self.gerer_recherche_par_nom()
            elif choix == "3":
                self.gerer_recherche_par_duree()
            elif choix == "4":
                self.gerer_mode_vote()
            elif choix == "5":
                print("À bientôt 🎞️")
                break
            else:
                print("Choix invalide.")
