from fastapi import FastAPI
import os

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


@app.post("/predict", response_model=IDSResponse)
def predict(request: IDSRequest):
    print(f"DEBUG: request.__dict__: {request.__dict__}")
    print(f"DEBUG: __pydantic_extra__: {getattr(request, '__pydantic_extra__', {})}")
    print(f"DEBUG: request.model_extra: {getattr(request, 'model_extra', 'NO ATTR')}")
    
    # Get actual value using the helper method
    actual_value = request.get_class_value()
    print(f"DEBUG: actual_value from get_class_value(): {actual_value}")
    
    # Convert to dict and remove class_label field for model prediction
    request_dict = request.dict(by_alias=False, exclude={"class_label"})
    prediction = ids_model.predict(request_dict)
    print(f"DEBUG: returning - prediction={prediction}, actual={actual_value}")
    return {"prediction": prediction, "actual": actual_value}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("api.main:app", host="0.0.0.0", port=port)
