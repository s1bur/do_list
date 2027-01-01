from configuration import create_window, create_label, create_exit, create_add, add_entry

app = create_window()
create_label(app)
create_exit(app)
create_add(app, add_entry(app))


app.mainloop()