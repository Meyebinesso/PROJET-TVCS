
import cv2
import os
import time

# =================CONFIGURATION DEMO=================
# Le fichier annoté généré par main.py
#DEMO_VIDEO_FILE = "output/annotated_CAMERA_HALL_PORTE_GAUCHE.mp4"
#DEMO_VIDEO_FILE ="output/annotated_CAMERA_DEVANTURE_PORTE_ENTREE.mp4"
DEMO_VIDEO_FILE ="output/annotated_CAMERA_ESCALIER_DEBUT_COULOIR_GAUCHE.mp4" 
TARGET_FPS = 30 # Pour forcer la fluidité si nécessaire
# ====================================================

def run_demo():
    print("--- MODE DÉMONSTRATION (LECTURE SEULE) ---")
    print(f"Lecture du fichier pré-calculé : {DEMO_VIDEO_FILE}")
    print("Appuyez sur la touche 'q' pour quitter la démo.")

    if not os.path.exists(DEMO_VIDEO_FILE):
        print(f"ERREUR : Le fichier {DEMO_VIDEO_FILE} n'existe pas encore.")
        print("Veuillez attendre que 'main.py' ait fini de le générer.")
        return

    cap = cv2.VideoCapture(DEMO_VIDEO_FILE)
    
    if not cap.isOpened():
         print("ERREUR: Impossible d'ouvrir le fichier vidéo.")
         return

    # Window Setup
    window_name = "DEMO PROJET VISION (Resultat Final)"
    cv2.namedWindow(window_name, cv2.WINDOW_GUI_NORMAL)
    
    # Resize window to fit screen (Max height 800)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps == 0: fps = 30
    
    MAX_H = 800
    if height > MAX_H:
        scale = MAX_H / height
        cv2.resizeWindow(window_name, int(width * scale), int(height * scale))
    else:
        cv2.resizeWindow(window_name, width, height)

    frame_delay = int(1000 / fps)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Fin de la vidéo. Relecture en boucle.")
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
            
        cv2.imshow(window_name, frame)
        
        # Respecter le FPS original pour que ce soit "naturel"
        if cv2.waitKey(frame_delay) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_demo()
