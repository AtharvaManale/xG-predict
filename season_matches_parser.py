import tls_requests
import json

def fetch_seasons():
    url = "https://www.sofascore.com/api/v1/unique-tournament/17/seasons"

    response = tls_requests.get(url, 
                                headers={'User-Agent': 'Mozilla/5.0',
                                        'Referer':'https://www.sofascore.com/',
                                        'Origin':'https://www.sofascore.com',
                                        'X-Requested-With': 'XMLHttpRequest'}, 
                                http2='http1')

    data = response.json()

    #If you want to store the json then remove bellow comments.
    #try:
    #    with open(f"sofascore_pl_seasons", "w", encoding="utf-8") as f:
    #        json.dump(data, f, indent=4, ensure_ascii=False)
    #except FileExistsError as e:
    #    print(str(e))  
    return data["seasons"]
 


def fetch_matches(season_id: int, all_matches: list):
    page = 0
    while True:
        url = f"https://www.sofascore.com/api/v1/unique-tournament/17/season/{season_id}/events/last/{page}"

        response = tls_requests.get(url, 
                                    headers={'User-Agent': 'Mozilla/5.0',
                                            'Referer':'https://www.sofascore.com/',
                                            'Origin':'https://www.sofascore.com',
                                            'X-Requested-With': 'XMLHttpRequest'}, 
                                    http2='http1')
        data = response.json()
        events = data.get("events", [])
        if not events:
            break

        all_matches.extend(events)

        if not data.get("hasNextPage", False):
            break

        page += 1 

    return all_matches


if __name__ == '__main__':
    seasons = fetch_seasons()
    season_ids = []
    for i in range(1, 6): # Last 5 seasons
        season_ids.append(seasons[i]["id"])

    all_matches = []

    for id in season_ids:
        all_matches = fetch_matches(id, all_matches)

    #If you want to store the json then remove bellow comments.
    #try:
    #    with open(f"sofascore_last_5season_matches", "w", encoding="utf-8") as f:
    #            json.dump(all_matches, f, indent=4, ensure_ascii=False)
    #except FileExistsError as e:
    #    print(str(e))
    