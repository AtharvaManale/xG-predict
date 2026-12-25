from fastapi import FastAPI, status, HTTPException
from fastapi.responses import JSONResponse
from schema import InputSchemaV1
from inference import Model

app = FastAPI()

prediction_model = Model()

@app.get('/')
def health_check():
    return {"message": "Server is Running..."}, status.HTTP_200_OK


@app.post('api/v1/predict')
def predict(request: InputSchemaV1):

    input_data = [request.x_coordinate, request.y_coordinate, request.body_part, request.situation]

    try:
        estimated_prediction = prediction_model.predict(input_data)

        return JSONResponse(
            status_code=200,
            content={
                "Estimated Housing Price" : float(estimated_prediction)
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=e.message
        )