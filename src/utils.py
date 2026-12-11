def get_ids(df, competition, season):

    mask = (df['competition_name'] == competition) & (df['season_name'] == season)

    if not mask.any():
        raise ValueError(f"{competition} {season} not found")

    row = df[mask].iloc[0]

    return row["competition_id"], row["season_id"]