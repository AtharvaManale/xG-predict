import joblib
from schema import InputSchema

class Model:

    def __init__(self):
        self. model = None
        self.load_model

    def load_model(self):
        self.model = joblib.load("../models/light_pipeline_model.pkl")

    def predict(self, input: InputSchema):

        return self.model.predict(input)[0]