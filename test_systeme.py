"""Tests unitaires - Partie B : classe SystemeStellaire (systeme.py)

Pour exécuter (depuis le dossier qui contient vos fichiers .py) :
    python -m unittest test_systeme -v

Ces tests vérifient une partie de la matière du TP. Réussir tous les tests
ne garantit pas la note maximale : relisez aussi l'énoncé.
"""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from planete import Planete
from systeme import SystemeStellaire


def systeme_solaire():
    """Soleil (masse 1, luminosité 1) avec 5 planètes, ajoutées dans le désordre."""
    systeme = SystemeStellaire("Soleil", 1, 1)
    systeme.ajouter_planete(Planete("Mars", 0.107, 0.532, 1.524, 687))
    systeme.ajouter_planete(Planete("Jupiter", 317.8, 11.21, 5.203, 4332.6))
    systeme.ajouter_planete(Planete("Terre", 1, 1, 1, 365.25))
    systeme.ajouter_planete(Planete("Mercure", 0.055, 0.383, 0.387, 87.97))
    systeme.ajouter_planete(Planete("Vénus", 0.815, 0.949, 0.723, 224.7))
    return systeme


class TestConstructeur(unittest.TestCase):
    """B1 : constructeur"""

    def test_attributs(self):
        s = SystemeStellaire("Soleil", 1, 1)
        self.assertEqual(s.nom, "Soleil")
        self.assertEqual(s.masse_etoile, 1)
        self.assertEqual(s.luminosite, 1)

    def test_liste_de_planetes_vide(self):
        s = SystemeStellaire("Soleil", 1, 1)
        self.assertEqual(s.planetes, [])

    def test_chaque_systeme_a_sa_propre_liste(self):
        a = SystemeStellaire("A", 1, 1)
        b = SystemeStellaire("B", 1, 1)
        a.ajouter_planete(Planete("Terre", 1, 1, 1, 365.25))
        self.assertEqual(len(a.planetes), 1)
        self.assertEqual(len(b.planetes), 0)


class TestAjouterPlanete(unittest.TestCase):
    """B2 : ajouter_planete()"""

    def test_ajout_valide(self):
        s = SystemeStellaire("Soleil", 1, 1)
        terre = Planete("Terre", 1, 1, 1, 365.25)
        self.assertIs(s.ajouter_planete(terre), True)
        self.assertEqual(len(s.planetes), 1)
        self.assertIs(s.planetes[0], terre)

    def test_nom_en_double_refuse(self):
        s = SystemeStellaire("Soleil", 1, 1)
        s.ajouter_planete(Planete("Terre", 1, 1, 1, 365.25))
        resultat = s.ajouter_planete(Planete("Terre", 2, 2, 2, 700))
        self.assertIs(resultat, False)
        self.assertEqual(len(s.planetes), 1)

    def test_nom_en_double_insensible_a_la_casse(self):
        s = SystemeStellaire("Soleil", 1, 1)
        s.ajouter_planete(Planete("Terre", 1, 1, 1, 365.25))
        self.assertIs(s.ajouter_planete(Planete("TERRE", 2, 2, 2, 700)), False)
        self.assertIs(s.ajouter_planete(Planete("terre", 2, 2, 2, 700)), False)
        self.assertEqual(len(s.planetes), 1)
        self.assertEqual(s.planetes[0].nom, "Terre")

    def test_plusieurs_planetes(self):
        s = systeme_solaire()
        self.assertEqual(len(s.planetes), 5)


class TestZoneHabitable(unittest.TestCase):
    """B3 : zone_habitable()"""

    def test_soleil(self):
        interne, externe = SystemeStellaire("Soleil", 1, 1).zone_habitable()
        self.assertAlmostEqual(interne, math.sqrt(1 / 1.1), places=4)
        self.assertAlmostEqual(externe, math.sqrt(1 / 0.53), places=4)
        self.assertAlmostEqual(interne, 0.95, places=2)
        self.assertAlmostEqual(externe, 1.37, places=2)

    def test_etoile_plus_lumineuse(self):
        interne, externe = SystemeStellaire("Brillante", 1, 4).zone_habitable()
        self.assertAlmostEqual(interne, math.sqrt(4 / 1.1), places=4)
        self.assertAlmostEqual(externe, math.sqrt(4 / 0.53), places=4)

    def test_retourne_deux_valeurs(self):
        resultat = SystemeStellaire("Soleil", 1, 1).zone_habitable()
        self.assertEqual(len(resultat), 2)


class TestPlanetesHabitables(unittest.TestCase):
    """B4 : planetes_habitables()"""

    def test_systeme_solaire(self):
        habitables = systeme_solaire().planetes_habitables()
        self.assertIsInstance(habitables, list)
        self.assertEqual([p.nom for p in habitables], ["Terre"])

    def test_aucune_planete_habitable(self):
        s = SystemeStellaire("Faible", 1, 0.01)   # zone habitable : 0.10 UA à 0.14 UA
        s.ajouter_planete(Planete("Terre", 1, 1, 1, 365.25))
        self.assertEqual(s.planetes_habitables(), [])

    def test_une_geante_dans_la_zone_n_est_pas_habitable(self):
        s = SystemeStellaire("Soleil", 1, 1)
        s.ajouter_planete(Planete("Geante", 50, 8, 1.2, 400))
        self.assertEqual(s.planetes_habitables(), [])

    def test_borne_interne_incluse(self):
        s = SystemeStellaire("Test", 1, 1.1)   # limite interne = 1.0 UA exactement
        s.ajouter_planete(Planete("Pile", 1, 1, 1.0, 365.25))
        self.assertEqual([p.nom for p in s.planetes_habitables()], ["Pile"])

    def test_borne_externe_incluse(self):
        s = SystemeStellaire("Test", 1, 0.53)  # limite externe = 1.0 UA exactement
        s.ajouter_planete(Planete("Pile", 1, 1, 1.0, 365.25))
        self.assertEqual([p.nom for p in s.planetes_habitables()], ["Pile"])

    def test_plusieurs_planetes_habitables(self):
        s = SystemeStellaire("Soleil", 1, 1)
        s.ajouter_planete(Planete("A", 1, 1, 1.0, 365.25))
        s.ajouter_planete(Planete("B", 1.5, 1.2, 1.3, 500))
        s.ajouter_planete(Planete("C", 1, 1, 3.0, 1900))
        self.assertEqual([p.nom for p in s.planetes_habitables()], ["A", "B"])


class TestKepler(unittest.TestCase):
    """B5 : periode_theorique() et ecart_periode()"""

    def test_periode_theorique_terre(self):
        s = SystemeStellaire("Soleil", 1, 1)
        terre = Planete("Terre", 1, 1, 1, 365.25)
        self.assertAlmostEqual(s.periode_theorique(terre), 365.25, places=2)

    def test_periode_theorique_mars(self):
        s = SystemeStellaire("Soleil", 1, 1)
        mars = Planete("Mars", 0.107, 0.532, 1.524, 687)
        self.assertAlmostEqual(s.periode_theorique(mars), 687.2, delta=0.1)

    def test_periode_theorique_depend_de_la_masse_de_l_etoile(self):
        s = SystemeStellaire("Lourde", 4, 1)
        p = Planete("X", 1, 1, 4, 1000)
        # 365.25 × √(4³ / 4) = 365.25 × 4 = 1461
        self.assertAlmostEqual(s.periode_theorique(p), 1461.0, places=2)

    def test_ecart_nul(self):
        s = SystemeStellaire("Soleil", 1, 1)
        terre = Planete("Terre", 1, 1, 1, 365.25)
        self.assertAlmostEqual(s.ecart_periode(terre), 0.0, places=5)

    def test_ecart_periode_mesuree_plus_grande(self):
        s = SystemeStellaire("Soleil", 1, 1)
        p = Planete("X", 1, 1, 1, 400)
        attendu = abs(400 - 365.25) / 365.25 * 100     # environ 9.51 %
        self.assertAlmostEqual(s.ecart_periode(p), attendu, places=4)

    def test_ecart_toujours_positif(self):
        s = SystemeStellaire("Soleil", 1, 1)
        p = Planete("X", 1, 1, 1, 300)
        attendu = abs(300 - 365.25) / 365.25 * 100
        self.assertAlmostEqual(s.ecart_periode(p), attendu, places=4)
        self.assertGreater(s.ecart_periode(p), 0)


class TestTriParDistance(unittest.TestCase):
    """B6 : planetes_par_distance()"""

    def test_ordre_croissant(self):
        noms = [p.nom for p in systeme_solaire().planetes_par_distance()]
        self.assertEqual(noms, ["Mercure", "Vénus", "Terre", "Mars", "Jupiter"])

    def test_retourne_une_nouvelle_liste(self):
        s = systeme_solaire()
        triees = s.planetes_par_distance()
        self.assertIsInstance(triees, list)
        self.assertIsNot(triees, s.planetes)

    def test_la_liste_interne_n_est_pas_modifiee(self):
        s = systeme_solaire()
        avant = [p.nom for p in s.planetes]
        s.planetes_par_distance()
        apres = [p.nom for p in s.planetes]
        self.assertEqual(avant, apres)
        self.assertEqual(apres, ["Mars", "Jupiter", "Terre", "Mercure", "Vénus"])

    def test_les_objets_sont_les_memes(self):
        s = systeme_solaire()
        triees = s.planetes_par_distance()
        self.assertEqual(len(triees), 5)
        for planete in triees:
            self.assertTrue(any(planete is p for p in s.planetes))

    def test_systeme_vide(self):
        self.assertEqual(SystemeStellaire("Vide", 1, 1).planetes_par_distance(), [])


if __name__ == "__main__":
    unittest.main()
