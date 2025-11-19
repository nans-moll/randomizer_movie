"""
VoteService : agrège les choix des utilisateurs et fournit un résultat.

Le service stocke une liste de votes (chaque vote = un film).
Un utilisateur peut voter plusieurs fois pour le même film ou pour différents films.

Algorithme actuel :
- Compte les votes par film
- Sélectionne le(s) film(s) avec le plus de votes
- En cas d'égalité, tire au hasard parmi les ex aequo

Pour changer l'algorithme (pondération, tours successifs, etc.),
modifier uniquement obtenir_resultat() sans toucher au reste.
"""

import random
from collections import Counter


def compter_votes(choix_utilisateurs):
    """
    Réduit la liste des films choisis en un compteur {nom_film: nb_votes}.
    
    Les entrées None sont ignorées pour ne pas fausser les stats.
    Chaque film dans la liste compte pour 1 vote (même si plusieurs personnes
    ont choisi le même film).
    """
    compteur = Counter()
    for choix in choix_utilisateurs:
        if choix:
            nom_film = choix.get("nom")
            if nom_film:
                compteur[nom_film] += 1
    return compteur


def trouver_films_majoritaires(compteur_votes):
    """
    Retourne la liste des films arrivés ex aequo en tête.
    
    Exemple : si 3 films ont 2 votes chacun et que c'est le maximum,
    retourne ces 3 films pour qu'on puisse en tirer un au hasard.
    """
    if not compteur_votes:
        return []
    max_votes = compteur_votes.most_common(1)[0][1]
    return [nom for nom, votes in compteur_votes.items() if votes == max_votes]


def convertir_noms_en_films(noms_films, films_disponibles):
    """
    Convertit une liste de noms de films en objets films complets.
    
    Permet d'afficher un résultat détaillé (genre, durée) même si seul
    le nom a été stocké dans les votes.
    """
    resultat = []
    noms_lower = {nom.lower(): nom for nom in noms_films}
    for film in films_disponibles:
        nom_film = film.get("nom", "").lower()
        if nom_film in noms_lower:
            resultat.append(film)
    return resultat


class VoteService:
    """
    Service étatful : stocke les votes tant qu'une session est ouverte.
    
    Un reset manuel est fourni pour pouvoir enchaîner plusieurs tours
    de vote sans relancer l'application.
    
    Usage typique :
    1. reinitialiser() - démarre une nouvelle session
    2. ajouter_vote(film) - plusieurs fois pour chaque vote
    3. obtenir_resultat() - calcule le gagnant
    4. obtenir_statistiques() - pour l'affichage détaillé
    """

    def __init__(self, film_service):
        """
        film_service : nécessaire pour récupérer les détails complets
        des films gagnants (genre, durée) à partir de leur nom.
        """
        self.film_service = film_service
        self.votes = []

    def ajouter_vote(self, film):
        """
        Ajoute un vote pour un film.
        
        Peut être appelé plusieurs fois pour le même film
        (chaque appel = 1 vote supplémentaire).
        Les films None sont ignorés.
        """
        if film:
            self.votes.append(film)

    def reinitialiser(self):
        """
        Remet à zéro la liste des votes.
        
        À appeler au début de chaque nouvelle session de vote.
        """
        self.votes = []

    def obtenir_resultat(self):
        """
        Calcule le film gagnant selon l'algorithme de vote.
        
        Algorithme actuel :
        1. Compte les votes par film
        2. Trouve le(s) film(s) avec le plus de votes
        3. Si égalité, tire au hasard parmi les ex aequo
        4. Retourne le film gagnant (objet complet avec genre, durée)
        
        Retourne None si aucun vote n'a été enregistré.
        """
        if not self.votes:
            return None

        compteur = compter_votes(self.votes)
        films_majoritaires = trouver_films_majoritaires(compteur)
        tous_films = self.film_service.obtenir_tous_films()
        films_correspondants = convertir_noms_en_films(films_majoritaires, tous_films)

        if films_correspondants:
            return random.choice(films_correspondants)

        if self.votes:
            return random.choice(self.votes)

        return None

    def obtenir_statistiques(self):
        """
        Retourne un dictionnaire {nom_film: nb_votes} trié par nombre de votes.
        
        Utilisé pour afficher les résultats détaillés du vote.
        Le dictionnaire est déjà trié (most_common()).
        """
        if not self.votes:
            return {}
        compteur = compter_votes(self.votes)
        return dict(compteur.most_common())
