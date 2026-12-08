import json
import joblib
import pandas as pd

with open('model_metadata.json') as file:
    metadata = json.load(file)

model = joblib.load('best_model.pkl')

def predict_anxiety(user_input):
    person = pd.DataFrame([user_input], columns=metadata['features'])
    prediction = model.predict(person)[0]
    return metadata['classes'][str(prediction)]
