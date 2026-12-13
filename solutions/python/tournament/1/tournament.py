"""Keep track of the results of a football tournament."""

def tally(rows):
    """Return a formatted table with the tournament results."""

    teams = {}

    for row in rows:
        if not row:
            continue

        team_one, team_two, result = row.split(";")

        if team_one not in teams:
            teams[team_one] = {
                "MP": 0,
                "W": 0,
                "D": 0,
                "L": 0,
                "P": 0
            }

        if team_two not in teams:
            teams[team_two] = {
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
        table.append(
            f"{team_name:<31}|"
            f"{statistics['MP']:>3} |"
            f"{statistics['W']:>3} |"
            f"{statistics['D']:>3} |"
            f"{statistics['L']:>3} |"
            f"{statistics['P']:>3}"
        )

    return table