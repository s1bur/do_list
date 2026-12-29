import customtkinter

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

button = customtkinter.CTkButton(window, text='add', fg_color='#D97757', hover_color='#B85E42')
button.pack(pady=15)





window.mainloop()