"""Helper functions for pothole detection."""

import cv2


def draw_bounding_box(frame, box, label="pothole", color=(0, 255, 0), thickness=2):
    x1, y1, x2, y2 = box
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness)
    cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)


def save_detections_csv(results, path="output/detections.csv"):
    import pandas as pd

    df = pd.DataFrame(results)
    df.to_csv(path, index=False)
