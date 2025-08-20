import pickle, os

BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "iris_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "label_encoder.pkl")

# Load model
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

# Load encoder
with open(ENCODER_PATH, "rb") as f:
    encoder = pickle.load(f)

def predict_species(features):
    numeric_pred = model.predict([features])[0]
    species_name = encoder.inverse_transform([numeric_pred])[0]
    return species_name
