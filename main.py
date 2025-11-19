"""
Point d'entrée : assemble les services backend et l'interface console.
Idée clé : laisser main.py agnostique des détails métier pour faciliter les
évolutions (ex: future UI web).
"""

from backend import FilmService, VoteService
from frontend import UI


def run():
    """
    Initialise les services partagés et démarre la boucle UI.
    La vérification de la base de films se fait ici pour éviter
    d'afficher un menu vide si la donnée n'est pas disponible.
    """
    film_service = FilmService()
    films = film_service.obtenir_tous_films()

    if not films:
        print("❌ Aucun film disponible. Vérifiez le fichier de données.")
        return

    vote_service = VoteService(film_service)
    ui = UI(film_service, vote_service)
    ui.executer_menu()


if __name__ == "__main__":
    run()
