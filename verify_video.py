import cv2
import os

OUTPUT_FOLDER = "output"
VIDEO_NAME = "annotated_CAMERA_DEBUT_COULOIR_DROIT.mp4" # La vidéo qui pose problème

def verify():
    path = os.path.join(OUTPUT_FOLDER, VIDEO_NAME)
    if not os.path.exists(path):
        print(f"Fichier non trouvé: {path}")
        return

    print(f"Vérification de : {path}")
    cap = cv2.VideoCapture(path)
    
    if not cap.isOpened():
        print("ERREUR CRITIQUE: OpenCV ne peut pas ouvrir la vidéo. Le fichier est probablement corrompu ou l'en-tête est vide.")
    else:
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        print(f"SUCCÈS: La vidéo est lisible par le code.")
        print(f" - Frames: {frame_count}")
        print(f" - Resolution: {width}x{height}")
        print(" -> Si VLC ne la lit pas, c'est juste un problème de Codec (format). On pourra la convertir.")

    cap.release()

if __name__ == "__main__":
    verify()
