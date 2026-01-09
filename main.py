from nicegui import ui

def test():
   ui.notify('Test')

with ui.row():
    ui.button('Add Courts', on_click=test)
    ui.button('Add Team')
    ui.button('Reset')
    ui.button('W')


ui.run()