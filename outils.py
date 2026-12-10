"""Étape 1 — Fonctions utilitaires « pures ».

Aucune de ces fonctions ne touche au web ni à la base de données : elles
reçoivent des valeurs et RENVOIENT un résultat (elles n'affichent rien).
On les teste donc sans lancer le site :

    python -m pytest tests/test_etape1_outils.py

Les deux premières fonctions sont écrites : elles servent de modèle.
"""
import math
import unicodedata

from a_faire import AFaire

MOIS = ["janv.", "févr.", "mars", "avr.", "mai", "juin",
        "juil.", "août", "sept.", "oct.", "nov.", "déc."]


# --------------------------------------------------------------------------
# Écrites pour vous (modèles)
# --------------------------------------------------------------------------
def temps_de_lecture(texte, mots_par_minute=200):
    """Nombre de minutes pour lire `texte`, arrondi au-dessus, au moins 1.

    >>> temps_de_lecture("un deux trois")
    1
    >>> temps_de_lecture("mot " * 401)
    3
    """
    nb_mots = len(texte.split())
    return max(1, math.ceil(nb_mots / mots_par_minute))


def liste_technologies(chaine):
    """Découpe « Python, Flask ,  SQLite, » en ["Python", "Flask", "SQLite"].

    Les espaces autour des noms et les morceaux vides sont retirés.
    """
    return [morceau.strip() for morceau in chaine.split(",") if morceau.strip()]


# --------------------------------------------------------------------------
# À écrire
# --------------------------------------------------------------------------
def slugifier(titre):
    """Transforme un titre en « slug », le morceau d'URL qui l'identifie.

    >>> slugifier("Mon Premier Article !")
    'mon-premier-article'
    >>> slugifier("  Été 2026 : bilan & perspectives ")
    'ete-2026-bilan-perspectives'
    >>> slugifier("???")
    'sans-titre'

    Règles : minuscules ; accents retirés ; toute suite de caractères qui
    ne sont ni des lettres ni des chiffres devient UN seul tiret ; pas de
    tiret au début ni à la fin ; « sans-titre » si rien ne reste.
    """
    # À FAIRE (étape 1)
    # Indice : Pour retirer les accents :
    #              sans_accents = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode()
    #          Parcourez ensuite les caractères : c.isalnum() dit si c est une lettre ou un chiffre.
    Titre_slugifie=""
    sans_accents = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode().lower()
    for c in sans_accents:
        if c.isalnum() == True:
            Titre_slugifie+=c
        elif Titre_slugifie != "" and Titre_slugifie[-1] != "-":
            Titre_slugifie += "-"

    Titre_slugifie = Titre_slugifie.strip("-")
    if Titre_slugifie == "":
        return "sans-titre"
    return Titre_slugifie


def email_valide(email):
    """Vérification SIMPLE d'une adresse électronique.

    Valide si : aucun espace ; exactement un « @ » ; au moins un caractère
    avant le « @ » ; après le « @ », un point qui n'est ni le premier ni
    le dernier caractère.

    >>> email_valide("camille.martin@exemple.fr")
    True
    >>> email_valide("camille@exemple")
    False
    """
    # À FAIRE (étape 1)
    # Indice : email.count("@"), email.split("@"), partie.startswith("."), partie.endswith(".")
    if " " in email or email.count("@") != 1:
        return False

    avant, apres = email.split("@")
    if avant == "" or "." not in apres or apres.startswith(".") or apres.endswith("."):
        return False
    else:
        return True


def valider_contact(formulaire):
    """Vérifie le formulaire de contact ; renvoie un dict {champ: message}.

    `formulaire` se comporte comme un dict (clés "nom", "email", "sujet",
    "message") ; une clé peut manquer. Les espaces au début et à la fin des
    valeurs ne comptent pas. Règles, et messages EXACTS attendus :

      nom     obligatoire, 2 à 100 caractères
              "Indiquez votre nom (2 à 100 caractères)."
      email   doit être valide (email_valide)
              "Adresse électronique invalide."
      sujet   facultatif, 150 caractères au plus
              "Le sujet ne doit pas dépasser 150 caractères."
      message obligatoire, 10 à 2000 caractères
              "Le message doit faire entre 10 et 2000 caractères."

    Un dict VIDE signifie : tout est correct.
    """
    # À FAIRE (étape 1)
    # Indice : valeur = formulaire.get("nom", "").strip()  puis un if par règle.
    erreurs={}
    nom = formulaire.get("nom", "").strip()
    if len(nom)<2 or len(nom)>100:
        erreurs["nom"]="Indiquez votre nom (2 à 100 caractères)."

    email = formulaire.get("email", "").strip()
    if email_valide(email) == False :
        erreurs["email"] = "Adresse électronique invalide."

    sujet = formulaire.get("sujet", "").strip()
    if len(sujet)>150:
        erreurs["sujet"] = "Le sujet ne doit pas dépasser 150 caractères."

    message = formulaire.get("message", "").strip()
    if len(message) <10 or len(message) >2000:
        erreurs["message"]= "Le message doit faire entre 10 et 2000 caractères."

    return erreurs 



def formater_periode(debut, fin):
    """Met en forme une période « AAAA-MM » → texte lisible.

    >>> formater_periode("2023-09", "2025-06")
    'sept. 2023 – juin 2025'
    >>> formater_periode("2025-09", None)
    "sept. 2025 – aujourd'hui"

    Le tiret est le caractère « - » (tiret demi-cadratin), entouré
    d'espaces. Utilisez la liste MOIS.
    """
    # À FAIRE (étape 1)
    # Indice : "2023-09".split("-") donne ["2023", "09"] ; int("09") vaut 9 ; MOIS[8] est "sept.".
    #          Écrivez une petite fonction locale qui formate UNE date, et appelez-la deux fois.

    annee_debut,mois_debut=debut.split("-")
   
    mois_debut = MOIS[int(mois_debut) - 1]


    if fin == None: 
        return mois_debut+" "+ annee_debut+" – aujourd'hui"
    
    annee_fin,mois_fin=fin.split("-")
    mois_fin = MOIS[int(mois_fin) - 1]
    return mois_debut+" "+ annee_debut+" – "+mois_fin+" "+annee_fin



def duree(debut, fin, aujourdhui):
    """Durée d'une période, en texte : "8 mois", "1 an", "2 ans 3 mois".

    `debut` et `fin` sont au format « AAAA-MM » ; `fin` vaut None pour une
    période en cours, on prend alors `aujourdhui` (même format). Le mois de
    début et le mois de fin comptent tous les deux :

    >>> duree("2025-01", "2025-01", "2026-11")
    '1 mois'
    >>> duree("2024-09", "2025-08", "2026-11")
    '1 an'
    >>> duree("2023-09", None, "2026-11")
    '3 ans 3 mois'
    """   
    # À FAIRE (étape 1)
    # Indice : Comptez tout en mois : (annee_fin - annee_debut) * 12 + (mois_fin - mois_debut) + 1,
    #          puis // 12 et % 12. Attention au singulier « an » et à « mois » (invariable).

    if fin == None:
        fin = aujourdhui

    annee_debut, mois_debut = debut.split("-")
    annee_debut = int(annee_debut)
    mois_debut = int(mois_debut)

    annee_fin, mois_fin = fin.split("-")
    annee_fin = int(annee_fin)
    mois_fin = int(mois_fin)

    nbr_mois_total = (annee_fin - annee_debut) * 12 + (mois_fin - mois_debut) + 1
    duree_annee = nbr_mois_total // 12
    duree_mois = nbr_mois_total % 12

    if duree_annee == 1:
        an_orthographe = "an"
    else:
        an_orthographe = "ans"

    if duree_annee == 0:
        return str(duree_mois) + " mois"
    elif duree_mois == 0:
        return str(duree_annee) + " " + an_orthographe
    else:
        return str(duree_annee) + " " + an_orthographe + " " + str(duree_mois) + " mois"


def decouper_paragraphes(texte):
    """Découpe un texte en paragraphes (séparés par au moins une ligne vide).

    Dans un paragraphe, les retours à la ligne deviennent des espaces.
    Les paragraphes vides disparaissent.

    >>> decouper_paragraphes("Bonjour\\ntout le monde.\\n\\n\\nSecond.\\n")
    ['Bonjour tout le monde.', 'Second.']
    """
    # À FAIRE (étape 1)
    # Indice : Une ligne vide est une ligne dont line.strip() == "". Accumulez les lignes du
    #          paragraphe courant dans une liste ; à chaque ligne vide, fermez le paragraphe.
    L = []
    phrase = ""

    for line in texte.split("\n"):
        if line.strip() == "":
            if phrase != "":
                L.append(phrase)
                phrase = ""
        else:
            if phrase == "":
                phrase = line.strip()
            else:
                phrase += " " + line.strip()

    if phrase != "":
        L.append(phrase)

    return L



def extraire_resume(texte, longueur=160):
    """Début du texte, pour les listes d'articles.

    Si le texte (espaces multiples et retours à la ligne réduits à un seul
    espace) tient en `longueur` caractères, il est renvoyé tel quel. Sinon
    on garde les mots ENTIERS qui tiennent dans `longueur` caractères et on
    ajoute « … » (un seul caractère).

    >>> extraire_resume("Un texte court.")
    'Un texte court.'
    >>> extraire_resume("un deux trois quatre", 12)
    'un deux…'
    """
    # À FAIRE (étape 1)
    # Indice : " ".join(texte.split()) normalise les espaces. Ajoutez ensuite les mots un à un
    #          tant que la longueur reste <= longueur.

    mots = texte.split()
    texte_propre = " ".join(mots)

    if len(texte_propre) <= longueur:
        return texte_propre

    resume = mots[0]
    for i in range(1, len(mots)):
        if len(resume + " " + mots[i]) <= longueur:
            resume += " " + mots[i]
        else:
            break

    return resume + "…"

def paginer(nb_elements, page, par_page):
    """Calcule la pagination d'une liste de `nb_elements` éléments.

    Renvoie un dict :
      "page"       la page affichée, ramenée entre 1 et nb_pages ;
      "nb_pages"   au moins 1 (une liste vide a une page, vide) ;
      "decalage"   le nombre d'éléments à sauter (OFFSET en SQL) ;
      "precedente" le numéro de la page précédente, ou None ;
      "suivante"   le numéro de la page suivante, ou None.

    >>> paginer(12, 2, 5)
    {'page': 2, 'nb_pages': 3, 'decalage': 5, 'precedente': 1, 'suivante': 3}
    """
    # À FAIRE (étape 1)
    # Indice : nb_pages = math.ceil(nb_elements / par_page), mais jamais moins de 1.
    #          min() et max() ramènent la page dans l'intervalle.

    pagination = {}

    nb_pages = math.ceil(nb_elements / par_page)
    if nb_pages < 1:
        nb_pages = 1
    pagination["nb_pages"] = nb_pages

    if page < 1:
        page = 1
    elif page > nb_pages:
        page = nb_pages
    pagination["page"] = page

    pagination["decalage"] = (page - 1) * par_page

    if page > 1:
        pagination["precedente"] = page - 1
    else:
        pagination["precedente"] = None

    if page < nb_pages:
        pagination["suivante"] = page + 1
    else:
        pagination["suivante"] = None

    return pagination