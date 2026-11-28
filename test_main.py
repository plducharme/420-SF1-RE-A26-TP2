"""Tests unitaires - Partie C : programme principal (main.py)

Ces tests exécutent votre ```main.py``` comme le ferait un usager : ils lui envoient
des saisies au clavier et vérifient ce qui est affiché.

Pour exécuter (depuis le dossier qui contient vos fichiers .py) :
    python -m unittest test_main -v

Ces tests vérifient une partie de la matière du TP. Réussir tous les tests
ne garantit pas la note maximale : relisez aussi l'énoncé.
"""
import math
import os
import re
import subprocess
import sys
import unittest

RACINE = os.path.dirname(os.path.abspath(__file__))

ETOILE_SOLEIL = "Soleil : 1 : 1"

# Planètes saisies volontairement dans le désordre (distance en 4e position)
MARS = "Mars : 0.107 : 0.532 : 1.524 : 687"
JUPITER = "Jupiter : 317.8 : 11.21 : 5.203 : 4332.6"
TERRE = "Terre : 1 : 1 : 1 : 365.25"
MERCURE = "Mercure : 0.055 : 0.383 : 0.387 : 87.97"
VENUS = "Vénus : 0.815 : 0.949 : 0.723 : 224.7"
CINQ_PLANETES = [MARS, JUPITER, TERRE, MERCURE, VENUS]


def executer_main(lignes):
    """Lance main.py, lui envoie les lignes au clavier et retourne le résultat."""
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "utf-8"
    texte = "\n".join(lignes) + "\n"
    return subprocess.run(
        [sys.executable, os.path.join(RACINE, "main.py")],
        input=texte, capture_output=True, text=True, encoding="utf-8",
        cwd=RACINE, env=env, timeout=20,
    )


def gravite(masse, rayon):
    return 9.81 * masse / rayon ** 2


def nombres_de_la_ligne(sortie, mot_cle):
    """Retourne tous les nombres des lignes qui contiennent mot_cle (sans tenir compte de la casse)."""
    nombres = []
    for ligne in sortie.splitlines():
        if mot_cle in ligne.lower():
            for trouve in re.findall(r"-?\d+(?:[.,]\d+)?", ligne):
                nombres.append(float(trouve.replace(",", ".")))
    return nombres


class TestSaisie(unittest.TestCase):
    """C1 : saisie et validation"""

    def test_messages_exacts(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Donnez les informations de l'étoile :", r.stdout)
        position = 0
        for numero in range(1, 6):
            message = f"Donnez les informations de la planète {numero} :"
            trouve = r.stdout.find(message, position)
            self.assertNotEqual(trouve, -1, f"Message manquant ou dans le mauvais ordre : {message}")
            position = trouve + len(message)

    def test_espaces_autour_des_deux_points_optionnels(self):
        sans_espaces = ["Soleil:1:1", "Mars:0.107:0.532:1.524:687", "Jupiter:317.8:11.21:5.203:4332.6",
                        "Terre:1:1:1:365.25", "Mercure:0.055:0.383:0.387:87.97", "Vénus:0.815:0.949:0.723:224.7"]
        r = executer_main(sans_espaces)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Planète : Terre (Tellurique)", r.stdout)

    def _verifier_saisie_refusee(self, ligne_invalide, nom_invalide):
        """La ligne invalide est donnée à la place de la planète 1, puis redonnée valide."""
        lignes = [ETOILE_SOLEIL, ligne_invalide] + CINQ_PLANETES
        r = executer_main(lignes)
        self.assertEqual(r.returncode, 0, f"Le programme a planté :\n{r.stderr}")
        self.assertNotIn("Traceback", r.stderr)
        self.assertNotIn(f"Planète : {nom_invalide}", r.stdout,
                         "Une saisie invalide a été acceptée")
        for nom in ("Mercure", "Vénus", "Terre", "Mars", "Jupiter"):
            self.assertIn(f"Planète : {nom} (", r.stdout, f"{nom} n'est pas affichée")

    def test_champ_manquant_refuse(self):
        self._verifier_saisie_refusee("Pluton : 0.002 : 0.18 : 39.5", "Pluton")

    def test_trop_de_champs_refuse(self):
        self._verifier_saisie_refusee("Pluton : 0.002 : 0.18 : 39.5 : 90560 : 3", "Pluton")

    def test_valeur_non_numerique_refusee(self):
        self._verifier_saisie_refusee("Pluton : lourde : 0.18 : 39.5 : 90560", "Pluton")

    def test_valeur_negative_refusee(self):
        self._verifier_saisie_refusee("Pluton : -0.002 : 0.18 : 39.5 : 90560", "Pluton")

    def test_valeur_nulle_refusee(self):
        self._verifier_saisie_refusee("Pluton : 0 : 0.18 : 39.5 : 90560", "Pluton")

    def test_ligne_vide_refusee(self):
        self._verifier_saisie_refusee("", "Pluton")

    def test_nom_en_double_refuse(self):
        lignes = [ETOILE_SOLEIL, TERRE, "TERRE : 2 : 2 : 2 : 700", MARS, JUPITER, MERCURE, VENUS]
        r = executer_main(lignes)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn("Planète : TERRE", r.stdout)
        self.assertEqual(r.stdout.count("Planète : Terre ("), 1)

    def test_etoile_invalide_refusee(self):
        r = executer_main(["Soleil : 1", "Soleil : abc : 1", "Soleil : -1 : 1", ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertEqual(r.returncode, 0, f"Le programme a planté :\n{r.stderr}")
        self.assertIn("Planète : Terre (Tellurique)", r.stdout)

    def test_message_d_erreur_affiche(self):
        avec_erreur = executer_main([ETOILE_SOLEIL, "Pluton : 0.002"] + CINQ_PLANETES)
        sans_erreur = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertGreater(len(avec_erreur.stdout), len(sans_erreur.stdout),
                           "Un message doit expliquer pourquoi la saisie est refusée")


class TestAffichagePlanetes(unittest.TestCase):
    """C2 : planètes affichées de la plus proche à la plus éloignée"""

    def test_ordre_des_planetes(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertEqual(r.returncode, 0, r.stderr)
        positions = []
        for nom in ("Mercure", "Vénus", "Terre", "Mars", "Jupiter"):
            position = r.stdout.find(f"Planète : {nom} (")
            self.assertNotEqual(position, -1, f"{nom} n'est pas affichée")
            positions.append(position)
        self.assertEqual(positions, sorted(positions), "Les planètes ne sont pas triées par distance")

    def test_format_de_str_utilise(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertIn("Planète : Mars (Tellurique)\n"
                      "Masse et Rayon (terrestres) : 0.11 0.53\n"
                      "Distance (UA) et Période (jours) : 1.52 687.00\n"
                      "Gravité, Densité et Vitesse de libération : 3.71 m/s² 3.92 g/cm³ 5.02 km/s",
                      r.stdout)
        self.assertIn("Planète : Jupiter (Géante gazeuse)", r.stdout)

    def test_ligne_vide_entre_les_planetes(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertIn("km/s\n\nPlanète : ", r.stdout)


class TestZoneHabitable(unittest.TestCase):
    """C3 : zone habitable et planètes habitables"""

    def test_systeme_solaire(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertIn("Zone habitable : 0.95 UA à 1.37 UA", r.stdout)
        self.assertIn("Planètes habitables : Terre", r.stdout)

    def test_plusieurs_planetes_habitables(self):
        lignes = [ETOILE_SOLEIL, "A : 1 : 1 : 1 : 365", "B : 1.5 : 1.2 : 1.3 : 500",
                  "C : 1 : 1 : 3 : 1900", "D : 1 : 1 : 0.5 : 100", "E : 1 : 1 : 5 : 4000"]
        r = executer_main(lignes)
        self.assertIn("Planètes habitables : A, B", r.stdout)

    def test_aucune_planete_habitable(self):
        r = executer_main(["Faible : 1 : 0.01"] + CINQ_PLANETES)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Aucune planète habitable.", r.stdout)
        self.assertNotIn("Planètes habitables :", r.stdout)


class TestStatistiques(unittest.TestCase):
    """C4 : moyenne et écart-type des gravités"""

    def setUp(self):
        gravites = [gravite(0.107, 0.532), gravite(317.8, 11.21), gravite(1, 1),
                    gravite(0.055, 0.383), gravite(0.815, 0.949)]
        self.moyenne = sum(gravites) / len(gravites)
        self.ecart_type = math.sqrt(sum((g - self.moyenne) ** 2 for g in gravites) / len(gravites))

    def test_moyenne_affichee(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        nombres = nombres_de_la_ligne(r.stdout, "moyenne")
        self.assertTrue(any(abs(n - self.moyenne) <= 0.01 for n in nombres),
                        f"La moyenne attendue ({self.moyenne:.2f}) n'est pas affichée sur une ligne contenant « moyenne »")

    def test_ecart_type_affiche(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        nombres = nombres_de_la_ligne(r.stdout, "écart")
        self.assertTrue(any(abs(n - self.ecart_type) <= 0.01 for n in nombres),
                        f"L'écart-type attendu ({self.ecart_type:.2f}) n'est pas affiché sur une ligne contenant « écart »")

    def test_programme_sans_erreur(self):
        r = executer_main([ETOILE_SOLEIL] + CINQ_PLANETES)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stderr, "")


if __name__ == "__main__":
    unittest.main()
