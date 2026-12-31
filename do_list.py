import customtkinter
import datetime
import random

#main window
app = customtkinter.CTk(fg_color='#FAF9F5')
app.title('my tasks')
app.geometry('600x500')

#columns
app.grid_columnconfigure(0, weight=1)
#rows
app.grid_rowconfigure(1, weight=1)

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
label = customtkinter.CTkLabel(app,
                                text=f"good {day_time}, user!",
                                font=('Times New Roman', 28))
label.grid(row=0, column=0, padx=20, pady=30, sticky='n')

#button to exit
def button_event():
    app.destroy()

exit_button = customtkinter.CTkButton(
    app, 
    text='exit', 
    command=button_event,
    fg_color='#D97757',
    hover_color='#B85E42',
    text_color='white')

exit_button.grid(row=2, column=0, padx=20, pady=20, sticky='se')

#func for add button
def add_open():
    add.grid_remove()
    task_entry.grid(row=1, column=0, padx=20, pady=20, sticky='nw')
    start_animation()

#task add
add = customtkinter.CTkButton(app,
                               text='+ task',
                               fg_color='#D97757',
                               hover_color='#B85E42',
                               text_color='white',
                               height=35,
                               width=200,
                               command=add_open)
add.grid(row=1, column=0, padx=20, pady=20, sticky='nw')

#phrases for entry 
phrases = [
'do it!',
    'Make it happen!',
    'You\'re insane!',
    'go for it!',
    'You got this!',
    'Just start!',]

phrase = random.choice(phrases)

current_phrase = ""
phrase_index = 0

#func for words
def phrase_words():
    global current_phrase
    global phrase_index
    if phrase_index < len(phrase):
        current_phrase += phrase[phrase_index]
        phrase_index += 1
        print(current_phrase)
        task_entry.configure(placeholder_text=current_phrase)
        app.after(200, phrase_words)

#func for starting the word-by-word animation
def start_animation():
    global phrase
    global current_phrase
    global phrase_index

    phrase = random.choice(phrases)
    current_phrase = ''
    phrase_index = 0
    phrase_words()

#task entry 
task_entry = customtkinter.CTkEntry(app,
                                    height=35,
                                    width=200)

app.mainloop()