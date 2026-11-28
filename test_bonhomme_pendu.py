"""Tests unitaires - Partie E : bonhomme pendu (bonhomme_pendu.py)

Ces tests appellent directement vos trois méthodes, sans ouvrir la fenêtre du jeu.

Pour exécuter (depuis le dossier qui contient vos fichiers .py) :
    python -m unittest test_bonhomme_pendu -v

Ces tests vérifient une partie de la matière du TP. Réussir tous les tests
ne garantit pas la note maximale : relisez aussi l'énoncé.
"""
import os
import sys
import unittest
from types import SimpleNamespace

RACINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, RACINE)

try:
    from bonhomme_pendu import BonhommePendu
except ImportError as erreur:      # PySide6 n'est pas installé
    BonhommePendu = None
    MESSAGE_IMPORT = str(erreur)

ALPHABET = [chr(code) for code in range(ord("A"), ord("Z") + 1)]


def faux_jeu():
    """Un objet quelconque qui joue le rôle de self (la fenêtre n'est pas nécessaire)."""
    return SimpleNamespace(mots_dictionnaires=[], mot_a_deviner="", essais_restants=6,
                           lettres_utilisees=[], lettres_restantes=ALPHABET.copy())


@unittest.skipIf(BonhommePendu is None, "PySide6 doit être installé pour tester le bonhomme pendu")
class TestChoisirMot(unittest.TestCase):
    """E1 : choisir_mot()"""

    def appeler(self, mots):
        resultat = BonhommePendu.choisir_mot(faux_jeu(), mots)
        self.assertIsNotNone(resultat, "choisir_mot() doit retourner un mot (et non None)")
        return resultat

    def test_retourne_un_str_sans_retour_de_ligne(self):
        mot = self.appeler(["ABCDEF\n", "GHIJKLM\n"])
        self.assertIsInstance(mot, str)
        self.assertNotIn("\n", mot)

    def test_mots_courts_ignores(self):
        mots = ["ABC\n", "ABCDE\n", "ABCDEF\n", "XY\n", "ABCDEFGH\n"]
        for _ in range(200):
            self.assertIn(self.appeler(mots), ["ABCDEF", "ABCDEFGH"])

    def test_mot_de_exactement_6_caracteres_accepte(self):
        self.assertEqual(self.appeler(["ABCDE\n", "ABCDEF\n"]), "ABCDEF")

    def test_le_retour_de_ligne_ne_compte_pas_dans_la_longueur(self):
        # "ABCDE\n" contient 6 caractères avec le retour de ligne, mais seulement 5 lettres
        self.assertEqual(self.appeler(["ABCDE\n", "ABCDEFG\n"]), "ABCDEFG")

    def test_choix_au_hasard(self):
        mots = ["ABCDEF\n", "GHIJKL\n", "MNOPQR\n"]
        obtenus = {self.appeler(mots) for _ in range(300)}
        self.assertEqual(obtenus, {"ABCDEF", "GHIJKL", "MNOPQR"})

    def test_liste_de_mots_non_modifiee(self):
        mots = ["ABCDEF\n", "ABC\n", "GHIJKLM\n"]
        copie = mots.copy()
        self.appeler(mots)
        self.assertEqual(mots, copie)

    def test_avec_le_fichier_mots_txt(self):
        chemin = os.path.join(RACINE, "mots.txt")
        if not os.path.exists(chemin):
            self.skipTest("mots.txt est introuvable dans le dossier des tests")
        with open(chemin, mode="r") as fichier:
            mots = fichier.readlines()
        valides = {m.strip() for m in mots if len(m.strip()) >= 6}
        for _ in range(300):
            mot = self.appeler(mots)
            self.assertIn(mot, valides)
            self.assertGreaterEqual(len(mot), 6)


@unittest.skipIf(BonhommePendu is None, "PySide6 doit être installé pour tester le bonhomme pendu")
class TestRecommencerPartie(unittest.TestCase):
    """E3 : recommencer_partie()"""

    def appeler(self):
        resultat = BonhommePendu.recommencer_partie(faux_jeu())
        self.assertIsNotNone(resultat, "recommencer_partie() doit retourner deux listes (et non None)")
        self.assertEqual(len(resultat), 2, "recommencer_partie() doit retourner deux valeurs")
        return resultat

    def test_lettres_restantes(self):
        restantes, _ = self.appeler()
        self.assertEqual(restantes, ALPHABET)
        self.assertEqual(len(restantes), 26)

    def test_lettres_utilisees_vide(self):
        _, utilisees = self.appeler()
        self.assertEqual(utilisees, [])

    def test_ordre_du_retour(self):
        restantes, utilisees = self.appeler()
        self.assertEqual(len(restantes), 26)
        self.assertEqual(len(utilisees), 0)

    def test_types_liste(self):
        restantes, utilisees = self.appeler()
        self.assertIsInstance(restantes, list)
        self.assertIsInstance(utilisees, list)

    def test_chaque_appel_retourne_de_nouvelles_listes(self):
        restantes1, utilisees1 = self.appeler()
        restantes1.remove("A")
        utilisees1.append("A")
        restantes2, utilisees2 = self.appeler()
        self.assertEqual(len(restantes2), 26)
        self.assertEqual(utilisees2, [])


@unittest.skipIf(BonhommePendu is None, "PySide6 doit être installé pour tester le bonhomme pendu")
class TestTourJeu(unittest.TestCase):
    """E2 : tour_jeu()"""

    def jouer(self, lettre, mot, utilisees, restantes, essais):
        resultat = BonhommePendu.tour_jeu(faux_jeu(), lettre, mot, utilisees, restantes, essais)
        self.assertIsNotNone(resultat, "tour_jeu() doit retourner (puzzle, essais_restants) et non None")
        self.assertEqual(len(resultat), 2, "tour_jeu() doit retourner deux valeurs : puzzle, essais_restants")
        return resultat

    def test_bonne_lettre(self):
        utilisees, restantes = [], ALPHABET.copy()
        puzzle, essais = self.jouer("S", "CAISSE", utilisees, restantes, 6)
        self.assertEqual(puzzle, "_ _ _ S S _")
        self.assertEqual(essais, 6)

    def test_mauvaise_lettre(self):
        utilisees, restantes = [], ALPHABET.copy()
        puzzle, essais = self.jouer("Z", "CAISSE", utilisees, restantes, 6)
        self.assertEqual(puzzle, "_ _ _ _ _ _")
        self.assertEqual(essais, 5)

    def test_listes_modifiees_directement(self):
        utilisees, restantes = [], ALPHABET.copy()
        self.jouer("S", "CAISSE", utilisees, restantes, 6)
        # Ce sont les listes passées en paramètres qui doivent avoir changé
        self.assertEqual(utilisees, ["S"])
        self.assertNotIn("S", restantes)
        self.assertEqual(len(restantes), 25)

    def test_listes_modifiees_aussi_pour_une_mauvaise_lettre(self):
        utilisees, restantes = [], ALPHABET.copy()
        self.jouer("Z", "CAISSE", utilisees, restantes, 6)
        self.assertEqual(utilisees, ["Z"])
        self.assertNotIn("Z", restantes)
        self.assertEqual(len(restantes), 25)

    def test_plusieurs_tours(self):
        utilisees, restantes = [], ALPHABET.copy()
        puzzle, essais = self.jouer("S", "CAISSE", utilisees, restantes, 6)
        self.assertEqual(puzzle, "_ _ _ S S _")
        puzzle, essais = self.jouer("A", "CAISSE", utilisees, restantes, essais)
        self.assertEqual(puzzle, "_ A _ S S _")
        self.assertEqual(essais, 6)
        puzzle, essais = self.jouer("X", "CAISSE", utilisees, restantes, essais)
        self.assertEqual(puzzle, "_ A _ S S _")
        self.assertEqual(essais, 5)
        self.assertEqual(utilisees, ["S", "A", "X"])
        self.assertEqual(len(restantes), 23)

    def test_mot_complet_devine(self):
        utilisees, restantes = [], ALPHABET.copy()
        essais = 6
        puzzle = ""
        for lettre in ["C", "A", "I", "S", "E"]:
            puzzle, essais = self.jouer(lettre, "CAISSE", utilisees, restantes, essais)
        self.assertEqual(puzzle, "C A I S S E")
        self.assertNotIn("_", puzzle)
        self.assertEqual(essais, 6)

    def test_les_essais_diminuent_jusqu_a_zero(self):
        utilisees, restantes = [], ALPHABET.copy()
        essais = 6
        for attendu, lettre in enumerate(["Z", "X", "W", "V", "U", "T"], start=1):
            _, essais = self.jouer(lettre, "CAISSE", utilisees, restantes, essais)
            self.assertEqual(essais, 6 - attendu)
        self.assertEqual(essais, 0)

    def test_le_puzzle_a_un_espace_entre_chaque_lettre_et_aucun_a_la_fin(self):
        puzzle, _ = self.jouer("C", "CHAT", [], ALPHABET.copy(), 6)
        self.assertEqual(puzzle, "C _ _ _")

    def test_puzzle_utilise_les_lettres_deja_utilisees(self):
        # La lettre A a déjà été jouée avant ce tour
        utilisees, restantes = ["A"], ALPHABET.copy()
        restantes.remove("A")
        puzzle, essais = self.jouer("T", "CHAT", utilisees, restantes, 4)
        self.assertEqual(puzzle, "_ _ A T")
        self.assertEqual(essais, 4)

    def test_types_retournes(self):
        puzzle, essais = self.jouer("A", "CHAT", [], ALPHABET.copy(), 6)
        self.assertIsInstance(puzzle, str)
        self.assertIsInstance(essais, int)


if __name__ == "__main__":
    unittest.main()
