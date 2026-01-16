import cv2
import os
from ultralytics import YOLO

def export_info():
    print("--- GÉNÉRATION DES DÉTAILS TECHNIQUES ---")
    
    output_file = "DETAILS_TECHNIQUES.txt"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        # 1. ARCHITECTURE DU MODÈLE (RESEAU DE NEURONES)
        f.write("=== 1. ARCHITECTURE DU RÉSEAU DE NEURONES (YOLOv8) ===\n")
        f.write("Modèle utilisé : yolov8n.pt\n\n")
        
        try:
            model = YOLO("yolov8n.pt")
            # Capture the detailed string representation of the PyTorch model
            f.write(str(model.model)) 
        except Exception as e:
            f.write(f"Erreur lors du chargement du modèle : {e}")
            
        f.write("\n\n" + "="*50 + "\n\n")
        
        # 2. CARACTÉRISTIQUES DES VIDÉOS
        f.write("=== 2. CARACTÉRISTIQUES DES VIDÉOS (ARCHITECTURE DU DATASET) ===\n")
        video_dir = "video"
        if os.path.exists(video_dir):
            files = [n for n in os.listdir(video_dir) if n.endswith(('.mp4', '.avi', '.mkv', '.MP4'))]
            for file in files:
                path = os.path.join(video_dir, file)
                cap = cv2.VideoCapture(path)
                if cap.isOpened():
                    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                    fps = cap.get(cv2.CAP_PROP_FPS)
                    count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                    duration = count / fps if fps else 0
                    
                    f.write(f"Vidéo : {file}\n")
                    f.write(f"  - Résolution : {width}x{height}\n")
                    f.write(f"  - FPS : {fps:.2f}\n")
                    f.write(f"  - Durée : {duration:.2f} secondes\n")
                    f.write(f"  - Nombre de frames : {count}\n")
                    f.write("-" * 20 + "\n")
                cap.release()
        else:
            f.write("Dossier 'video/' non trouvé.\n")

    print(f"Fichier généré : {output_file}")
    print("Ouvrez-le pour voir toutes les couches du réseau et les infos des vidéos.")

if __name__ == "__main__":
    export_info()
