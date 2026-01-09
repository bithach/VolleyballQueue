class Team:
    def __init__(self, name, players=[]):
        self.name = name
        self.players = players
        self.wins = 0
        self.losses = 0

    def add_loss(self):
        self.losses += 1
    
    def add_win(self):
        self.wins += 1