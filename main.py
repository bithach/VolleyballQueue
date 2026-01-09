from nicegui import ui

courts = []

def add_court():
    i = len(courts) + 1
    courts.append('Court' + str(i))
    with courts_column:
        with ui.row().classes('w-full'):
            ui.label('Court ' + str(i)).classes('text-center w-full')

def remove_court():
    i = len(courts)
    if i > 0:
        courts.pop()
        courts_column.remove(len(courts))
    else:
        ui.notify('No courts to remove')

def reset():
    courts.clear()
    courts_column.clear()

with ui.row().classes('w-full flex justify-center'):
    ui.button('Add Court', on_click=lambda: add_court())
    ui.button('Remove Court', on_click=lambda: remove_court())
    ui.button('Reset', on_click=lambda: reset())

with ui.row().classes('w-full flex'):
    with ui.column().classes('flex-1'):
        ui.label('Courts').classes('text-bold text-center w-full text-4xl')
        with ui.column().classes('w-full justify-center') as courts_column:
            pass

ui.run()