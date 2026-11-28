"""Tests unitaires - Partie A : classe Planete (planete.py)

Pour exécuter (depuis le dossier qui contient vos fichiers .py) :
    python -m unittest test_planete -v

Ces tests vérifient une partie de la matière du TP. Réussir tous les tests
ne garantit pas la note maximale : relisez aussi l'énoncé.
"""
import contextlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from planete import Planete


def terre():
    return Planete("Terre", 1, 1, 1, 365.25)


def mars():
    return Planete("Mars", 0.107, 0.532, 1.524, 687)


def planete_de_rayon(rayon):
    return Planete("Test", 1, rayon, 1, 365.25)


class TestConstructeur(unittest.TestCase):
    """A1 et A2 : constructeur et valeurs de référence"""

    def test_attributs_de_la_planete(self):
        p = mars()
        self.assertEqual(p.nom, "Mars")
        self.assertEqual(p.masse, 0.107)
        self.assertEqual(p.rayon, 0.532)
        self.assertEqual(p.distance, 1.524)
        self.assertEqual(p.periode, 687)

    def test_valeurs_de_reference_en_attributs_d_instance(self):
        p = terre()
        self.assertEqual(p.gravite_terre, 9.81)
        self.assertEqual(p.densite_terre, 5.51)
        self.assertEqual(p.vitesse_liberation_terre, 11.2)

    def test_aucune_variable_de_classe(self):
        # Les valeurs de référence doivent être créées dans le constructeur
        for nom in ("gravite_terre", "densite_terre", "vitesse_liberation_terre"):
            self.assertFalse(hasattr(Planete, nom),
                             f"{nom} ne doit pas être une variable de classe")

    def test_deux_planetes_sont_independantes(self):
        a = Planete("A", 1, 1, 1, 100)
        b = Planete("B", 2, 2, 2, 200)
        self.assertEqual(a.nom, "A")
        self.assertEqual(b.nom, "B")
        self.assertEqual(a.masse, 1)
        self.assertEqual(b.masse, 2)


class TestCalculs(unittest.TestCase):
    """A3 à A6 : gravité, densité, vitesse de libération, période en années"""

    def test_gravite_terre(self):
        self.assertAlmostEqual(terre().gravite_surface(), 9.81, places=2)

    def test_gravite_mars(self):
        self.assertAlmostEqual(mars().gravite_surface(), 3.71, places=2)

    def test_gravite_planete_geante(self):
        jupiter = Planete("Jupiter", 317.8, 11.21, 5.203, 4332.6)
        self.assertAlmostEqual(jupiter.gravite_surface(), 24.81, places=1)

    def test_densite_terre(self):
        self.assertAlmostEqual(terre().densite(), 5.51, places=2)

    def test_densite_mars(self):
        self.assertAlmostEqual(mars().densite(), 3.92, places=2)

    def test_vitesse_liberation_terre(self):
        self.assertAlmostEqual(terre().vitesse_liberation(), 11.2, places=2)

    def test_vitesse_liberation_mars(self):
        self.assertAlmostEqual(mars().vitesse_liberation(), 5.02, places=2)

    def test_periode_annees_terre(self):
        self.assertAlmostEqual(terre().periode_annees(), 1.0, places=5)

    def test_periode_annees_mars(self):
        self.assertAlmostEqual(mars().periode_annees(), 687 / 365.25, places=5)

    def test_les_calculs_utilisent_les_attributs_de_l_objet(self):
        p = Planete("X", 4, 2, 1, 730.5)
        # g = 9.81 * 4 / 2² = 9.81 ; densité = 5.51 * 4 / 2³ = 2.755
        self.assertAlmostEqual(p.gravite_surface(), 9.81, places=2)
        self.assertAlmostEqual(p.densite(), 2.755, places=3)
        self.assertAlmostEqual(p.vitesse_liberation(), 11.2 * (2 ** 0.5), places=2)
        self.assertAlmostEqual(p.periode_annees(), 2.0, places=5)


class TestClassification(unittest.TestCase):
    """A7 : classifier()"""

    def test_planetes_connues(self):
        self.assertEqual(terre().classifier(), "Tellurique")
        self.assertEqual(mars().classifier(), "Tellurique")
        self.assertEqual(planete_de_rayon(3.88).classifier(), "Géante de glace")   # Neptune
        self.assertEqual(planete_de_rayon(11.21).classifier(), "Géante gazeuse")   # Jupiter

    def test_bornes_tellurique_glace(self):
        self.assertEqual(planete_de_rayon(1.59).classifier(), "Tellurique")
        self.assertEqual(planete_de_rayon(1.6).classifier(), "Géante de glace")

    def test_bornes_glace_gazeuse(self):
        self.assertEqual(planete_de_rayon(5.99).classifier(), "Géante de glace")
        self.assertEqual(planete_de_rayon(6).classifier(), "Géante gazeuse")


class TestAffichage(unittest.TestCase):
    """A8 : __str__()"""

    def test_str_mars(self):
        attendu = ("Planète : Mars (Tellurique)\n"
                   "Masse et Rayon (terrestres) : 0.11 0.53\n"
                   "Distance (UA) et Période (jours) : 1.52 687.00\n"
                   "Gravité, Densité et Vitesse de libération : 3.71 m/s² 3.92 g/cm³ 5.02 km/s")
        self.assertEqual(str(mars()), attendu)

    def test_str_terre(self):
        attendu = ("Planète : Terre (Tellurique)\n"
                   "Masse et Rayon (terrestres) : 1.00 1.00\n"
                   "Distance (UA) et Période (jours) : 1.00 365.25\n"
                   "Gravité, Densité et Vitesse de libération : 9.81 m/s² 5.51 g/cm³ 11.20 km/s")
        self.assertEqual(str(terre()), attendu)

    def test_str_retourne_une_chaine_sans_rien_afficher(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            resultat = terre().__str__()
        self.assertIsInstance(resultat, str)
        self.assertEqual(sortie.getvalue(), "", "__str__() ne doit pas utiliser print()")

    def test_print_utilise_str(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            print(mars())
        self.assertTrue(sortie.getvalue().startswith("Planète : Mars (Tellurique)"))


if __name__ == "__main__":
    unittest.main()
