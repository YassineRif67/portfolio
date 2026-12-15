"""Remplit la base avec le contenu du portfolio."""
import sqlite3

from config import Config

PROFIL = {
    "nom": "Yassine Oualkadi",
    "titre": "Apprenti ingénieur - INSA Strasbourg",
    "bio": "Je débute en développement web et j'ai conçu ce portfolio comme un support pour présenter mon premier projet de cours en Python ",
    "email": "yassine.oualkadi@insa-strasbourg.fr",
    "ville": "Strasbourg",
    "github": "https://github.com/YassineRif67",
    "linkedin": "https://www.linkedin.com/in/yassine-oualkadi-592a673a6",}

# (categorie, titre, organisation, lieu, debut, fin, description)
EXPERIENCES = [
    ("pro", "Apprenti chargé d'études", "Eiffage Construction",
     "Strasbourg", "2026-09", None,
     "Études techniques, analyse de plans, chiffrage et suivi de dossiers en construction."),
    ("pro", "Responsable Technique de Site (RTS)", "Eurométropole",
     "Strasbourg", "2025-07", "2025-08",
     "Sécurisation des sites et contrôle des accès, coordination des interventions "
     "et suivi des opérations sur site, application des consignes de sécurité."),
    ("pro", "Stage secteur informatique", "Campus Esplanade",
     "Strasbourg", "2022-06", "2022-07",
     "Maintenance et gestion du parc informatique à l'échelle du campus, déploiement "
     "et configuration d'équipements, résolution de dysfonctionnements."),
    ("pro", "Stage découverte en architecture", "Iconcept Architecture",
     "Strasbourg", "2020-06", "2020-06",
     "Visites de chantiers, observation du suivi de projets et coordination entre intervenants."),
    ("pro", "Bénévole — Actions solidaires", "Association ACDR / Restos du Cœur",
     "Strasbourg", "2019-09", None,
     "Récolte et distribution de dons et denrées alimentaires, organisation d'événements "
     "caritatifs, gestion des équipes, des fonds et des stocks."),
    ("formation", "Cycle ingénieur (FIP — alternance)", "INSA Strasbourg", "Strasbourg",
     "2026-09", None, "Formation d'ingénieur par alternance : Genie thermique, energetique et environement."),
    ("formation", "Classe préparatoire PSI", "Lycée Louis de Cormontaigne", "Metz",
     "2025-09", "2026-06", "Physique et Sciences de l'Ingénieur (2e année de classe préparatoire)."),
    ("formation", "Classe préparatoire PCSI", "Lycée Fabert", "Metz",
     "2024-09", "2025-06", "Physique, Chimie et Sciences de l'Ingénieur (1re année de classe préparatoire)."),
]

# (nom, categorie, niveau de 1 à 5)
COMPETENCES = [
    ("Python (bases)", "Informatique (cours)", 3),
    ("SQL / SQLite (bases)", "Informatique (cours)", 2),
    ("Flask / HTML", "Informatique (cours)", 1),
    ("Lecture de plans", "Construction", 3),
    ("Pack Office / Excel", "Outils", 4),
    ("Anglais", "Langues", 3),
    ("Tmazight (Rif) - Berber", "Langues", 4),
]

# (titre, slug, resume, description, technologies, lien_code, lien_demo, date)
PROJETS = [
    ("Mon portfolio", "mon-portfolio",
     "Ce site : un premier portfolio dynamique réalisé en cours avec Python, Flask et SQLite.",
     "Premier projet web complet réalisé dans le cadre du cours d'informatique.\n\n"
     "Le serveur est écrit en Python avec Flask et s'appuie sur une base de données "
     "SQLite. Il regroupe mon parcours, mes travaux de cours, un blog, un formulaire "
     "de contact sécurisé, un espace d'administration protégé et une API JSON.",
     "Python, Flask, SQLite, HTML", "https://github.com/YassineRif67/portfolio", None, "2026-12"),
    ("Exercices et scripts en Python", "scripts-python",
     "Découverte de Python en cours : fonctions, listes, dictionnaires et fichiers.",
     "Mise en pratique des notions vues en cours d'informatique : structuration "
     "d'un programme en fonctions, manipulation de données et tests automatisés.",
     "Python, SQL", None, None, "2026-10"),
]

# (titre, slug, contenu, publie, cree_le)
ARTICLES = [
    ("Mon premier site web avec Flask", "premier-site-web-flask",
     "En débutant en développement web, ce projet m'a permis de comprendre "
     "comment une URL appelle une fonction Python et lit des données dans SQLite "
     "pour afficher mon parcours et mes premiers travaux.", 1, "2026-12-05 17:30"),
    ("Ce que j'ai retenu sur SQL et la sécurité", "appris-sur-sql-et-securite",
     "Deux règles essentielles retenues en cours : utiliser des requêtes SQL "
     "paramétrées contre les injections SQL, et hacher les mots de passe.", 1, "2026-12-12 14:15"),
    ("Brouillon : mon alternance chez Eiffage Construction", "brouillon-alternance-eiffage",
     "Brouillon sur mon poste de chargé d'études en alternance à Strasbourg.", 0, "2026-12-14 10:00"),
]


def remplir(chemin_bdd):
    bdd = sqlite3.connect(chemin_bdd)
    for table in ("profil", "experiences", "competences", "projets"):
        bdd.execute(f"DELETE FROM {table}")
    bdd.execute(
        "INSERT INTO profil (id, nom, titre, bio, email, ville, github, linkedin) "
        "VALUES (1, :nom, :titre, :bio, :email, :ville, :github, :linkedin)", PROFIL)
    bdd.executemany(
        "INSERT INTO experiences (categorie, titre, organisation, lieu, debut, fin, description) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", EXPERIENCES)
    bdd.executemany("INSERT INTO competences (nom, categorie, niveau) VALUES (?, ?, ?)",
                    COMPETENCES)
    bdd.executemany(
        "INSERT INTO projets (titre, slug, resume, description, technologies, lien_code, "
        "lien_demo, date) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", PROJETS)
    try:
        bdd.execute("DELETE FROM articles")
        bdd.executemany(
            "INSERT INTO articles (titre, slug, contenu, publie, cree_le) VALUES (?, ?, ?, ?, ?)",
            ARTICLES)
    except sqlite3.OperationalError:
        print("Table articles absente (étape 2, schema.sql) : articles non insérés.")
    bdd.commit()
    bdd.close()


if __name__ == "__main__":
    remplir(Config.BASE_DE_DONNEES)
    print(f"Base remplie : {Config.BASE_DE_DONNEES}")
