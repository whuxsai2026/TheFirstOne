print("sdf")
from ultralytics import YOLO
yolo = YOLO('yolo11x.pt')
yolo.predict(source='0',show=True)
# print(yolo)