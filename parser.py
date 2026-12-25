import pandas as pd
import json
import tls_requests

event_id = 16363246 # default
data = {}

def fetch_shots(event_id: int):
    event_id = event_id
    try:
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
        #   json.dump(data, f, indent=4, ensure_ascii=False)

        return data.get("shotmap")
    except Exception as e:
        return None


def parsing_shots(event_id: int):

    X = fetch_shots(event_id=event_id)

    failed_ids = []
    if not X:
        failed_ids.append(event_id)
        print(f"skipping for match id: {event_id}, data not found")
        return
    
    # Decalred Dataframe
    '''dataframe = pd.DataFrame(columns=['player_name', 'is_home', 'shot_type', 'situation', 'player_coordinate_x', 'player_coordinate_y', 
                                    'player_coordinate_z', 'body_part', 'goal_mouth_location', 'goal_mouth_coordinate_x', 'goal_mouth_coordinate_y',
                                    'goal_mouth_coordinate_z', 'xg', 'xgot'])
    '''

    try:
        dataframe = pd.read_csv("shotsdata.csv")

    except FileNotFoundError:
        dataframe = pd.DataFrame(columns=['match_id', 'player_name', 'is_home', 'shot_type', 'situation', 'player_coordinate_x', 'player_coordinate_y', 
                                    'player_coordinate_z', 'body_part', 'goal_mouth_location', 'goal_mouth_coordinate_x', 'goal_mouth_coordinate_y',
                                    'goal_mouth_coordinate_z', 'xg', 'xgot'])

    for i in range(len(X)):
        match_id = event_id
        player = X[i]["player"]["name"]
        is_home = X[i].get("isHome", None)
        shot_type = X[i].get("shotType", None)
        situation = X[i].get("situation", None)
        player_coordinate_x = X[i]["playerCoordinates"]["x"]
        player_coordinate_y = X[i]["playerCoordinates"]["y"]
        player_coordinate_z = X[i]["playerCoordinates"]["z"]
        body_part = X[i].get("bodyPart", None)
        goal_mouth_location = X[i]["goalMouthLocation"]
        goal_mouth_coordinate_x = X[i]["goalMouthCoordinates"]["x"]
        goal_mouth_coordinate_y = X[i]["goalMouthCoordinates"]["y"]
        goal_mouth_coordinate_z = X[i]["goalMouthCoordinates"]["z"]
        xg = X[i].get("xg", None)
        xgot = X[i].get("xgot", None)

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
    dataframe.to_csv("shotsdata.csv", index=False)


if __name__ == '__main__':
    with open(f"sofascore_last_5season_matches", "r", encoding="utf-8") as f:
        data = json.load(f)

    all_match_ids = []
    for i in range(len(data)):
        all_match_ids.append(data[i]["id"])

    for ids in all_match_ids:
        print(ids)
        parsing_shots(event_id=ids)