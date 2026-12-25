# xG Prediction.

## Version 1
Currently just using Understats shotmap data for model training with just 4 Input features as shooters position in X, Y co-ordinates, body part that touched the ball and the situation of the play. [Datascrapping](.notebooks/datascraper.ipynb), [EDA](.notebooks/eda_inspection.ipynb)


Calibrated various model and tested their performance and LightGB Model stoodout of all with better generalisation over the dataset. [Experimentation](./notebooks/preprocessing_and_experimentation.ipynb)

Then exposed the model through fastapi app apiroute (endpoint) which helps with the xg prediction using the 4 input features. [Application](./app)

## Version 2
Sofascore API parsing for shots.
WIP.....




ApexLevo