from ultralytics import YOLO


model = YOLO("ultralytics/yolov8m.pt")

model.track(
    "2026-05-14_14.22.14.mp4",
    device=0,
    persist=True,
    tracker="bytetrack.yaml",
    imgsz=640,
    conf=0.25,
    classes=[0],
    save=True,
    name="2026-05-14_14.22.14",
    verbose=False,
)
