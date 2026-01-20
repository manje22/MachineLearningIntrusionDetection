from fastapi import FastAPI
import os
import json
from pathlib import Path

from api.schemas import IDSRequest, IDSResponse
from api.model import ids_model
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="Intrusion Detection API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "ok"}


@app.get("/test-data")
def get_test_data():
    """Serve test data with class labels for frontend testing"""
    test_data_path = Path(__file__).resolve().parent.parent / "data" / "Test_data.json"
    with open(test_data_path, 'r') as f:
        data = json.load(f)
    return data


@app.post("/predict", response_model=IDSResponse)
def predict(request: IDSRequest):
    # Get actual value - prioritize class_label field
    actual_value = request.class_label
    if actual_value is None and hasattr(request, '__pydantic_extra__'):
        actual_value = request.__pydantic_extra__.get('class')
    
    # Convert to dict and remove class_label field for model prediction
    request_dict = request.dict(by_alias=False, exclude={"class_label"})
    # Also remove 'class' if it's in the dict
    request_dict.pop('class', None)
    
    prediction = ids_model.predict(request_dict)
    
    return {"prediction": prediction, "actual": actual_value}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("api.main:app", host="0.0.0.0", port=port)
