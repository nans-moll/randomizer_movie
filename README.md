# 🎬 Randomizer de Films

Un projet modulaire de randomizer de films avec filtres et système de vote multi-utilisateurs, développé en Python.

## 📋 Description

Ce projet permet de :
- Charger une base de plus de 200 films réels depuis un fichier JSON (nom, genre, durée)
- Filtrer les films par genre avec une sélection interactive
- Rechercher des films par nom (ex: taper `the` affiche tous les titres correspondants)
- Rechercher selon la durée (intervalle min/max en minutes)
- Mode vote : plusieurs personnes choisissent des films et l'algorithme décide du film final
- Tirer un film au hasard ou choisir parmi plusieurs propositions
- Continuer à explorer des films tant que l'utilisateur ne quitte pas le programme

## 🎯 Objectifs pédagogiques

Ce projet démontre :
- **Architecture frontend/backend** : Séparation claire entre l'interface utilisateur et la logique métier
- **Code modulaire** : Chaque fonction a une responsabilité unique
- **Fonctions courtes** : Code lisible et maintenable
- **Séparation des données** : Les films sont stockés dans un fichier JSON séparé
- **Gestion d'erreurs** : Gestion propre des cas d'erreur

## 🛠️ Technologies utilisées

- **Python 3** : Langage principal
- **JSON** : Format de données pour les films
- **Console/Terminal** : Interface utilisateur

## 📁 Structure du projet

```
randomizer_movie/
├── main.py                   # Point d'entrée de l'application
├── backend/                  # Logique métier
│   ├── __init__.py
│   ├── film_service.py       # Gestion des films (chargement, filtrage)
│   └── vote_service.py       # Système de vote et décision
├── frontend/                 # Interface utilisateur
│   ├── __init__.py
│   └── ui.py                 # Affichage, menus, saisies
├── data/
│   └── films.json            # 200+ films réels avec nom/genre/durée
└── README.md
```

## 🚀 Utilisation

1. Assurez-vous d'avoir Python 3 installé
2. Exécutez le programme :
   ```bash
   python main.py
   ```
3. Suivez les instructions à l'écran :
   - Menu interactif : genre, recherche par nom, recherche par durée, mode vote, sortie
   - Filtrage par genre avec propositions multiples
   - Recherche par mot-clé dans les titres
   - Filtre par durée : saisir une durée minimale et/ou maximale en minutes
   - Mode vote : plusieurs personnes choisissent des films, l'algorithme sélectionne le gagnant
   - Possibilité de relancer autant de fois que souhaité

## 📝 Fonctions du projet

### Backend (`backend/`)

**FilmService** (`film_service.py`) :
- `charger_films()` – lecture du JSON
- `extraire_genres()` – collecte des genres uniques
- `filtrer_films_par_genre()` – filtrage par genre
- `filtrer_films_par_nom()` – recherche par mot-clé
- `filtrer_films_par_duree()` – filtrage sur la durée
- `trouver_film_par_nom()` – recherche exacte

**VoteService** (`vote_service.py`) :
- `ajouter_vote()` – ajoute un vote
- `obtenir_resultat()` – calcule le film gagnant (majorité ou aléatoire)
- `obtenir_statistiques()` – retourne les statistiques de vote
- `reinitialiser()` – remet à zéro les votes

### Frontend (`frontend/`)

**UI** (`ui.py`) :
- `afficher_menu()` – menu principal
- `afficher_genres()` – liste des genres
- `demander_genre()` – saisie du genre
- `afficher_propositions()` – affichage des films proposés
- `choisir_dans_propositions()` – sélection dans une liste
- `afficher_film()` – affichage détaillé d'un film
- `demander_recherche_nom()` – saisie du mot-clé
- `demander_filtre_duree()` – saisie min/max
- `demander_nombre_personnes()` – nombre de votants
- `afficher_resultats_vote()` – résultats du vote
- `gerer_selection_par_genre()` – orchestration mode genre
- `gerer_recherche_par_nom()` – orchestration mode recherche
- `gerer_recherche_par_duree()` – orchestration mode durée
- `gerer_mode_vote()` – orchestration mode vote
- `executer_menu()` – boucle principale

## ✨ Fonctionnalités

- ✅ 200+ films réels (pas de films fictifs)
- ✅ Architecture frontend/backend séparée
- ✅ Filtrage par genre avec propositions multiples
- ✅ Recherche instantanée par mot-clé
- ✅ Filtrage par durée (min/max)
- ✅ Mode vote multi-utilisateurs avec algorithme de décision
- ✅ Tirage aléatoire et sélection guidée
- ✅ Boucle interactive tant que l'utilisateur le souhaite
- ✅ Gestion d'erreurs
- ✅ Code modulaire et lisible

## 🗳️ Mode Vote

Le mode vote permet à plusieurs personnes de choisir des films. L'algorithme :
1. Collecte les choix de chaque personne
2. Compte les votes pour chaque film
3. Sélectionne le film avec le plus de votes
4. En cas d'égalité, tire au hasard parmi les films ex aequo
5. Affiche les statistiques de vote et le film gagnant

## 📚 Ajouter des films

Pour ajouter des films, éditez le fichier `data/films.json` :

```json
{
  "nom": "Nom du film",
  "genre": "Genre du film",
  "duree": 120
}
```
