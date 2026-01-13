##This is for manual testing of the model and pipeline (predict.py)
##IF this runs without error the api should work
from predict import predict_one

sample = {
    "duration": 10,
    "protocol_type": "tcp",
    "service": "http",
    "src_bytes": 181,
    "dst_bytes": 5450,
    "count": 2,
    "srv_count": 2,
    "flag": "SF"
}

print(predict_one(sample))
