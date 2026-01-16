# Architecture du Système de Vidéosurveillance

Ce document décrit l'architecture du réseau de caméras (Topologie) et le flux de traitement des données vidéo (Pipeline).

## 1. Topologie du Réseau de Vidéosurveillance (Architecture Physique)

Le système est composé d'un réseau de **11 caméras** positionnées pour couvrir les zones critiques du bâtiment (Couloirs et Entrées).

### Schéma de positionnement des 11 Caméras (Topologie Réelle) :

```mermaid
graph TD
    %% Zone Extérieure
    subgraph EXTERIEUR [Zone Extérieure]
        EXT1[DEVANTURE_PORTE_ENTREE]
        EXT2[DEVANTURE_SOUS_ARBRE]
    end

    %% Zone Entrée / Hall
    subgraph HALL [Zone Hall d'Accueil]
        HALL_MAIN[HALL_PORTE_ENTREE]
        HALL_D[HALL_PORTE_DROITE]
        HALL_G[HALL_PORTE_GAUCHE]
    end

    %% Aile Droite
    subgraph AILE_DROITE [Aile Droite]
        CD_DEBUT[DEBUT_COULOIR_DROIT] --> CD_FIN[FIN_COULOIR_DROIT]
    end

    %% Aile Gauche (Sur plusieurs niveaux)
    subgraph AILE_GAUCHE [Aile Gauche]
        CG_ESC[ESCALIER_DEBUT_COULOIR]
        CG_REZ1[FIN_COULOIR_REZ_P1] --> CG_REZ2[FIN_COULOIR_REZ_P2]
        CG_ETAGE[FIN_COULOIR_ETAGE_1]
    end

    %% Flux Logique
    EXT1 --> HALL_MAIN
    EXT2 --> HALL_MAIN
    HALL_D --> AILE_DROITE
    HALL_G --> AILE_GAUCHE
```

**Description du Maillage :**
1.  **Périmètre Extérieur** : Deux caméras (`DEVANTURE`) sécurisent les approches et la zone sous les arbres.
2.  **Zone Tampon (Hall)** : Le `HALL` agit comme un nœud central de distribution avec 3 vues (Entrée, Porte Droite vers l'aile droite, Porte Gauche vers l'aile gauche).
3.  **Surveillance de Circulation (Couloirs)** :
    *   **Aile Droite** : Couverture linéaire du début à la fin.
    *   **Aile Gauche** : Couverture complexe incluant les escaliers d'accès et une segmentation du Rez-de-Chaussée (Partie 1 & 2) ainsi que l'Étage 1.

---

## 2. Architecture du Pipeline de Traitement (Flux de Données)

L'architecture logicielle permettant d'analyser ce réseau de vidéos suit le schéma séquentiel suivant :

```mermaid
flowchart LR
    A[Source Vidéo (.mp4)] -->|Décodage| B(Module de Lecture)
    B -->|Frame Brute| C{Détection YOLOv8}
    
    subgraph CŒUR_IA [Moteur d'Analyse]
        C -->|Obest & Classes| D[Suivi (Tracking BoT-SORT)]
        D -->|ID Unique + Position| E[Logique d'Alerte]
    end
    
    E -->|Si dans Zone| F[Alerte Visuelle & Sonore]
    E -->|Stats| G[Tableau de Bord]
    
    F --> H[Rendu Final (.mp4)]
    G --> I[Rapport CSV]
```

1.  **Acquisition** : Lecture séquentielle des fichiers du réseau de caméras.
2.  **Inférence** : Passage dans le réseau de neurones (Backbone -> Head) pour localisation.
3.  **Tracking** : Association temporelle (associer la personne de l'image T à celle de l'image T+1).
4.  **Décision** : Vérification géométrique (Point dans Polygone) pour l'alerte.
5.  **Restitution** : Encodage de la vidéo annotée et génération des statistiques.
