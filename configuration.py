import customtkinter
import datetime
from animations import start_animation

#main window
def create_window():
    app = customtkinter.CTk(fg_color='#FAF9F5')
    app.title('my tasks')
    app.geometry('600x500')

    #columns 
    app.grid_columnconfigure(0, weight=1)
    #rows
    app.grid_rowconfigure(1, weight=1)

    return app

#what time is now?
current_hour = datetime.datetime.now().hour
if 5 <= current_hour < 12:
    day_time = 'morning'
elif 12 <= current_hour < 18:
    day_time = 'afternoon'
elif 18 <= current_hour < 24:
    day_time = 'evening'
else:
    day_time = 'night'

#label #uses time #kruto
def create_label(app):
    label = customtkinter.CTkLabel(app,
                                text=f"good {day_time}, user!",
                                font=('Times New Roman', 28))
    label.grid(row=0, column=0, padx=20, pady=30, sticky='n')

#button to exit
def close_app(app):
    app.destroy()

def create_exit(app):
    exit_button = customtkinter.CTkButton(
        app, 
        text='exit', 
        command=lambda: close_app(app),
        fg_color='#D97757',
        hover_color='#B85E42',
        text_color='white')

    exit_button.grid(row=2, column=0, padx=20, pady=20, sticky='se')

#entry for add button
def add_entry(app):
    task_entry = customtkinter.CTkEntry(app,
                                    height=35,
                                    width=200)
    return task_entry

#add button
def add_open(app, add, task_entry):
    add.grid_remove()
    task_entry.grid(row=1, column=0, padx=20, pady=20, sticky='nw')
    start_animation(app, task_entry)

def create_add(app, task_entry):
    add = customtkinter.CTkButton(app,
                               text='+ task',
                               fg_color='#D97757',
                               hover_color='#B85E42',
                               text_color='white',
                               height=35,
                               width=200,
                               command=lambda: add_open(app, add, task_entry))
    
    add.grid(row=1, column=0, padx=20, pady=20, sticky='nw')