# 420-SF1-RE Travail Pratique 2
Ce travail pratique compte pour 20% de la note finale et doit être fait en équipe de 2 ou 3. Aucun travail solo ne sera
accepté.

# Observatoire d'exoplanètes et Bonhomme pendu (100 points)

## Contexte
Vous travaillez pour une agence spatiale. Un télescope vient de découvrir un nouveau système stellaire et votre
mission est de développer l'outil qui permettra aux astronomes d'analyser ses planètes : calcul de leurs propriétés
physiques, classification, détection des planètes potentiellement habitables, etc.

Pour cela, vous devez créer **deux classes** (`Planete` et `SystemeStellaire`) et un programme principal qui les utilise.
L'héritage et le polymorphisme ne sont **pas** requis (ni permis) dans ce travail.

Une dernière partie (Partie E) consiste à compléter la logique d'un jeu de bonhomme pendu dont l'interface graphique vous est fournie.

## Fichiers
| Fichier | Contenu |
|---|---|
| ```planete.py``` | La classe `Planete` |
| ```systeme.py``` | La classe `SystemeStellaire` |
| ```main.py``` | Le programme principal (saisie, affichages, statistiques) |
| ```bonhomme_pendu.py``` | Le gabarit fourni, avec les trois méthodes complétées (Partie E) |

Dans les parties A à D, seul le module ```math``` peut être importé. Il est interdit d'utiliser ```statistics```, ```numpy``` ou toute autre
bibliothèque de calcul statistique.

La remise se fait via classroom50.org, le fait de faire une "push" vers votre dépôt effectue une remise. La dernière version à la date limite de remise sera corrigée.

## Unités et constantes
Toutes les grandeurs d'une planète sont exprimées **relativement à la Terre** (la Terre vaut donc 1), sauf mention contraire :

| Grandeur | Unité |
|---|---|
| Masse d'une planète | masses terrestres |
| Rayon d'une planète | rayons terrestres |
| Distance à l'étoile | UA (unité astronomique, 1 UA = distance Terre-Soleil) |
| Période orbitale | jours |
| Masse de l'étoile | masses solaires |
| Luminosité de l'étoile | luminosités solaires |

Valeurs de référence (Terre) à créer comme **attributs d'instance** de `Planete`, dans le constructeur :

```
self.gravite_terre = 9.81               # m/s²
self.densite_terre = 5.51               # g/cm³
self.vitesse_liberation_terre = 11.2    # km/s
```

### Formules à utiliser
Avec `M` la masse de la planète et `R` son rayon (en unités terrestres) :

```
Gravité de surface (m/s²)        : g = gravite_terre × M / R²
Densité moyenne (g/cm³)          : ρ = densite_terre × M / R³
Vitesse de libération (km/s)     : v = vitesse_liberation_terre × √(M / R)
```

Avec `a` la distance de la planète à son étoile (UA), `M★` la masse de l'étoile (masses solaires) et `L` sa luminosité
(luminosités solaires) :

```
Période théorique (3e loi de Kepler) : T (jours) = 365.25 × √(a³ / M★)
Limite interne de la zone habitable (UA) : d_int = √(L / 1.1)
Limite externe de la zone habitable (UA) : d_ext = √(L / 0.53)
```

### Classification d'une planète (selon son rayon)
| Rayon (rayons terrestres) | Type |
|---|---|
| R < 1.6 | ```Tellurique``` |
| 1.6 ≤ R < 6 | ```Géante de glace``` |
| R ≥ 6 | ```Géante gazeuse``` |

### Valeurs de test
Pour valider vos méthodes, voici quelques résultats attendus (arrondis à 2 décimales, sauf indication contraire) :

| Planète | Masse | Rayon | Distance | Période | Gravité | Densité | Vit. libération |
|---|---|---|---|---|---|---|---|
| Terre | 1 | 1 | 1 | 365.25 | 9.81 | 5.51 | 11.20 |
| Mars | 0.107 | 0.532 | 1.524 | 687 | 3.71 | 3.92 | 5.02 |

Pour un système autour d'une étoile de masse 1 et de luminosité 1 : la zone habitable s'étend de 0.95 UA à 1.37 UA et
la période théorique de Mars est d'environ 687.2 jours.

---

# Partie A : La classe `Planete` (30 points)

À implémenter dans le module ```planete.py```

1. (6 points) **Constructeur** : ```__init__(self, nom, masse, rayon, distance, periode)``` qui crée les 5 attributs (publics) de la planète. Les attributs portent le même nom que les paramètres : ```nom```, ```masse```, ```rayon```, ```distance``` et ```periode```.
2. (3 points) **Valeurs de référence** : le constructeur crée aussi les attributs d'instance ```gravite_terre```, ```densite_terre``` et ```vitesse_liberation_terre``` (voir valeurs plus haut). Aucune variable de classe n'est utilisée dans ce travail.
3. (3 points) Méthode ```gravite_surface()``` qui retourne la gravité de surface en m/s².
4. (3 points) Méthode ```densite()``` qui retourne la densité moyenne en g/cm³.
5. (3 points) Méthode ```vitesse_liberation()``` qui retourne la vitesse de libération en km/s.
6. (3 points) Méthode ```periode_annees()``` qui retourne la période orbitale de la planète en années terrestres (période en jours divisée par 365.25).
7. (4 points) Méthode ```classifier()``` qui retourne le type de la planète (```Tellurique```, ```Géante de glace``` ou ```Géante gazeuse```) selon le tableau de classification.
8. (5 points) Méthode ```__str__()``` qui retourne une chaîne (sans `print` dans la méthode) respectant exactement le format suivant :

```
Planète : x (y)
Masse et Rayon (terrestres) : x y
Distance (UA) et Période (jours) : x y
Gravité, Densité et Vitesse de libération : x m/s² y g/cm³ z km/s
```
où x, y et z sont les valeurs appropriées, **arrondies à 2 décimales** (la première ligne contient le nom et le type de la planète).

#### Exemple de résultat attendu pour `print(mars)` :
```
Planète : Mars (Tellurique)
Masse et Rayon (terrestres) : 0.11 0.53
Distance (UA) et Période (jours) : 1.52 687.00
Gravité, Densité et Vitesse de libération : 3.71 m/s² 3.92 g/cm³ 5.02 km/s
```

---

# Partie B : La classe `SystemeStellaire` (30 points)

À implémenter dans le module ```systeme.py```. Cette classe **contient** une liste d'objets `Planete` (composition).

1. (5 points) **Constructeur** : ```__init__(self, nom, masse_etoile, luminosite)```
   - Les attributs sont publics et portent le même nom que les paramètres : ```nom```, ```masse_etoile``` et ```luminosite```.
   - Le système est créé avec une liste de planètes vide, dans l'attribut ```planetes```.
2. (5 points) Méthode ```ajouter_planete(planete)``` qui ajoute une planète au système.
   - Une planète dont le nom existe déjà dans le système (sans tenir compte des majuscules/minuscules) est refusée.
   - La méthode retourne ```True``` si la planète a été ajoutée, ```False``` sinon.
3. (5 points) Méthode ```zone_habitable()``` qui retourne un tuple ```(limite_interne, limite_externe)``` en UA.
4. (5 points) Méthode ```planetes_habitables()``` qui retourne la **liste** des planètes du système qui sont :
   - situées dans la zone habitable (bornes incluses) **ET**
   - de type ```Tellurique```.
5. (5 points) Deux méthodes liées à la 3e loi de Kepler :
   - (3 points) ```periode_theorique(planete)``` : retourne la période théorique en jours de la planète autour de l'étoile du système.
   - (2 points) ```ecart_periode(planete)``` : retourne l'écart relatif en pourcentage entre la période mesurée et la période théorique : `|mesurée - théorique| / théorique × 100`.
6. (5 points) Méthode ```planetes_par_distance()``` qui retourne une **nouvelle liste** des planètes triées par distance croissante à l'étoile. La liste interne du système ne doit **pas** être modifiée (pas de `.sort()` sur l'attribut de l'objet).

---

# Partie C : Programme principal (20 points)

À implémenter dans le module ```main.py```

## Format d'entrée attendu

### L'étoile (à saisir une seule fois)
Message à afficher (exact) :

```Donnez les informations de l'étoile :```

Format d'une saisie valide :
```Nom : masse : luminosité```

#### Exemple valide (espaces avant/après les deux-points acceptés) :
```Soleil : 1 : 1```

### Les planètes (à saisir 5 fois)
Message à afficher (exact) :

```Donnez les informations de la planète X :```

où X est la séquence de la planète saisie : 1, 2, 3, 4, 5

### Format d'une saisie valide :
```Nom : masse : rayon : distance : période```

#### Exemples valides (espaces avant/après les deux-points acceptés) :
```Mars : 0.107 : 0.532 : 1.524 : 687```

```Terre:1:1:1:365.25```

#### Exemples invalides :
```Mars : 0.107 : 0.532 : 1.524``` (il manque un champ)

```Mars : 0.107 : 0.532 : 1.524 : 687 : 3``` (trop de champs)

```Mars : lourde : 0.532 : 1.524 : 687``` (valeur non numérique)

```Mars : -0.107 : 0.532 : 1.524 : 687``` (valeur négative ou nulle)

#### Remarques sur la saisie :
- Le nom est une chaîne; les autres champs doivent être convertis en nombres (float).
- Si la saisie n'a pas exactement le bon nombre de champs séparés par des deux-points, si une valeur n'est pas un nombre ou si une valeur est inférieure ou égale à 0, la saisie est refusée et **redemandée** (le programme ne doit jamais planter).
- La gestion des exceptions (```try```/```except```) n'est pas utilisée dans ce travail : validez les valeurs à l'aide de tests conditionnels et de méthodes de chaînes (par exemple ```isdigit()``` après avoir retiré le point décimal).
- Si le nom de la planète existe déjà dans le système, la saisie est également refusée et redemandée.
- Un message d'erreur compréhensible doit être affiché lors d'une saisie refusée.

## Fonctionnalités à implémenter (20 points)
1. (8 points) Saisir l'étoile, créer l'objet ```SystemeStellaire```, puis saisir et créer les 5 objets ```Planete``` et les ajouter au système, en respectant le format et la validation.
2. (3 points) Afficher toutes les planètes du système, de la plus proche à la plus éloignée de l'étoile, en utilisant le format de ```__str__()``` (une ligne vide entre chaque planète).
3. (3 points) Afficher la zone habitable du système, puis la liste des planètes potentiellement habitables (ou le message ```Aucune planète habitable.``` s'il n'y en a pas) :
```
Zone habitable : x UA à y UA
Planètes habitables : a, b
```
4. (6 points) Écrire une fonction qui calcule et affiche la **moyenne** et l'**écart-type** des gravités de surface des 5 planètes. Vous devez faire le calcul manuellement de l'écart-type (il est interdit d'utiliser ```stdev()``` ou ```pstdev()```). Pour rappel, l'écart-type (de population) utilise la formule suivante :

$$\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}\left(x_i - \bar{x}\right)^2}$$

où $x_i$ est la gravité de la planète $i$, $\bar{x}$ la moyenne des gravités et $N$ le nombre de planètes.

---

# Partie D : Qualité du code (5 points)

- (2 points) Le code est correctement commenté : nom et prénom des membres de l'équipe en en-tête de chaque module (y compris ```bonhomme_pendu.py```), description de chaque classe et de chaque méthode (docstring).
- (1 point) Les noms de variables, de méthodes et de classes sont clairs et respectent les conventions Python.
- (1 point) Chaque classe est définie dans son propre module et correctement importée dans ```main.py```.
- (1 point) Aucune variable globale; le code de test est protégé par ```if __name__ == "__main__":``` lorsque nécessaire (i.e. dans les modules autres que ``main.py``).
- Le non-respect des PEP-008 entraine la perte de points

---

# Partie E : Bonhomme pendu (15 points)

## Contexte
Vous devez implémenter la logique du jeu du bonhomme pendu. Le bonhomme pendu est un jeu où l'on cherche à deviner un mot
en essayant une lettre à chaque tour. Si la lettre n'appartient pas au mot à deviner, une partie du corps est ajoutée au bonhomme.
Vous n'avez aucune interaction avec l'usager à implémenter : une interface graphique vous est fournie.

## Mise en place
L'interface graphique est implémentée avec le package externe ```PySide6``` (bibliothèque C++ Qt). **Vous n'avez pas à comprendre ni à modifier ce code** : vous devez seulement compléter trois méthodes de la classe `BonhommePendu`.

Fichiers fournis (à placer dans le même dossier) :
- ```bonhomme_pendu.py``` : le gabarit
- ```mots.txt``` : la liste de mots du dictionnaire
- le dossier ```images/``` (```potence.png```, ```tete.png```, ```bravo.png```, ```perdant.png``` et ```icone_bp.png```)

Pour installer le package :
- assurez-vous d'avoir créé un environnement virtuel (venv)
- dans PyCharm, utiliser la vue *Python Packages*, rechercher *PySide6* et cliquer *install*

![installation PySide6](pyside6-install.png)

## Implémentation

Dans la classe `BonhommePendu` du fichier ```bonhomme_pendu.py```, vous devrez implémenter trois **méthodes** dont le gabarit vous est fourni. Vous ne pouvez pas changer le nom ni les arguments des méthodes, et vous ne devez modifier aucun autre code du fichier (sauf l'en-tête des auteurs).

### Méthodes à implémenter

```
def choisir_mot(self, mots_dictionnaire: list[str]) -> str:
```
- Remplacer le *pass* par votre implémentation.
- Cette méthode établit la liste des mots possibles et en retourne un au hasard.
- L'argument *mots_dictionnaire* est une liste de str contenant les mots du dictionnaire.
- Vous devez choisir au hasard parmi seulement les mots de 6 caractères ou plus.
- Les mots de la liste se terminent par le caractère ```"\n"``` : vous devez le supprimer avant de calculer la longueur et le mot retourné ne doit pas le contenir.

```
def tour_jeu(self, lettre: str, mot_a_deviner: str, lettres_utilisees: list, lettres_restantes: list, essais_restants: int):
```
- Remplacer le *pass* par votre implémentation.
- Cette méthode vérifie si la *lettre* appartient au *mot_a_deviner* et met à jour les listes passées en paramètres ainsi que le nombre d'*essais_restants*.
- Si la *lettre* n'appartient pas au *mot_a_deviner*, le nombre d'*essais_restants* doit être décrémenté de 1.
- La *lettre* doit être ajoutée à la liste *lettres_utilisees* et enlevée de la liste *lettres_restantes*. Ces deux listes sont partagées avec l'interface : vous devez les **modifier directement** (sans en créer de nouvelles).
- Vous devez construire la str qui sera affichée pour deviner le mot :
  - Si la lettre n'a pas été devinée, vous devez la remplacer par ```_```, sinon la lettre est affichée.
  - Il doit y avoir un espace entre chaque lettre du puzzle.
  - Ex. : si le mot à deviner est "CAISSE" et que la personne a essayé la lettre "S" après le début de la partie, le puzzle à construire serait :
    - ```_ _ _ S S _```
  - Si la personne essaie ensuite la lettre "A", le puzzle devient :
    - ```_ A _ S S _```
- La méthode doit retourner, dans cet ordre :
  - ```puzzle```
  - ```essais_restants```

```
def recommencer_partie(self):
```
- Cette méthode initialise les listes de lettres pour une nouvelle partie.
- Cette méthode doit retourner, dans cet ordre :
  - ```lettres_restantes``` : une liste de toutes les majuscules de A à Z. Vous devez la définir en utilisant une **liste en compréhension**.
  - ```lettres_utilisees``` : une liste vide.

### Exemple de l'interface
![exemple bonhomme](bp.png)

### Répartition des points (15 points)
| Méthode | Critère | Points |
|---|---|---|
| ```choisir_mot``` | Seuls les mots de 6 caractères ou plus (sans le ```"\n"```) sont considérés | 2 |
| | Choix au hasard et mot retourné sans le ```"\n"``` | 2 |
| ```tour_jeu``` | La lettre est ajoutée à ```lettres_utilisees``` et retirée de ```lettres_restantes``` | 2 |
| | Les essais restants sont décrémentés seulement si la lettre n'est pas dans le mot | 2 |
| | Le puzzle est construit correctement (lettres devinées, ```_``` et espaces) | 3 |
| | Les deux valeurs sont retournées dans le bon ordre | 1 |
| ```recommencer_partie``` | Liste de A à Z définie par une liste en compréhension | 2 |
| | Les deux listes sont retournées dans le bon ordre | 1 |
| | **Total** | **15** |

---

## Tests unitaires fournis
Des tests unitaires (module ```unittest```) vous sont fournis pour vérifier votre travail :

| Fichier de test | Vérifie |
|---|---|
| ```test_planete.py``` | Partie A |
| ```test_systeme.py``` | Partie B |
| ```test_main.py``` | Partie C (le test exécute votre ```main.py``` et lui envoie des saisies au clavier) |
| ```test_bonhomme_pendu.py``` | Partie E (nécessite que ```PySide6``` soit installé) |

Vous pouvez les exécuter directement depuis PyCharm ou alternativement utiliser la console et exécuter :

```
python -m unittest -v
```

On peut aussi exécuter un seul fichier, par exemple ```python -m unittest test_planete -v```.

Ces tests ne vérifient qu'une partie de ce qui est demandé (ils ne vérifient pas, par exemple, la qualité du code de la partie D, les commentaires ou l'interdiction d'utiliser ```stdev()```). Réussir tous les tests ne garantit pas la note maximale : relisez attentivement l'énoncé. Ne modifiez pas les fichiers de test.

---

## Contraintes d'exécution
- Exécuter l'ensemble des fonctionnalités de la partie C à l'exécution de ```main.py```.
- L'interaction utilisateur doit respecter les messages demandés; tout écart peut entraîner une pénalité.
- Le non-respect des consignes, une mauvaise interaction entre l'utilisateur et la machine (messages affichés non compréhensibles)
entraine une sanction systématique de la note tout en faisant abstraction de la logique du programme.

## Résumé de la notation

| Partie | Description | Points |
|---|---|---|
| A | Classe `Planete` | 30 |
| B | Classe `SystemeStellaire` | 30 |
| C | Programme principal | 20 |
| D | Qualité du code | 5 |
| E | Bonhomme pendu | 15 |
| **Total** | | **100** |
