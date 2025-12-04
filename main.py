from fastapi import FastAPI, UploadFile, File
import uvicorn
import json
from utils.predctors import predict_image


app = FastAPI()




def load_cameras():
    try:
        with open("cameras.json", "r") as f:
            return json.load(f)
    except Exception:
        return []




@app.get("/cameras")
def get_cameras():
    return load_cameras()




@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    result = predict_image(image_bytes)
    return {"prediction": result}




@app.get("/ping")
def ping():
    return {"status": "ok"}




if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)