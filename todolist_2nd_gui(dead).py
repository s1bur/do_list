import customtkinter
import json


window = customtkinter.CTk()
window.title('DO')
window.geometry('500x350')

label = customtkinter.CTkLabel(
    window, 
    text='DO',
    font=('Times New Roman', 28)
)
label.pack(pady=15)

entry = customtkinter.CTkEntry(window, width=250)
entry.pack()

def add_task():
    task = entry.get()
    print(task)


button = customtkinter.CTkButton(
    window, 
    text='add', 
    fg_color='#D97757', 
    hover_color='#B85E42',
    command=add_task)
button.pack(pady=15)



with open('tasks.json', 'w') as file:
    pass

window.mainloop()