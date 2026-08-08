from tkinter import *
from tkinter import ttk
import intercept

root = Tk()
root.title("Zo 4.0")

window_width = 400
window_height = 300
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.minsize(width=480, height=200)

center_x = int(screen_width / 2 - window_width / 2)
center_y = int(screen_height / 2 - window_height / 2)
root.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

style = ttk.Style()
style.configure(
    "Red.TButton",
    foreground="red",
    font=("Arial", 14),
    padding=(0, 0, 0, 0)
)

guide_label = ttk.Label(root,text="Вход-Выход")
guide_label.pack()

###
scroll_container = ttk.Frame(root)
scroll_container.pack(fill="both", expand=True, padx=5, pady=(0, 80))

canvas = Canvas(scroll_container, highlightthickness=0, bg=root.cget("bg"), height=100)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(scroll_container, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

list_frame = ttk.Frame(canvas)
canvas_window = canvas.create_window((0, 0), window=list_frame, anchor="nw")


def update_scroll_region(event):
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.configure(height=min(list_frame.winfo_reqheight(), 250))


list_frame.bind("<Configure>", update_scroll_region)


def update_canvas_width(event):
    canvas.itemconfig(canvas_window, width=event.width)


canvas.bind("<Configure>", update_canvas_width)


def on_mouse_wheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


canvas.bind_all("<MouseWheel>", on_mouse_wheel)


###


def add_field():
    row_frame = ttk.Frame(list_frame)
    row_frame.pack(fill="x", pady=5, padx=10)

    entry_in = ttk.Entry(row_frame, font=("Arial", 12))
    entry_in.pack(side="left", expand=True, fill="x", padx=(0, 5))

    entry_out = ttk.Entry(row_frame, font=("Arial", 12))
    entry_out.pack(side="left", expand=True, fill="x", padx=(0, 5))

    delete_btn = ttk.Button(
        row_frame,
        text="✖️",
        style="Toolbutton",
        command=lambda: row_frame.destroy(),
        width=-1
    )
    delete_btn.pack(side="right")

    entry_in.focus()


def add_field_filled(text1, text2):
    row_frame = ttk.Frame(list_frame)
    row_frame.pack(fill="x", pady=5, padx=10)

    entry_in = ttk.Entry(row_frame, font=("Arial", 12))
    entry_in.pack(side="left", expand=True, fill="x", padx=(0, 5))
    entry_in.insert(0, text1)

    entry_out = ttk.Entry(row_frame, font=("Arial", 12))
    entry_out.pack(side="left", expand=True, fill="x", padx=(0, 5))
    entry_out.insert(0, text2)

    delete_btn = ttk.Button(
        row_frame,
        text="✖️",
        style="Toolbutton",
        command=lambda: row_frame.destroy(),
        width=-1
    )
    delete_btn.pack(side="right")

def swap_work():
    intercept.Work_flag ^= 1
    if intercept.Work_flag:
        go_button.configure(text="⏸️")
    else:
        go_button.configure(text="▶️")


btn_container = ttk.Frame(root)
btn_container.place(
    relx=0.5,
    rely=1,
    anchor="s"
)

btn_add = ttk.Button(btn_container, text="➕", command=add_field, style="Toolbutton")
btn_add.grid(row=0, column=0, padx=5, pady=5, sticky="e")

go_button = ttk.Button(btn_container, text="️▶️", command=swap_work, style="Toolbutton")
go_button.grid(row=0, column=1, padx=5, pady=5, sticky="w")

exit_button = ttk.Button(btn_container, text="Вiход", command=root.destroy, style="Red.TButton")
exit_button.grid(row=1, column=0, columnspan=2)

def init():
    for data in intercept.vals.keys():
        add_field_filled(data, intercept.vals[data])


def get_all_inputs():
    intercept.vals.clear()
    for row in list_frame.winfo_children():

        row_elements = row.winfo_children()

        if row_elements:
            entry_widget = row_elements[0]
            out_widget = row_elements[1]
            text_value = entry_widget.get()
            out_value = out_widget.get()
            intercept.vals[text_value] = out_value


def log():
    # print(root.winfo_width(), root.winfo_height(), intercept.Work_flag)
    get_all_inputs()
    root.after(500, log)

init()
log()

intercept.listener.start()
root.mainloop()
intercept.listener.stop()
