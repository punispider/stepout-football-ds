import sqlite3
import pandas as pd
from statsbombpy import sb
from src.utils import get_ids

KEEP = ["match_id", "id", "event_index", "period", "minute", "second", "type",
        "team", "player", "possession", "possession_team", "play_pattern",
        "x", "y", "end_x", "end_y",
        "pass_outcome", "pass_length", "shot_outcome", "shot_statsbomb_xg"]

def flatten(events):
    events['x'] = events['location'].str[0]
    events['y'] = events['location'].str[1]

    events['end_x'] = events['pass_end_location'].str[0]
    events['end_y'] = events['pass_end_location'].str[1]

    return events.reindex(columns = KEEP)

def main():
    comps = sb.competitions()
    comp_id, season_id = get_ids(comps, "La Liga", "2010/2011")
    matches = sb.matches(competition_id=comp_id, season_id=season_id)

    conn = sqlite3.connect("data/laliga_2010.db")
    matches.to_sql("matches", conn, if_exists="replace", index=False)


    conn.execute("DROP TABLE IF EXISTS events")   # start clean every run
    conn.commit()
    
    for i, mid in enumerate(matches["match_id"], start=1):
        ev = sb.events(match_id=mid)
        events = ev.copy()
        events.sort_values('index', inplace = True)
        events = events.rename(columns={"index": "event_index"})

        ev_flat = flatten(events)
        ev_flat.to_sql("events", conn, if_exists = "append", index=False)
        print(f"match {i}/{len(matches)} done")

    conn.close()

if __name__ == "__main__":
    main()