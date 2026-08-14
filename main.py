from nicegui import ui
import Court as court

courts = []
teams = []

def handle_drop(title: str, location: str):
    ui.notify(f'"{title}" is now in {location}')

def add_court():
    newCourt = court.Court('Court ' + str(len(courts) + 1))
    courts.append(newCourt)
    with courts_column:
        newCourt.column(on_drop=handle_drop)

def remove_court():
    if len(courts) > 0:
        courts.pop()
        courts_column.remove(len(courts))
    else:
        ui.notify('No courts to remove')


def add_team():
    with ui.dialog() as dialog:
        with ui.card():
            ui.label('Enter Team Name:')
            team_name_input = ui.input(placeholder='Team Name')
            
            def create_team():
                if team_name_input.value.strip():
                    ui.notify(f'Team "{team_name_input.value}" Added')
                    teams.append(team_name_input.value)
                    dialog.close()
                else:
                    ui.notify('Please enter a valid team name.')
                    
            with ui.row():
                ui.button('Create', on_click=create_team, color = 'green')
                ui.button('Cancel', on_click=dialog.close, color = 'red')
    
    dialog.open()

def reset():
    teams.clear()
    courts.clear()
    courts_column.clear()

with ui.row().classes('w-full flex justify-center'):
    ui.button('Add Court', on_click=lambda: add_court())
    ui.button('Remove Court', on_click=lambda: remove_court())
    ui.button('Add Team', on_click=add_team)
    ui.button('Reset', on_click=lambda: reset())
    ui.button('W', color='green')
    ui.button('L', color='red')

with ui.row().classes('w-full flex'):
    with ui.column().classes('flex-1') as courts_container:
        ui.label('Courts').classes('text-bold text-center w-full text-4xl')
        with ui.row().classes('w-full justify-center') as courts_column:
            pass

ui.run()