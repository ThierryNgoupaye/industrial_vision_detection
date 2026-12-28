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

### 6.1. Train / Validation / Test

La validation sera constituée de **10 % du Train officiel de chaque catégorie**. Les 90 % restants seront utilisés pour l'apprentissage.
Pour `metal_nut`, la répartition est la suivante :

| Ensemble final | Images normales | Images anormales | Total |
|---|---:|---:|---:|
| Train | 198 | 0 | 198 |
| Validation | 22 | 0 | 22 |
| Test | 22 | 93 | 115 |
| **Total** | **242** | **93** | **335** |


### 6.2. Preprocessing retenu

| Composant | Décision |
|---|---|
| Redimensionnement | Aucun ; résolution native |
| Mode des images | Mode d'origine, sans conversion RGB/grayscale systématique |
| Normalisation | Standardisation : moyenne 0, écart-type 1 |
| Entrée du modèle | Image entière (Full Image) |
| Cropping / patches | Aucun |
| Data augmentation | Aucune |
| Masques | Conservation des dimensions et valeurs binaires ; utilisés pour l'évaluation |
| Données brutes | Inchangées |


## 7. Stratégie de modélisation

Les deux modèles seront implémentés et entraînés à partir d'une initialisation aléatoire, exclusivement sur les images normales du Train.

### 7.1. Premier modèle : AnoGAN

AnoGAN (Anomaly Detection with Generative Adversarial Networks) constituera le premier modèle expérimenté. Un GAN apprendra la distribution des images normales. Lors de l'inférence, une optimisation dans l'espace latent recherchera une image générée proche de l'image observée. Le score d'anomalie pourra combiner une erreur de reconstruction et une différence de caractéristiques extraites par le discriminateur.

### 7.2. Second modèle : VAE

Le Variational Autoencoder (VAE) constituera le deuxième modèle expérimenté. L'encodeur apprendra une représentation probabiliste des images normales, tandis que le décodeur reconstruira les entrées à partir de l'espace latent. L'entraînement reposera sur une fonction de perte combinant un terme de reconstruction et une régularisation KL. La définition exacte du score d'anomalie sera arrêtée lors du développement du modèle.



## 9. Récapitulatif des décisions

| Élément | Décision retenue |
|---|---|
| Première catégorie | `metal_nut` |
| Apprentissage | Détection d'anomalies à partir d'images normales |
| Validation | 10 % du Train officiel, pour chaque catégorie |
| Test | Test officiel inchangé |
| Résolution | Native, aucun redimensionnement |
| Mode colorimétrique | Mode natif |
| Normalisation | Centrée en 0, écart-type 1 |
| Unité d'entrée | Image entière |
| Data augmentation | Aucune |
| Premier modèle | AnoGAN |
| Second modèle | VAE |


## Sources internes et traçabilité

- `notebooks/01_dataset_overview.ipynb` — sorties enregistrées : catégories, types de défauts, effectifs et répartitions.
- `notebooks/02_data_quality.ipynb` — sorties enregistrées : intégrité des fichiers, doublons, dimensions, canaux et masques.
- Figures exportées dans `output/01_dataset_overview/` et `output/02_data_quality/` ; les liens relatifs de ce document supposent son emplacement dans `docs/`.


