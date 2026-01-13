###Input/output validation

# api/schemas.py

from pydantic import BaseModel


class IDSRequest(BaseModel):
    duration: int
    protocol_type: str
    service: str
    src_bytes: int
    dst_bytes: int
    count: int
    srv_count: int
    flag: str


class IDSResponse(BaseModel):
    prediction: str
