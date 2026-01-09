class Court:
    def __init__(self, name):
        self.name = name
        self.teams = []
    
    def add_team(self, team):
        if (len(self.teams) > 2):
            raise Exception("Cannot add more than two teams to a court.")
        
        if(team not in self.teams):
            self.teams.append(team)

    def remove_team(self, team):
        if(team in self.teams):
            self.teams.remove(team)