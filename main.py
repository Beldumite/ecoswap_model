from fastapi import FastAPI, UploadFile, File
from ultralytics import YOLO
import os, shutil, uuid

app = FastAPI()
model = YOLO("my_model.pt")

os.makedirs("output", exist_ok=True)

@app.get("/")
def root():
    return{"hello":"world"}

@app.post("/image_upload")
async def image_upload(file: UploadFile = File(...)):
    filename = f"{uuid.uuid4()}.jpg"
    with open(filename,"wb") as buffer:
        buffer.write(await file.read())

    results = model(filename)

    #save the image on local
    output_path = f"output/{uuid.uuid4()}.jpg"
    results[0].save(filename=output_path)

    detection = []
    for box in results[0].boxes:
        detection.append({
            "label" : results[0].names[int(box.cls)],
            "confidence" : float(box.conf),
            "bbox" : box.xyxy[0].tolist()
        })
        
    os.remove(filename)
    return {"detection":detection,
            "savedto" : output_path}