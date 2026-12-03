from fastapi import FastAPI, Query 
from fastapi.responses import FileResponse
import requests

app = FastAPI()

@app.get("/")
def read_root():
    return FileResponse("final.html")

@app.get("/pitching")
def get_pitching_html():
    return FileResponse("final2.html")


@app.get("/help")
def help_html():
    return FileResponse("help.html")


@app.get("/final.css")
def read_css():
    return FileResponse("final.css")

@app.get("/help.css")
def read_help_css():
    return FileResponse("help.css")

@app.get("/finalfront.js")
def read_js():
    return FileResponse("finalfront.js")

@app.get("/player-id")
def get_player_id(name: str = Query(..., description="Full or partial player name (Shohei Ohtani, Ohtani)")):
   
    # need this for weid formatting stuff
    formatted_name = name.replace(" ", "%20")
    url = f"https://statsapi.mlb.com/api/v1/people/search?names={formatted_name}"

    response = requests.get(url)
    data = response.json()

    if "people" in data and len(data["people"]) > 0:
        player = data["people"][0]
        return {
            "fullName": player.get("fullName"),
            "playerId": player.get("id"),
        }
    else:
        return {"error": "player not found"}
    

@app.get("/player-stats")
def get_player_stats(
    player_id: int = Query(..., description="MLB Player ID"),
    season: int = Query(2024, description="Season year"),
    fields: str = Query("", description="Comma-separated list of stats to return (homeRuns,battingAverage)")
):
    url = f"https://statsapi.mlb.com/api/v1/people/{player_id}/stats?stats=season&season={season}"
    response = requests.get(url)
    data = response.json()

    if "stats" in data and data["stats"]:
        full_stat_dict = data["stats"][0]["splits"][0]["stat"]

        if fields:
            requested_fields = [f.strip() for f in fields.split(",")]
            filtered_stats = {key: full_stat_dict.get(key) for key in requested_fields if key in full_stat_dict}
            return filtered_stats
        
        return {"error": "please select stats"} 
    else:
        return {"error": "stats not found for this player and season"}

stat_list = [
    {"item": "homeRuns", "selected": False},
    {"item": "battingAverage", "selected": False},
    {"item": "runs", "selected": False},
    {"item": "hits", "selected": False},
    {"item": "doubles", "selected": False},
    {"item": "triples", "selected": False},
    {"item": "runsBattedIn", "selected": False},
    {"item": "baseOnBalls", "selected": False},
    {"item": "strikeOuts", "selected": False},
    {"item": "stolenBases", "selected": False},
    {"item": "onBasePercentage", "selected": False},
    {"item": "sluggingPercentage", "selected": False},
    {"item": "ops", "selected": False},
    {"item": "gamesPlayed", "selected": False},
    {"item": "atBats", "selected": False},
    {"item": "totalBases", "selected": False},
    {"item": "plateAppearances", "selected": False},
    {"item": "caughtStealing", "selected": False},
    {"item": "hitByPitch", "selected": False},
    {"item": "sacBunts", "selected": False},
    {"item": "sacFlies", "selected": False},
    {"item": "groundIntoDoublePlay", "selected": False},
    {"item": "intentionalWalks", "selected": False},
    {"item": "leftOnBase", "selected": False},
]
pitching_stat_list = [
    {"item": "wins", "selected": False},
    {"item": "losses", "selected": False},
    {"item": "era", "selected": False},
    {"item": "gamesPlayed", "selected": False},
    {"item": "gamesStarted", "selected": False},
    {"item": "completeGames", "selected": False},
    {"item": "shutouts", "selected": False},
    {"item": "saves", "selected": False},
    {"item": "inningsPitched", "selected": False},
    {"item": "hits", "selected": False},
    {"item": "runs", "selected": False},
    {"item": "earnedRuns", "selected": False},
    {"item": "homeRuns", "selected": False},
    {"item": "baseOnBalls", "selected": False},
    {"item": "strikeOuts", "selected": False},
    {"item": "whip", "selected": False},
    {"item": "battingAverage", "selected": False},
    {"item": "pitchesThrown", "selected": False},
    {"item": "strikes", "selected": False},
    {"item": "hitBatsmen", "selected": False},
    {"item": "balks", "selected": False},
    {"item": "wildPitches", "selected": False},
    {"item": "intentionalWalks", "selected": False},
    {"item": "pickoffs", "selected": False}
]

# hitting stats
@app.post("/check/{stat}")
def check_stat(stat: str):
    for i in stat_list:
        if i["item"].lower() == stat.lower():
            i["selected"] = True
    return stat_list

@app.post("/uncheck/{stat}")
def uncheck_stat(stat: str):
    for i in stat_list:
        if i["item"].lower() == stat.lower():
            i["selected"] = False
    return stat_list

# pitching stats
@app.post("/check-pitching/{stat}")
def check_pitching_stat(stat: str):
    for i in pitching_stat_list:
        if i["item"].lower() == stat.lower():
            i["selected"] = True
    return pitching_stat_list

@app.post("/uncheck-pitching/{stat}")
def uncheck_pitching_stat(stat: str):
    for i in pitching_stat_list:
        if i["item"].lower() == stat.lower():
            i["selected"] = False
    return pitching_stat_list


selected_stats = {}  
@app.post("/reset")
def reset_all():
    for i in stat_list:
        i["selected"] = False
    selected_stats.clear()
    return {"message": "All stats have been reset", "stat_list": stat_list}
   