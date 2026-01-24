# Intrusion Detection System – Scientific Programming Project


This project implements a machine-learning-based Intrusion Detection System (IDS)
as part of a Scientific Programming course.

The primary goal of the project was to experiment with different machine learning
models and configurations in order to identify the best-performing approach for
an intrusion detection dataset. Based on the evaluation results, a final pipeline
was selected, trained, and saved for later use.
The experimentation process is visible in the IDS_expirement.ipynb file.

To demonstrate the model in practice a mock intrusion detection system was created:
- A **FastAPI backend** exposes the trained model through a prediction API
- A **React frontend** simulates real-time intrusion detection by streaming test
  data row-by-row and displaying predictions as they are produced along with updated metrics based on the models current performance



---

## Machine Learning Pipeline

- The dataset is split into training and test subsets 
    - NOTE: the model is NOT trained on all the data from the Train_data.csv file but rather that data is split into train and test subsets and used accordingly
- The trained model pipeline is saved and **loaded by the API**, not retrained.
- A fixed random seed is used to ensure reproducibility.

The test subset is saved separately and later reused to simulate real-time prediction
in the frontend interface.

---

## Backend (FastAPI)

### Requirements

- Python 3.9+
- pip

### Setup and Run

From the `backend/` directory:

```bash
python -m venv venv
source venv\Scripts\activate ##For windows
pip install -r requirements.txt
uvicorn api.main:app --reload
```

---

## Frontend (React + Vite)

### Requirements

- Node.js 18+
- pip

### Setup and Run

From the `frontend/` directory:

npm install
npm run dev

--


### Usage
- start the backend server
- start the frontend
- open frontend in browser and click start to begin testing



##Additional notes on extra files
- src/train.py
    - Handles data loading, preprocessing, train/test splitting, model training,evaluation, and saving of the trained pipeline and label encoder.

- src/pipeline.py
    - Defines the preprocessing and modeling pipeline used consistently during both training and inference.

- src/quick_test.py
    - A small utility script used to quickly verify that the trained model and pipeline can be loaded correctly and produce valid predictions outside of the API context.

- api/model.py
    - Loads the trained model and exposes a unified prediction interface for use by the FastAPI backend.

- src/testing_and_preprocessing/IDS_EDA.ipynb
    - Basic exploratory analysis

- src/testing_and_preprocessing/IDS_expirement.ipynb
    - expirementation to find best performer

- src/model_verification/model_verification.ipynb
    - Python notebook that loads the pipeline and verifies that it functions and correctly runs predictions on test data
    - **Best to run in Google Collab**
- data/csv_to_json.py
    - helper script that turns csv files into json files