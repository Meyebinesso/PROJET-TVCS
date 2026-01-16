import csv
import os
import time

class Reporter:
    def __init__(self, output_dir):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
    def save_video_report(self, video_name, data_rows):
        """
        Saves a CSV report for a single video.
        data_rows: list of dicts [{'frame': 1, 'object_count': 5, 'class_counts': {'person': 1, ...}}]
        """
        csv_name = f"report_{os.path.splitext(video_name)[0]}.csv"
        csv_path = os.path.join(self.output_dir, csv_name)
        
        if not data_rows:
            return
            
        # Collect all unique keys (classes) found
        all_keys = set()
        for row in data_rows:
            all_keys.update(row.keys())
            if 'class_counts' in row:
                all_keys.update(row['class_counts'].keys())
        
        # Flatten structure for CSV
        flattened_rows = []
        for row in data_rows:
            flat_row = row.copy()
            if 'class_counts' in flat_row:
                counts = flat_row.pop('class_counts')
                flat_row.update(counts)
            flattened_rows.append(flat_row)
            
        # Sort headers: Standard fields first, then alphabetical classes
        std_headers = ['frame', 'timestamp', 'num_objects', 'alert_active']
        class_headers = sorted([k for k in all_keys if k not in std_headers and k != 'class_counts'])
        headers = std_headers + class_headers
        
        try:
            with open(csv_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=headers, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(flattened_rows)
            print(f"[Rapport] Sauvegardé : {csv_path}")
        except Exception as e:
            print(f"[Erreur] Impossible de sauver le rapport CSV : {e}")

    def generate_global_summary(self, all_videos_stats):
        """
        Could generate a global summary CSV comparing all videos.
        """
        pass
