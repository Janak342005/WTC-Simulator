import random

months = ["jan", "feb", "march", "apr", "may", "june", "july", "aug", "sep", "oct", "nov", "dec"]
teams = ["India", "Australia", "England"]

def month_selector(months, teams):
    # 1. Create a pool where each team appears twice (6 slots total)
    pool = teams * 2
    random.shuffle(pool)  # Shuffle in-place (no print or append!)

    # 2. Pick 6 UNIQUE random months from the 12-month list
    allotted_months = random.sample(months, k=len(pool))

    # 3. Store allotted months per team in a dictionary
    team_schedule = {team: [] for team in teams}

    for team, month in zip(pool, allotted_months):
        team_schedule[team].append(month)

    return team_schedule

# Run it and see the output
schedule = month_selector(months, teams)

for team, assigned_months in schedule.items():
    print(f"{team}: {assigned_months}")
