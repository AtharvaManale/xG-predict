# xG Prediction.

## Version 1
Currently just using [soccerdata sdk's](https://github.com/probberechts/soccerdata) Understats shotmap data for model training with just 4 Input features as shooters position in X, Y co-ordinates, body part that touched the ball and the situation of the play. [Datascrapping](./version1/notebooks/datascraper.ipynb), [EDA](./version_1/notebooks/eda_inspection.ipynb)


Calibrated various model and tested their performance and LightGB Model stoodout of all with better generalisation over the dataset. [Experimentation](./version_1//notebooks/preprocessing_and_experimentation.ipynb)

Then exposed the model through fastapi app apiroute (endpoint) which helps with the xg prediction using the 4 input features. [Application](./app)

## Version 2
Sofascore API parsing for shots data.  

So for preparing dataset I'm using sofascore api's. Firstly we need to fetch seasons and season ids. Following to which we will fetch evemt/match ids of each season. Initially we are fetching just recent 5 pl season matches which will give us total of 380 match data. Storing the json response for future use and avoiding repeated requests which may hit rate limits.[Seasons and Matches scrapping](./season_matches_parser.py)

As we got our last 380 pl match ids from [Seasons and Matches scrapping](./season_matches_parser.py) we move forward to fetch the match data through respective match id and parse the required features from the match data which was around 49000 shots and concurrently storing the data in [csv file](./shotsdata.csv). Check the [parser](./parser.py)

What features we preserved from the sofascore api data: ['match_id', 'player_name', 'is_home', 'shot_type', 'situation', 'player_coordinate_x', 'player_coordinate_y', 'player_coordinate_z', 'body_part', 'goal_mouth_location', 'goal_mouth_coordinate_x', 'goal_mouth_coordinate_y', 'goal_mouth_coordinate_z', 'xg', 'xgot']

Now the [csv file](./shotsdata.csv) will be studied for further model training....  
WIP......

ApexLevo