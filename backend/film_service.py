"""
FilmService : accès et filtrage des films.
L'objectif est de centraliser toute manipulation de données afin que la UI
ou d'autres services n'accèdent jamais directement au JSON.
"""

import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "films.json"


def charger_films(chemin_fichier):
    """
    Charge le fichier JSON en gérant les erreurs "calmement".
    Retourne toujours une liste (vide si problème) pour simplifier l'appel.
    """
    try:
        with open(chemin_fichier, "r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def extraire_genres(films):
    """
    Produit la liste des genres distincts dès le chargement
    pour éviter de recalculer à chaque accès UI.
    """
    genres = {film.get("genre") for film in films if film.get("genre")}
    return sorted(genres)


def filtrer_films_par_genre(films, genre):
    if genre is None:
        return films
    return [film for film in films if film.get("genre") == genre]


def filtrer_films_par_nom(films, terme):
    texte = terme.lower()
    return [film for film in films if texte in film.get("nom", "").lower()]


def filtrer_films_par_duree(films, minimum, maximum):
    """
    Conserve uniquement les films dont la durée respecte l'intervalle.
    Les bornes None sont interprétées comme "pas de contrainte".
    """
    resultat = []
    for film in films:
        duree = film.get("duree")
        if not isinstance(duree, int):
            continue
        if minimum is not None and duree < minimum:
            continue
        if maximum is not None and duree > maximum:
            continue
        resultat.append(film)
    return resultat


def trouver_film_par_nom(films, nom_exact):
    """
    Permet de retrouver rapidement un film pour l'affichage final
    (utilisé par le VoteService).
    """
    nom_lower = nom_exact.lower().strip()
    for film in films:
        if film.get("nom", "").lower().strip() == nom_lower:
            return film
    return None


class FilmService:
    """
    Service façade : encapsule la liste des films en mémoire.
    Si demain on veut basculer sur une base SQL, seul ce module change.
    """

    def __init__(self, chemin_fichier=None):
        self.chemin_fichier = chemin_fichier or DATA_FILE
        self.films = charger_films(self.chemin_fichier)
        self.genres = extraire_genres(self.films)

    def obtenir_tous_films(self):
        return self.films

    def obtenir_genres(self):
        return self.genres

    def filtrer_par_genre(self, genre):
        return filtrer_films_par_genre(self.films, genre)

    def rechercher_par_nom(self, terme):
        return filtrer_films_par_nom(self.films, terme)

    def filtrer_par_duree(self, minimum, maximum):
        return filtrer_films_par_duree(self.films, minimum, maximum)

    def trouver_film(self, nom_exact):
        return trouver_film_par_nom(self.films, nom_exact)


