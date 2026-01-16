import cv2
import os
import time
import numpy as np
from modules.config import INPUT_FOLDER, OUTPUT_FOLDER, MODEL_NAME, ALERT_ZONE_POLYGON_NORM
from modules.tracker import ObjectTracker
from modules.visualizer import Visualizer
from modules.reporter import Reporter

def main():
    # Setup directories
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
        
    # Check input
    if not os.path.exists(INPUT_FOLDER):
        print(f"ERREUR: Le dossier '{INPUT_FOLDER}' n'existe pas. Veuillez le créer et y mettre les vidéos.")
        return

    # Initialize Modules
    # Using small model + standard 640px size for best CPU performance
    tracker = ObjectTracker(MODEL_NAME)
    visualizer = Visualizer()
    reporter = Reporter(OUTPUT_FOLDER)

    # Get Videos
    video_files = ["CAMERA_HALL_PORTE_GAUCHE.mp4"]
    print(f"Vidéos trouvées : {len(video_files)}")

    for video_file in video_files:
        video_path = os.path.join(INPUT_FOLDER, video_file)
        output_video_path = os.path.join(OUTPUT_FOLDER, "annotated_" + video_file)
        
        # Check if already processed to allow resuming
        # if os.path.exists(output_video_path):
        #    print(f"Déjà traité (ignoré) : {video_file}")
        #    continue
        
        print(f"\nTraitement de : {video_file}...")
        
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"Erreur: Impossible d'ouvrir {video_file}")
            continue

        # Video Properties
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Init Writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

        # Prepare Alert Polygon (Pixel Coordinates)
        alert_polygon = np.array([
            [int(p[0] * width), int(p[1] * height)] for p in ALERT_ZONE_POLYGON_NORM
        ], np.int32).reshape((-1, 1, 2))

        # Process Loop
        frame_count = 0
        report_data = [] # To store rows for CSV
        start_time = time.time()
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            frame_count += 1
            
            # 1. Detection & Tracking
            result = tracker.process_frame(frame)
            
            # 2. Visuals: Draw Tracks, Boxes & Check Zone
            # This function now handles drawing and returns True if alert is active
            is_alert = visualizer.draw_tracks_and_boxes(frame, result, tracker.track_history, alert_polygon)
            
            # 3. Draw Zone
            visualizer.draw_alert_zone(frame, alert_polygon, is_alert)
            
            # 4. Draw Dashboard
            num_objects = len(result.boxes) if result.boxes is not None else 0
            stats = {
                "video_name": video_file,
                "object_count": num_objects,
                "alert_count": "ACTIF" if is_alert else "INACTIF",
                "fps": frame_count / (time.time() - start_time) if frame_count > 0 else 0
            }
            visualizer.draw_dashboard(frame, stats)
            
            # 5. Collect Data for Report
            # Count per class (with Translation)
            from modules.config import CLASS_TRANSLATIONS
            
            class_counts = {}
            translated_names = [] # For visualizer mapping if needed later, but here we just need counts
            
            if result.boxes is not None:
                for c in result.boxes.cls.cpu().numpy().astype(int):
                    eng_name = result.names[c]
                    fr_name = CLASS_TRANSLATIONS.get(eng_name, eng_name) # Translate
                    class_counts[fr_name] = class_counts.get(fr_name, 0) + 1

            report_data.append({
                "frame": frame_count,
                "timestamp": frame_count / fps if fps else 0,
                "num_objects": num_objects,
                "alert_active": 1 if is_alert else 0,
                "class_counts": class_counts
            })

            # Save frame
            out.write(frame)
            
            # --- LIVE DISPLAY DISABLED ---
            # display_frame = cv2.resize(frame, (1024, int(1024 / width * height)))
            # cv2.imshow("TRAITEMENT EN COURS - PROJET VISION", display_frame)
            # if cv2.waitKey(1) & 0xFF == ord('q'):
            #    print("Interruption utilisateur...")
            #    break
            
            if frame_count % 50 == 0:
                print(f"Progress: {frame_count}/{total_frames} frames", flush=True)

        # Cleanup
        cap.release()
        out.release()
        
        # Save CSV Report
        reporter.save_video_report(video_file, report_data)
        
        print(f"Terminé : {output_video_path}")

    print("\n--- Traitement complet terminé ---")

if __name__ == "__main__":
    main()
