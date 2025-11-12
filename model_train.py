import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

data = pd.read_csv('residue_data.csv')

le_residue = LabelEncoder()
le_soil = LabelEncoder()
le_recommendation = LabelEncoder()

data['residue_type_encoded'] = le_residue.fit_transform(data['residue_type'])
data['soil_type_encoded'] = le_soil.fit_transform(data['soil_type'])
data['recommendation_encoded'] = le_recommendation.fit_transform(data['recommendation'])

X = data[['residue_type_encoded', 'soil_type_encoded', 'farm_size']]
y = data['recommendation_encoded']

clf = DecisionTreeClassifier(random_state=42)
clf.fit(X, y)

joblib.dump(clf, 'advisor_model.joblib')
joblib.dump(le_residue, 'label_encoder_residue.joblib')
joblib.dump(le_soil, 'label_encoder_soil.joblib')
joblib.dump(le_recommendation, 'label_encoder_reco.joblib')

print("Training complete! Model and encoders saved.")