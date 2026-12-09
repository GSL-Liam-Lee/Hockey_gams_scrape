class TeamSeason:
    def __init__(self, team_name, year, wins, losses, overtime_losses, win_percentage, goals_for, goals_against):
        self.team_name = team_name
        self.year = year
        self.wins = wins
        self.losses = losses
        self.overtime_losses = overtime_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against

    def goal_differential(self):
        return self.goals_for - self.goals_against

    def has_winning_record(self):
        return self.wins > self.losses

    def to_dict(self):
        return {
            "team_name": self.team_name,
            "year": self.year,
            "wins": self.wins,
            "losses": self.losses,
            "overtime_losses": self.overtime_losses,
            "win_percentage": self.win_percentage,
            "goals_for": self.goals_for,
            "goals_against": self.goals_against,
            "goal_differential": self.goal_differential()
        }