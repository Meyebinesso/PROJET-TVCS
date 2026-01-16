# Système de Vidéosurveillance Intelligent (Projet TVCS)

Ce projet implémente un système complet d'analyse vidéo assistée par ordinateur, capable de détecter des objets, de surveiller des zones d'exclusion et de générer des statistiques détaillées sur les flux vidéos.

## Fonctionnalités Principales

1.  **Détection d'Objets (YOLOv8)** : Détection en temps réel de multiples classes (Personnes, Sacs, Véhicules, etc.).
2.  **Surveillance de Zone (Geofencing)** : Définition de zones d'alerte polygonales (ex: détection d'intrusion dans un couloir ou devant une porte).
3.  **Tableau de Bord Visuel** : Affichage en surimpression (Overlay) des compteurs et statuts d'alerte directement sur la vidéo.
4.  **Rapports Automatisés** : Génération de fichiers CSV contenant les données image par image.
5.  **Analyse de Données** : Notebook Jupyter dédié pour visualiser les courbes d'activité et les statistiques d'intrusion.

## 📂 Structure du Projet

*   **`main.py`** : ⚙️ **Moteur Principal**. Traite les vidéos du dossier `video/`, applique les détections et génère les résultats dans `output/`.
*   **`demo.py`** : 📺 **Lecteur de Démo**. Permet de lire les vidéos annotées de manière fluide pour la présentation.
*   **`statistiques_video.ipynb`** : 📊 **Outil d'Analyse**. Notebook Jupyter qui scanne les rapports CSV et génère des graphiques (Barres, Courbes, Camemberts).
*   **`modules/`** : Contient la logique interne (`detector.py` pour YOLO, `visualizer.py` pour l'affichage, `reporter.py` pour les CSV).
*   **`output/`** : Dossier de destination des résultats (Vidéos MP4 annotées + Rapports CSV).

## 🛠️ Installation

Assurez-vous d'avoir Python installé (3.8+).

1.  **Installer les dépendances** :
    ```bash
    pip install ultralytics opencv-python pandas matplotlib seaborn notebook
    ```
2.  **Modèle YOLO** : Le modèle `yolov8s.pt` sera téléchargé automatiquement au premier lancement.

## 📖 Guide d'Utilisation

### Étape 1 : Traitement Vidéo
Placez vos vidéos sources dans le dossier `video/`.
Lancez le script principal :
```bash
python main.py
```
> _Ceci va traiter toutes les vidéos, générer les fichiers `.mp4` annotés et les fichiers `.csv` dans le dossier `output/`._

### Étape 2 : Visualisation (Démo)
Pour présenter le résultat final de manière fluide :
1.  Ouvrez `demo.py`.
2.  Vérifiez la ligne `DEMO_VIDEO_FILE = ...` pour choisir la vidéo à lire.
3.  Lancez :
    ```bash
    python demo.py
    ```

### Étape 3 : Analyse Statistique
Pour voir les graphiques et analyser les données (classes détectées, pics d'activité) :
1.  Ouvrez le fichier **`statistiques_video.ipynb`** dans VS Code ou Jupyter.
2.  Cliquez sur le bouton **"Run All"** (ou exécutez les cellules une par une).
3.  Les graphiques apparaîtront automatiquement pour chaque vidéo traitée.

## ⚙️ Configuration
Vous pouvez ajuster les paramètres dans `modules/config.py` :
*   **Seuils de confiance** (`CONFIDENCE_THRESHOLD`).
*   **Zones d'alerte** (`ALERT_ZONE_POLYGON_NORM`).
*   **Traductions** des classes (Anglais -> Français).

---
*Projet réalisé dans le cadre du cours de Vision par Ordinateur.*
