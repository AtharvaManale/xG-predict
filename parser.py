import pandas as pd
import json
import tls_requests

event_id = 16363246 # default
data = {}

def fetch_shots(event_id: int):
    event_id = event_id
    url=f'https://www.sofascore.com/api/v1/event/{event_id}/shotmap'
    response = tls_requests.get(url, 
                                headers={'User-Agent': 'Mozilla/5.0',
                                        'Referer':'https://www.sofascore.com/',
                                        'Origin':'https://www.sofascore.com',
                                        'X-Requested-With': 'XMLHttpRequest'}, 
                                http2='http1')
    data = response.json()

    #If you want to store the json then remove bellow comments.
    #with open(f"sofascore_shotmap_{event_id}", "w", encoding="utf-8") as f:
    #        json.dump(data, f, indent=4, ensure_ascii=False)

    return data['shotmap']


def parsing_shots(event_id: int):

    X = fetch_shots(event_id=event_id)
    print(len(X))

    # Decalred Dataframe
    '''dataframe = pd.DataFrame(columns=['player_name', 'is_home', 'shot_type', 'situation', 'player_coordinate_x', 'player_coordinate_y', 
                                    'player_coordinate_z', 'body_part', 'goal_mouth_location', 'goal_mouth_coordinate_x', 'goal_mouth_coordinate_y',
                                    'goal_mouth_coordinate_z', 'xg', 'xgot'])
    '''

    try:
        dataframe = pd.read_csv("shotmap.csv")

    except FileNotFoundError:
        dataframe = pd.DataFrame(columns=['match_id', 'player_name', 'is_home', 'shot_type', 'situation', 'player_coordinate_x', 'player_coordinate_y', 
                                    'player_coordinate_z', 'body_part', 'goal_mouth_location', 'goal_mouth_coordinate_x', 'goal_mouth_coordinate_y',
                                    'goal_mouth_coordinate_z', 'xg', 'xgot'])
    print(len(dataframe))

    for i in range(len(X)):
        match_id = event_id
        player = X[i]["player"]["name"]
        is_home = X[i]["isHome"]
        shot_type = X[i]["shotType"]
        situation = X[i]["situation"]
        player_coordinate_x = X[i]["playerCoordinates"]["x"]
        player_coordinate_y = X[i]["playerCoordinates"]["y"]
        player_coordinate_z = X[i]["playerCoordinates"]["z"]
        body_part = X[i]["bodyPart"]
        goal_mouth_location = X[i]["goalMouthLocation"]
        goal_mouth_coordinate_x = X[i]["goalMouthCoordinates"]["x"]
        goal_mouth_coordinate_y = X[i]["goalMouthCoordinates"]["y"]
        goal_mouth_coordinate_z = X[i]["goalMouthCoordinates"]["z"]
        xg = X[i]["xg"]
        xgot = X[i]["xgot"]

        dataframe.loc[len(dataframe)] = [
            match_id,
            player,
            is_home,
            shot_type,
            situation,
            player_coordinate_x,
            player_coordinate_y,
            player_coordinate_z,
            body_part,
            goal_mouth_location,
            goal_mouth_coordinate_x,
            goal_mouth_coordinate_y,
            goal_mouth_coordinate_z,
            xg,
            xgot
        ]
    print(len(dataframe))
    dataframe.to_csv("shotmap.csv", index=False)


#parsing_shots(event_id=event_id)
parsing_shots(event_id=16363907)