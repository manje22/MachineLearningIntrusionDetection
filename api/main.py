from fastapi import FastAPI
import os

from api.schemas import IDSRequest, IDSResponse
from api.model import ids_model


app = FastAPI(
    title="Intrusion Detection API",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/predict", response_model=IDSResponse)
def predict(request: IDSRequest):
    prediction = ids_model.predict(request.dict())
    return {"prediction": prediction}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("api.main:app", host="0.0.0.0", port=port)
