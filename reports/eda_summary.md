# MVTec AD — Synthèse de l'EDA et stratégie de modélisation

## 1. Objectif du projet

Développer un système de contrôle de conformité de pièces industrielles capable de détecter les anomalies à l'échelle de l'image et, lorsque le modèle le permet, de localiser les régions défectueuses. Les premières expérimentations porteront sur la catégorie `metal_nut`.

## 2. Récapitulatif des caractéristiques du dataset

MVTec AD contient 5 354 images d'observation, réparties en 15 catégories industrielles : 10 catégories d'objets et 5 catégories de textures. Le dossier `ground_truth` contient les masques de référence des anomalies du Test ; ces masques ne sont pas inclus dans le nombre d'images d'observation.

| Caractéristique | Valeur |
|---|---|
| Images d'observation | 5 354 |
| Masques d'anomalies | 1 258 |
| Fichiers recensés (images et masques) | 6 612 |
| Catégories | 15 |
| Objets | 10 |
| Textures | 5 |
| Format observé | PNG (`.png`) |
| Résolutions distinctes | 6 |
| Nombre de canaux | 1 ou 3, homogène au sein de chaque catégorie |

**Objets :** `bottle`, `cable`, `capsule`, `hazelnut`, `metal_nut`, `pill`, `screw`, `toothbrush`, `transistor`, `zipper`.

**Textures :** `carpet`, `grid`, `leather`, `tile`, `wood`.

### 2.1. Résolutions

| Résolution (pixels) | Catégories | Nombre de catégories |
|---|---|---:|
| 700 × 700 | `metal_nut` | 1 |
| 800 × 800 | `pill` | 1 |
| 840 × 840 | `tile` | 1 |
| 900 × 900 | `bottle` | 1 |
| 1000 × 1000 | `capsule` | 1 |
| 1024 × 1024 | `cable`, `carpet`, `grid`, `hazelnut`, `leather`, `screw`, `toothbrush`, `transistor`, `wood`, `zipper` | 10 |

![Dimensions des images par résolution](../output/02_data_quality/image_resolutions.png)

Les images sont toutes carrées. La résolution est homogène à l'intérieur de chaque catégorie, mais varie entre les catégories. 

### 2.2. Canaux

| Nombre de canaux | Catégories | Nombre d'images |
|---|---|---:|
| 1 (niveaux de gris) | `grid`, `screw`, `zipper` | 1 213 |
| 3 (couleur) | Les 12 autres catégories | 4 141 |

![Nombre de canaux par catégorie](../output/02_data_quality/image_channels.png)

Le mode natif de chaque catégorie sera conservé. Le nombre de canaux d'entrée et de sortie des modèles devra être configurable. La catégorie `metal_nut` possède trois canaux.

## 3. Synthèse de la répartition des images

### 3.1. Répartition globale officielle

| Ensemble | Nombre d'images | Pourcentage |
|---|---:|---:|
| Train | 3 629 | 67,78 % |
| Test | 1 725 | 32,22 % |
| **Total** | **5 354** | **100 %** |

Le Train officiel est constitué d'images normales selon le protocole du dataset. Le Test contient des images normales et anormales.

![Répartition Train/Test](../output/01_dataset_overview/train_test_distribution.png)

### 3.2. Répartition par catégorie

Les effectifs ci-dessous sont ceux des ensembles officiels, avant création de la validation.

| Catégorie | Train | Test normal | Test anormal | Test total | Total | Types de défauts |
|---|---:|---:|---:|---:|---:|---:|
| bottle | 209 | 20 | 63 | 83 | 292 | 3 |
| cable | 224 | 58 | 92 | 150 | 374 | 8 |
| capsule | 219 | 23 | 109 | 132 | 351 | 5 |
| carpet | 280 | 28 | 89 | 117 | 397 | 5 |
| grid | 264 | 21 | 57 | 78 | 342 | 5 |
| hazelnut | 391 | 40 | 70 | 110 | 501 | 4 |
| leather | 245 | 32 | 92 | 124 | 369 | 5 |
| metal_nut | 220 | 22 | 93 | 115 | 335 | 4 |
| pill | 267 | 26 | 141 | 167 | 434 | 7 |
| screw | 320 | 41 | 119 | 160 | 480 | 5 |
| tile | 230 | 33 | 84 | 117 | 347 | 5 |
| toothbrush | 60 | 12 | 30 | 42 | 102 | 1 |
| transistor | 213 | 60 | 40 | 100 | 313 | 4 |
| wood | 247 | 19 | 60 | 79 | 326 | 5 |
| zipper | 240 | 32 | 119 | 151 | 391 | 7 |
| **Total** | **3 629** | **467** | **1 258** | **1 725** | **5 354** | **73** |

![Nombre d'images par catégorie](../output/01_dataset_overview/image_counts.png)

Les effectifs sont hétérogènes : `hazelnut` est la catégorie la plus représentée (501 images), tandis que `toothbrush` est la moins représentée (102 images). Le nombre de types de défauts varie de 1 à 8 selon la catégorie.

### 3.3. Répartition normal/anormal dans le Test

| Statut | Nombre d'images | Pourcentage |
|---|---:|---:|
| Normal | 467 | 27,07 % |
| Anormal | 1 258 | 72,93 % |
| **Total** | **1 725** | **100 %** |

![Répartition normal/anormal du Test](../output/01_dataset_overview/test_normal_anomalous_distribution.png)

Les anomalies sont majoritaires dans le Test global et dans 14 des 15 catégories. `transistor` constitue l'exception, avec 60 % d'images normales. 

## 4. Synthèse de la qualité des données

Les résultats suivants proviennent des sorties enregistrées dans `02_data_quality.ipynb`.

| Contrôle | Résultat observé |
|---|---|
| Images et masques illisibles | 0 fichier signalé |
| Fichiers de taille nulle | 0 fichier signalé |
| Format des fichiers | 6 612 fichiers recensés dans le tableau des formats ; PNG observé dans l'extrait affiché |
| Doublons exacts (SHA-256) | 0 groupe d'images signalé |
| Doublons exacts Train/Test | 0 groupe signalé |
| Dimensions des images | 6 résolutions ; aucune variation au sein d'une catégorie |
| Nombre de canaux | 1 ou 3 ; aucune variation au sein d'une catégorie |
| Masques manquants | 0 selon le résultat de correspondance : 1 258 paires attendues et 1 258 paires uniques existantes |
| Masques orphelins | 0 masque signalé |
| Correspondances image/masque ambiguës | 0 paire signalée |
| Dimensions image/masque incompatibles | 0 paire signalée |
| Masques non binaires | 0 masque signalé |
| Masques sans pixel d'anomalie | 0 masque signalé |

**Conclusion :** aucun défaut d'intégrité n'est signalé par les contrôles exécutés dont les résultats sont disponibles. Aucun nettoyage ou retrait d'image n'est donc prévu à ce stade. Les données brutes seront conservées intactes.


## 5. Périmètre des premières expérimentations : Metal Nut

La catégorie `metal_nut` est retenue pour construire et valider le premier pipeline. Sa résolution native de 700 × 700 pixels est la plus faible du dataset, ce qui limite relativement le coût de calcul tout en conservant l'intégralité des images. Elle dispose de 220 images normales dans le Train officiel et de quatre types de défauts.

| Caractéristique | Valeur |
|---|---|
| Famille | Objet |
| Résolution native | 700 × 700 |
| Canaux | 3 (couleur) |
| Train officiel | 220 images normales |
| Test normal | 22 images |
| Test anormal | 93 images |
| Total | 335 images |
| Proportion anormale dans le Test | 80,87 % |
| Types de défauts | `bent`, `color`, `flip`, `scratch` |

## 6. Stratégie de préparation des données

### 6.1. Séparation des sources et effectifs attendus

Le notebook prépare **2 000 images normales par catégorie**, dont **1 800 pour l’entraînement et 200 pour la validation**. Les originaux redimensionnés sont inclus dans ces effectifs. Les données brutes restent intactes.

La séparation précède l’augmentation. Dans chaque catégorie, le notebook trie les chemins de `train/good/` et utilise la méthode `sample` de `random.Random` pour tirer sans remise 10 % des originaux destinés à la validation. Le nombre retenu est arrondi à l’entier le plus proche, avec les demi-unités arrondies vers le haut. La graine `42` est associée au nom de la catégorie pour reproduire le tirage du notebook initial. Chaque variante reste dans le même ensemble que son original.

| Ensemble | Sources normales | Variantes à créer | Images normales attendues |
|---|---:|---:|---:|
| Entraînement | 3 266 | 23 734 | 27 000 |
| Validation | 363 | 2 637 | 3 000 |
| **Total des 15 catégories** | **3 629** | **26 371** | **30 000** |

Le Test officiel conserve ses 467 images normales et ses 1 258 images défectueuses. Il ne contribue ni au tirage ni à l’augmentation. Après traitement, le jeu complet doit contenir **31 725 images d’observation** et **1 258 masques**. Les effectifs des sections 2 à 5 décrivent toujours les fichiers bruts.

#### Exemple de la catégorie `metal_nut`

| Ensemble | Images sources | Variantes à créer | Images finales |
|---|---:|---:|---:|
| Entraînement | 198 | 1 602 | 1 800 |
| Validation | 22 | 178 | 200 |
| Test normal | 22 | 0 | 22 |
| Test défectueux | 93 | 0 | 93 |

Les 200 images de validation de cette catégorie proviennent de **22 prises de vue originales**. Pour mesurer les fausses alertes sur les prises de vue réelles, on peut sélectionner les 22 fichiers sans suffixe d’augmentation. Les 178 variantes servent alors à examiner la sensibilité du modèle à l’éclairage. Les compter comme des observations indépendantes surestimerait la diversité de la validation.

### 6.2. Résolution et transformations

| Côté de l’image brute | Résolution de sortie | Catégories |
|---|---|---|
| Moins de 900 pixels | 512 × 512 | `metal_nut`, `pill`, `tile` |
| 900 pixels ou plus | 1 024 × 1 024 | Les 12 autres catégories, dont `bottle` (900 × 900) |

Le modèle reçoit des images entières. Le redimensionnement utilise le filtre Lanczos et conserve le mode d’origine, en niveaux de gris ou en RVB. Agrandir une image de 900 à 1 024 pixels ne crée aucun détail d’acquisition supplémentaire. La standardisation prévue pour le modèle reste une opération de chargement, distincte de l’export des PNG.

Pour chaque ensemble, le notebook répartit les variantes entre les sources avec un écart maximal d’une variante par source. Chaque transformation repart de l’original redimensionné. Les réglages initiaux font varier le contraste de ±5 % autour du niveau 127,5 et la luminosité de ±8 niveaux sur 255. Ces deux paramètres sont modifiables dans la cellule de configuration. L’absence de retournement évite notamment de simuler le défaut `flip` de la catégorie `metal_nut`.

Les images du Test conservent leurs noms et leurs types de défauts. Chaque masque suit la résolution de l’image correspondante, avec interpolation au plus proche voisin et valeurs binaires 0 et 255. Le traitement signale les masques manquants, orphelins, mal alignés ou vides après redimensionnement.

### 6.3. Organisation des fichiers

Le notebook lit `data/raw/mvtec_anomaly_detection/` et écrit dans `data/processed/mvtec_anomaly_detection/`. Le dossier de chaque catégorie contient les sous-dossiers suivants.

| Chemin dans une catégorie | Contenu |
|---|---|
| `train/good/` | 1 800 images conformes |
| `validation/good/` | 200 images conformes |
| `test/good/` | Images conformes du Test |
| `test/<défaut>/` | Images défectueuses du Test |
| `ground_truth/<défaut>/` | Masques associés aux défauts |

Le répertoire indique directement l’ensemble d’appartenance. Le fichier `007__aug_001.png` est la première variante de `007.png` dans la même catégorie. Ce nom permet de retrouver la source et de contrôler le découpage sans produire de fichier CSV.

## 7. Stratégie de modélisation

Les deux modèles seront implémentés et entraînés à partir d'une initialisation aléatoire, exclusivement sur les images normales du Train.

### 7.1. Premier modèle : AnoGAN

AnoGAN (Anomaly Detection with Generative Adversarial Networks) constituera le premier modèle expérimenté. Un GAN apprendra la distribution des images normales. Lors de l'inférence, une optimisation dans l'espace latent recherchera une image générée proche de l'image observée. Le score d'anomalie pourra combiner une erreur de reconstruction et une différence de caractéristiques extraites par le discriminateur.

### 7.2. Second modèle : VAE

Le Variational Autoencoder (VAE) constituera le deuxième modèle expérimenté. L'encodeur apprendra une représentation probabiliste des images normales, tandis que le décodeur reconstruira les entrées à partir de l'espace latent. L'entraînement reposera sur une fonction de perte combinant un terme de reconstruction et une régularisation KL. La définition exacte du score d'anomalie sera arrêtée lors du développement du modèle.

## 8. Exécution et reprise du prétraitement

### 8.1. Choisir les catégories

La dernière cellule de `03_preprocessing.ipynb` appelle `preprocess_dataset(["metal_nut"])`. L’exécution complète du notebook commence donc par les écrous seuls. Les cellules précédentes définissent les paramètres et les fonctions.

| Appel | Effet |
|---|---|
| `preprocess_dataset(["metal_nut"])` | Prépare ou vérifie uniquement les écrous |
| `preprocess_dataset(["metal_nut", "bottle"])` | Limite le traitement aux deux catégories indiquées |
| `preprocess_dataset()` | Parcourt toutes les catégories et génère celles qui manquent |
| `preprocess_dataset(["metal_nut"], force=True)` | Régénère les écrous en conservant les autres catégories |
| `preprocess_dataset(force=True)` | Régénère toutes les catégories |




## 9. Récapitulatif des décisions

| Élément | Décision retenue |
|---|---|
| Première catégorie | `metal_nut` |
| Apprentissage | 1 800 images conformes par catégorie |
| Validation | 200 images conformes par catégorie, issues de sources réservées avant augmentation |
| Test | Composition officielle conservée, sans augmentation |
| Résolution | 512 × 512 en dessous de 900 pixels de côté, 1 024 × 1 024 à partir de 900 |
| Mode colorimétrique | Mode natif |
| Normalisation | Standardisation prévue au chargement pour le modèle |
| Unité d’entrée | Image entière |
| Augmentation | Variations modérées de luminosité et de contraste |
| Traçabilité | Dossiers distincts et identifiant de la source dans le nom des variantes |
| Premier modèle | AnoGAN |
| Second modèle | VAE |

## Sources internes et traçabilité

- `notebooks/EDA/01_dataset_overview.ipynb` fournit les catégories, types de défauts, effectifs et répartitions.
- `notebooks/EDA/02_data_quality.ipynb` documente l’intégrité des fichiers, les doublons, les dimensions, les canaux et les masques.
- `03_preprocessing.ipynb` définit le tirage, les transformations, l’export et les contrôles du jeu préparé.
- Les figures de l’EDA sont enregistrées dans `output/01_dataset_overview/` et `output/02_data_quality/`. Les liens relatifs supposent que ce rapport se trouve dans `reports/`.
