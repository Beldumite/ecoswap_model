from fastapi import APIRouter, UploadFile, File
from ultralytics import YOLO
import os, uuid

router = APIRouter()
model = YOLO("my_model.pt")

os.makedirs("output", exist_ok=True)


@router.post("/")
async def image_upload(file: UploadFile = File(...)):
    temp_path = f"temp_{uuid.uuid4()}.jpg"
    with open(temp_path,"wb") as buffer:
        buffer.write(await file.read())

    results = model(temp_path)

    #save the image on local
    output_path = f"output/{uuid.uuid4()}.jpg"
    results[0].save(temp_path=output_path)

    detection = []
    for box in results[0].boxes:
        detection.append({
            "label" : results[0].names[int(box.cls)],
            "confidence" : float(box.conf),
            "bbox" : box.xyxy[0].tolist()
        })
        
    os.remove(temp_path)
    return {"detection":detection,
            "savedto" : output_path,
            "total_detected":len(detection)}