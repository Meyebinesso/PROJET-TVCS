# Configuration settings
import cv2

INPUT_FOLDER = "video"
OUTPUT_FOLDER = "output"
MODEL_NAME = "yolov8s.pt"
CONFIDENCE_THRESHOLD = 0.4
IOU_THRESHOLD = 0.5

# Alert Zone (Normalized 0-1)
# Zone plus restreinte (Couloir central) pour éviter les fausses alertes
ALERT_ZONE_POLYGON_NORM = [
    [0.35, 0.2],  # Haut-Gauche
    [0.65, 0.2],  # Haut-Droite
    [0.65, 0.9],  # Bas-Droite
    [0.35, 0.9]   # Bas-Gauche
]

# Classes to alert on
ALERT_CLASSES = [0] # 0 is 'person' in COCO

# Translations (English -> Français)
CLASS_TRANSLATIONS = {
    "person": "Personne",
    "bicycle": "Velo",
    "car": "Voiture",
    "motorcycle": "Moto",
    "airplane": "Avion",
    "bus": "Bus",
    "train": "Train",
    "truck": "Camion",
    "boat": "Bateau",
    "traffic light": "Feu tricolore",
    "fire hydrant": "Borne incendie",
    "stop sign": "Panneau Stop",
    "parking meter": "Parcmetre",
    "bench": "Banc",
    "bird": "Oiseau",
    "cat": "Chat",
    "dog": "Chien",
    "horse": "Cheval",
    "sheep": "Mouton",
    "cow": "Vache",
    "elephant": "Elephant",
    "bear": "Ours",
    "zebra": "Zebre",
    "giraffe": "Girafe",
    "backpack": "Sac a dos",
    "umbrella": "Parapluie",
    "handbag": "Sac a main",
    "tie": "Cravate",
    "suitcase": "Valise",
    "frisbee": "Frisbee",
    "skis": "Skis",
    "snowboard": "Snowboard",
    "sports ball": "Ballon",
    "kite": "Cerf-volant",
    "baseball bat": "Batte de baseball",
    "baseball glove": "Gant de baseball",
    "skateboard": "Skateboard",
    "surfboard": "Planche de surf",
    "tennis racket": "Raquette de tennis",
    "bottle": "Bouteille",
    "wine glass": "Verre de vin",
    "cup": "Tasse",
    "fork": "Fourchette",
    "knife": "Couteau",
    "spoon": "Cuillere",
    "bowl": "Bol",
    "banana": "Banane",
    "apple": "Pomme",
    "sandwich": "Sandwich",
    "orange": "Orange",
    "broccoli": "Brocoli",
    "carrot": "Carotte",
    "hot dog": "Hot dog",
    "pizza": "Pizza",
    "donut": "Donut",
    "cake": "Gateau",
    "chair": "Chaise",
    "couch": "Canape",
    "potted plant": "Plante en pot",
    "bed": "Lit",
    "dining table": "Table a manger",
    "toilet": "Toilettes",
    "tv": "TV",
    "laptop": "Ordinateur portable",
    "mouse": "Souris",
    "remote": "Telecommande",
    "keyboard": "Clavier",
    "cell phone": "Telephone",
    "microwave": "Micro-ondes",
    "oven": "Four",
    "toaster": "Grille-pain",
    "sink": "Evier",
    "refrigerator": "Refrigerateur",
    "book": "Livre",
    "clock": "Horloge",
    "vase": "Vase",
    "scissors": "Ciseaux",
    "teddy bear": "Ours en peluche",
    "hair drier": "Seche-cheveux",
    "toothbrush": "Brosse a dents"
}

# Visuals
COLOR_ALERT = (0, 0, 255)
COLOR_NORMAL = (0, 255, 0)
COLOR_TEXT = (255, 255, 255)
