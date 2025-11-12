from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app=Flask(__name__)
CORS(app)

clf=joblib.load('advisor_model.joblib')
le_residue=joblib.load('label_encoder_residue.joblib')
le_soil=joblib.load('label_encoder_soil.joblib')
le_recommendation=joblib.load('label_encoder_recommendation.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    data=request.json

    residue=data['residue_type']
    soil=data['soil_type']
    farm_size=float(data['farm_size'])

    residue_encoded=le_residue.transform([residue])[0]
    soil_encoded=le_soil.transform([soil])[0]
    features=[[residue_encoded, soil_encoded, farm_size]]

    recommendation_encoded=clf.predict(features)[0]
    recommendation=le_recommendation.inverse_transform([recommendation_encoded])[0]

    return jsonify({'recommendation'})

if __name__=='__main__':
    app.run(debug=True)