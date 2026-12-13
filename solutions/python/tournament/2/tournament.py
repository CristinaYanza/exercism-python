"""Keep track of the results of a football tournament."""

def tally(rows):
    """Return a formatted table with the tournament results."""

    teams = {}

    for row in rows:
        if not row:
            continue

        team_one, team_two, result = row.split(";")

        for team_name in (team_one, team_two):
            if team_name not in teams:
                teams[team_name] = {
                    "MP": 0,
                    "W": 0,
                    "D": 0,
                    "L": 0,
                    "P": 0
                }

        teams[team_one]["MP"] += 1
        teams[team_two]["MP"] += 1

        if result == "win":
            teams[team_one]["W"] += 1
            teams[team_one]["P"] += 3
            teams[team_two]["L"] += 1

        elif result == "loss":
            teams[team_one]["L"] += 1
            teams[team_two]["W"] += 1
            teams[team_two]["P"] += 3

        elif result == "draw":
            teams[team_one]["D"] += 1
            teams[team_two]["D"] += 1
            teams[team_one]["P"] += 1
            teams[team_two]["P"] += 1

    sorted_teams = sorted(
        teams.items(),
        key=lambda team: (-team[1]["P"], team[0])
    )

    table = [
        "Team                           | MP |  W |  D |  L |  P"
    ]

    for team_name, statistics in sorted_teams:
        matches = statistics["MP"]
        wins = statistics["W"]
        draws = statistics["D"]
        losses = statistics["L"]
        points = statistics["P"]

        table.append(
            f"{team_name:<31}|"
            f"{matches:>3} |"
            f"{wins:>3} |"
            f"{draws:>3} |"
            f"{losses:>3} |"
            f"{points:>3}"
        )

    return table