from nicegui import ui

def test():
   ui.notify('Test')
   
def add_team():
    ui.notify('Team Added')

with ui.row():
    ui.button('Add Courts', on_click=test)
    ui.button('Add Team', on_click=add_team)
    ui.button('Reset')
    ui.button('W', color='green')
    ui.button('L', color='red')


ui.run()