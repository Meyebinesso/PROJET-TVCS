from ultralytics import YOLO
from collections import defaultdict
from .config import CONFIDENCE_THRESHOLD, IOU_THRESHOLD

class ObjectTracker:
    def __init__(self, model_path):
        print(f"Chargement du modèle {model_path} pour le tracking...")
        self.model = YOLO(model_path)
        self.track_history = defaultdict(lambda: [])
    
    def process_frame(self, frame):
        # Run YOLOv8 tracking
        # persist=True ensures IDs persist between frames
        # imgsz=640 forces standard inference size (faster than full HD)
        results = self.model.track(frame, persist=True, conf=CONFIDENCE_THRESHOLD, iou=IOU_THRESHOLD, imgsz=640, verbose=False)
        
        # Store trajectories
        if results[0].boxes is not None and results[0].boxes.id is not None:
             ids = results[0].boxes.id.cpu().numpy().astype(int)
             boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
             
             for track_id, box in zip(ids, boxes):
                 x1, y1, x2, y2 = box
                 center_x = int((x1 + x2) / 2)
                 center_y = int(y2) # Foot position for better ground tracking
                 
                 self.track_history[track_id].append((center_x, center_y))
                 # Keep only last 30 points to avoid clutter
                 if len(self.track_history[track_id]) > 30:
                     self.track_history[track_id].pop(0)
                     
        return results[0]
