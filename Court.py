from nicegui import ui
from typing import Callable, Protocol

class Item(Protocol):
    title: str

class Court():
    def __init__(self, name: str):
        self.name = name
        self.teams = []
        self.firstGame = True
    
    def add_team(self, team):
        if (len(self.teams) > 2):
            raise Exception("Cannot add more than two teams to a court.")
        
        if(team not in self.teams):
            self.teams.append(team)

    def remove_team(self, team):
        if(team in self.teams):
            self.teams.remove(team)

    def column(self, on_drop: Callable[[Item, str], None] | None = None) -> 'column':
        return _column(self, on_drop=on_drop)
    
class _column(ui.column):
    def __init__(self, court, on_drop: Callable[[Item, str], None] | None = None) -> None:
        super().__init__()
        self.court = court
        with self.classes('bg-blue-grey-2 w-60 p-4 rounded shadow-2 justify-center items-center'):
            ui.label(court.name).classes('text-center text-lg font-bold')
        self.on('dragover.prevent', self.highlight)
        self.on('dragleave', self.unhighlight)
        self.on('drop', self.move_card)
        self.on_drop = on_drop
    
    def highlight(self) -> None:
        self.classes(remove='bg-blue-grey-2', add='bg-blue-grey-3')

    def unhighlight(self) -> None:
        self.classes(remove='bg-blue-grey-3', add='bg   -blue-grey-2')

    def move_card(self) -> None:
        self.court.add_team(ui.dragged_item)
        pass