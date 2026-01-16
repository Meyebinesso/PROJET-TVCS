import cv2
import numpy as np
from .config import COLOR_ALERT, COLOR_NORMAL, COLOR_TEXT, ALERT_CLASSES

class Visualizer:
    def __init__(self):
        pass

    def draw_alert_zone(self, frame, polygon, is_alert):
        color = COLOR_ALERT if is_alert else COLOR_NORMAL
        
        # Draw polygon lines
        cv2.polylines(frame, [polygon], isClosed=True, color=color, thickness=2)
        
        # Semi-transparent fill
        overlay = frame.copy()
        cv2.fillPoly(overlay, [polygon], color)
        cv2.addWeighted(overlay, 0.2, frame, 0.8, 0, frame)
        
        if is_alert:
            # Handle shape (N, 1, 2) -> Get first point
            p0 = polygon[0][0] # [x, y]
            cv2.putText(frame, "ALERTE INTRUSION", (p0[0], p0[1] - 10), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_ALERT, 2)

    def draw_dashboard(self, frame, stats):
        """
        Draws a dashboard overlay with statistics.
        stats: dict containing 'fps', 'object_count', 'alert_count', 'video_name'
        """
        height, width = frame.shape[:2]
        
        # Dashboard background (Top strip)
        # Create a black strip at the top
        dash_height = 60
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (width, dash_height), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)
        
        # Draw stats
        font = cv2.FONT_HERSHEY_SIMPLEX
        scale = 0.6
        thickness = 1
        y_pos = 35
        
        # Layout columns (Dynamic based on width)
        col1_x = 20
        col2_x = int(width * 0.35)
        col3_x = int(width * 0.6)
        col4_x = int(width * 0.85)
        
        cv2.putText(frame, f"VIDEO: {stats.get('video_name', 'Unknown')}", (col1_x, y_pos), font, scale, COLOR_TEXT, thickness)
        cv2.putText(frame, f"OBJETS: {stats.get('object_count', 0)}", (col2_x, y_pos), font, scale, (0, 255, 255), thickness)
        
        alert_val = stats.get('alert_count', 0)
        alert_text = f"ALERTES: {alert_val}"
        
        # Determine if alert is active (handle both string "ACTIF" and numeric count > 0)
        is_active = False
        if isinstance(alert_val, str):
            is_active = alert_val == "ACTIF"
        elif isinstance(alert_val, (int, float)):
            is_active = alert_val > 0
            
        alert_color = COLOR_ALERT if is_active else COLOR_NORMAL
        cv2.putText(frame, alert_text, (col3_x, y_pos), font, scale, alert_color, thickness)
        
        if 'fps' in stats:
             cv2.putText(frame, f"FPS: {stats['fps']:.1f}", (col4_x, y_pos), font, scale, COLOR_TEXT, thickness)

    def draw_tracks_and_boxes(self, frame, result, track_history, alert_polygon):
        """
        Draws bounding boxes, labels, and trajectory lines.
        Returns: True if any alert object is in the zone.
        """
        alert_active = False
        
        if result.boxes is not None and result.boxes.id is not None:
            boxes = result.boxes.xyxy.cpu().numpy().astype(int)
            ids = result.boxes.id.cpu().numpy().astype(int)
            cls = result.boxes.cls.cpu().numpy().astype(int)
            
            for box, track_id, class_id in zip(boxes, ids, cls):
                x1, y1, x2, y2 = box
                center_x, center_y = int((x1 + x2) / 2), int(y2)
                
                from .config import CLASS_TRANSLATIONS
                
                # Check zone
                in_zone = cv2.pointPolygonTest(alert_polygon, (center_x, center_y), False) >= 0
                is_alert_obj = class_id in ALERT_CLASSES
                
                current_alert = is_alert_obj and in_zone
                if current_alert:
                    alert_active = True
                
                color = COLOR_ALERT if current_alert else (255, 191, 0) 
                if not is_alert_obj: color = (0, 255, 255) 
                
                # Label (Traduire)
                eng_name = result.names[class_id]
                fr_name = CLASS_TRANSLATIONS.get(eng_name, eng_name)
                
                label = f"{fr_name} #{track_id}"
                cv2.putText(frame, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
                
                # Trajectory
                if track_id in track_history:
                    points = np.hstack(track_history[track_id]).astype(np.int32).reshape((-1, 1, 2))
                    cv2.polylines(frame, [points], isClosed=False, color=color, thickness=2)
                    
        return alert_active
