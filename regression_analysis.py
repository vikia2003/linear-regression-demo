import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Linear Regression Analysis")
app.geometry("900x600")
app.configure(fg_color="#FFFFFF")

x_data = []
y_data = []

degree_visible = False

def add_point():
    try:
        x = float(x_value_entry.get())
        y = float(y_value_entry.get())
    except ValueError:
        return
    
    if x < 0 or y < 0:
        return
    
    x_data.append(x)
    y_data.append(y)
    ax.plot(x, y, 'o')
    for line in ax.lines:
        if line.get_marker() == 'None':
            line.remove()
    ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True))
    canvas.draw()

def fit_linear():
    if len(x_data) < 2:
        return
    x = np.array(x_data)
    y = np.array(y_data)
    x_min = min(x_data)
    coeffs = np.polyfit(x - x_min, y, 1)
    line = np.polyval(coeffs, x - x_min)
    ax.plot(x, line)
    canvas.draw()

def fit_poly():
    global degree_visible
    if not degree_visible:
        degree_frame.pack(fill = "x", pady = (0, 8), before = btn_grid_frame)
        degree_visible = True
        return
    try:
        degree = int(degree_entry.get())
        print(degree, len(x_data))
    except ValueError:
        return
    
    x_min = min(x_data)
    x_centered = np.array(x_data) - x_min
    y = np.array(y_data)

    coeffs = np.polyfit(x_centered, y, degree)

    x_smooth = np.linspace(min(x_data), max(x_data), 300)
    x_smooth_centered = x_smooth - x_min
    curve = np.polyval(coeffs, x_smooth_centered)

    for line in ax.lines:
        if line.get_marker() == 'None':
            line.remove()
    ax.plot(x_smooth, curve)
    canvas.draw()

def clear():
    x_data.clear()
    y_data.clear()
    ax.cla()
    ax.set_xlabel("x", color="#1B3A4B")
    ax.set_ylabel("y", color="#1B3A4B")
    canvas.draw()

def plot_ssres():
    global degree_visible
    if not degree_visible:
        degree_frame.pack(fill = "x", pady = (0, 8), before = btn_grid_frame)
        degree_visible = True
        return
    try:
        max_degree = int(degree_entry.get())
    except ValueError:
        return

    if len(x_data) < 2 or max_degree < 1:
        return
            
    x_min = min(x_data)
    x_centered = np.array(x_data) - x_min
    y = np.array(y_data)
    
    degrees = []
    ssres_values = []
    
    for d in range(1, max_degree + 1):
        error_coeffs = np.polyfit(x_centered, y, d)
        y_pred = np.polyval(error_coeffs, x_centered)
        ss_res = np.sum((y - y_pred) ** 2)
        degrees.append(d)
        ssres_values.append(ss_res)

    pop = ctk.CTkToplevel(app)
    pop.title("SSres vs degree")
    pop.geometry("500x400")
    pop.configure(fg_color = "#FFFFFF")

    pop.attributes("-topmost", True)
    pop.focus_force()

    fig_pop, ax_pop = plt.subplots(figsize = (5, 4))
    fig_pop.tight_layout()
    ax_pop.plot(degrees, ssres_values, 'o-', color = "#5BA4CF", linewidth = 2)
    ax_pop.set_xlabel("Polynomial degree", color = "#1B3A4B", fontname = "Montserrat")
    ax_pop.set_ylabel("SSres", color = "#1B3A4B", fontname = "Montserrat")
    ax_pop.xaxis.set_major_locator(plt.MaxNLocator(integer = True))
    ticks = list(ax_pop.get_xticks()) + [max(degrees)]
    ax_pop.set_xticks(sorted(set(ticks)))
    canvas_pop = FigureCanvasTkAgg(fig_pop, master = pop)
    canvas_pop.get_tk_widget().pack(expand = True, fill = "both", padx = 10, pady = 10)
    canvas_pop.draw()

def show_main_frame():
    global x_value_entry, y_value_entry, ax, canvas, degree_entry, degree_frame, btn_grid_frame
    landing_frame.pack_forget()
    
    main_frame = ctk.CTkFrame(master = app, fg_color = "transparent")
    main_frame.pack(expand = True)
    controls_frame = ctk.CTkFrame(master = main_frame, fg_color = "transparent")
    plot_frame = ctk.CTkFrame(master = main_frame, fg_color = "transparent")
    controls_frame.pack(side = "left", padx = (20, 0))
    plot_frame.pack(side = "left")

    x_frame = ctk.CTkFrame(master = controls_frame, fg_color = "transparent")
    x_frame.pack(fill = "x", pady = (0, 8))
    x_label = ctk.CTkLabel(
        master = x_frame,
        text = "x value",
        text_color = "#1B3A4B",
        font = ("Montserrat", 15),
        width = 80,
        anchor = "w"
    )
    x_value_entry = ctk.CTkEntry(
        width = 75,
        master = x_frame,
        border_color = "#5BA4CF"
    )
    x_label.pack(side = "left") 
    x_value_entry.pack(side="left", fill="x", expand=True, padx = (0, 8))

    y_frame = ctk.CTkFrame(master = controls_frame, fg_color = "transparent")
    y_frame.pack(fill = "x", pady = (0, 8))
    y_label = ctk.CTkLabel(
        master = y_frame,
        text = "y value",
        text_color = "#1B3A4B",
        font = ("Montserrat", 15),
        width = 80,
        anchor = "w"
    )
    y_value_entry = ctk.CTkEntry(
        width = 75,
        master = y_frame,
        border_color = "#5BA4CF"
    )
    y_label.pack(side = "left")
    y_value_entry.pack(side="left", fill="x", expand=True, padx = (0, 8))

    degree_frame = ctk.CTkFrame(master = controls_frame, fg_color = "transparent")
    degree_label = ctk.CTkLabel(
        master = degree_frame,
        text = "Degree",
        text_color = "#1B3A4B",
        font = ("Montserrat", 15),
        width = 80,
        anchor = "w"
    )
    degree_entry = ctk.CTkEntry(
        master = degree_frame,
        border_color = "#5BA4CF"
    )
    degree_label.pack(side = "left")
    degree_entry.pack(side = "left", fill = "x", expand = True, padx = (0, 8))

    btn_grid_frame = ctk.CTkFrame(master = controls_frame, fg_color = "transparent")
    btn_grid_frame.pack(anchor = "e", pady = (8, 0))

    add_point_btn = ctk.CTkButton(
        master = btn_grid_frame,
        text = "Add point",
        width = 120,
        height = 32,
        corner_radius = 8,
        fg_color = "#5BA4CF",
        hover_color = "#2E6B8A",
        text_color = "white",
        font = ("Montserrat", 14),
        command = add_point
    )
    add_point_btn.grid(row = 0, column = 0, padx = 4, pady = 4)

    fit_linear_btn = ctk.CTkButton(
            master = btn_grid_frame,
            text = "Linear fit",
            width = 120,
            height = 32,
            corner_radius = 8,
            fg_color = "#5BA4CF",
            hover_color = "#2E6B8A",
            text_color = "white",
            font = ("Montserrat", 14),
            command = fit_linear
    )
    fit_linear_btn.grid(row = 0, column = 1, padx = 4, pady = 4)

    fit_poly_btn = ctk.CTkButton(
        master = btn_grid_frame,
        text = "Polynomial fit",
        width = 120,
        height = 32,
        corner_radius = 8,
        fg_color = "#5BA4CF",
        hover_color = "#2E6B8A",
        text_color = "white",
        font = ("Montserrat", 14),
        command = fit_poly
    )
    fit_poly_btn.grid(row = 1, column = 0, padx = 4, pady = 4)

    plot_ssres_btn = ctk.CTkButton(
        master = btn_grid_frame,
        text = "Plot SSres",
        width = 120,
        height = 32,
        corner_radius = 8,
        fg_color = "#5BA4CF",
        hover_color = "#2E6B8A",
        text_color = "white",
        font = ("Montserrat", 14),
        command = plot_ssres
    )
    plot_ssres_btn.grid(row = 1, column = 1, padx = 4, pady = 4)

    clear_btn = ctk.CTkButton(
        master = btn_grid_frame,
        text = "Clear",
        width = 248,
        height = 32,
        corner_radius = 8,
        fg_color = "white",
        text_color = "#5BA4CF",
        border_color = "#5BA4CF",
        border_width = 1,
        font = ("Montserrat", 14),
        command = clear,
        hover_color = "#E8F4FD"
    )
    clear_btn.grid(row = 2, column = 0, columnspan = 2, padx = 4, pady = 4)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.set_xlabel("x", color="#1B3A4B")
    ax.set_ylabel("y", color="#1B3A4B")
    canvas = FigureCanvasTkAgg(fig, master = plot_frame)
    canvas.get_tk_widget().pack(expand = True)
    canvas.draw()

def show_landing():
    landing_frame.pack(expand = True)

landing_frame = ctk.CTkFrame(master = app, fg_color = "transparent")
landing_frame.pack(expand = True)

title = ctk.CTkLabel(
    master = landing_frame,
    text = "Linear Regression Analysis",
    text_color = "#1B3A4B",
    font = ("Montserrat", 28, "bold")
)
title.pack(pady = (80, 35))

names_frame = ctk.CTkFrame(master = landing_frame, fg_color = "transparent")

btn_start = ctk.CTkButton(
    master = landing_frame,
    text = "Start",
    width = 150,
    height = 45,
    corner_radius = 10,
    fg_color = "#5BA4CF",
    hover_color = "#2E6B8A",
    text_color = "white",
    font = ("Montserrat", 14),
    command = show_main_frame
)
btn_start.pack()



app.mainloop()