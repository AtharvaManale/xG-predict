import joblib
from schema import InputSchemaV1

class Model:

    def __init__(self):
        self. model = None
        self.load_model

    def load_model(self):
        self.model = joblib.load("../version_1/models/light_pipeline_model.pkl")

    def predict(self, input: InputSchemaV1):

        return self.model.predict_proba(input)[0]