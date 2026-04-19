import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

root = tk.Tk()
root.title("📷 Smart Image Viewer")
root.geometry("1000x650")
root.configure(bg="#1e1e2e")
root.resizable(True, True)

folder_path = filedialog.askdirectory(title="Select Image Folder")

image_files = []
if folder_path:
    for f in os.listdir(folder_path):
        if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
            image_files.append(os.path.join(folder_path, f))

if not image_files:
    messagebox.showerror("Error", "No supported images found!")
    root.destroy()
    exit()

current_index = 0
zoom_level = 1.0
slideshow_running = False
base_image = None

header = tk.Label(
    root,
    text="Smart Image Viewer",
    font=("Segoe UI", 20, "bold"),
    bg="#1e1e2e",
    fg="#ffffff"
)
header.pack(pady=10)

canvas_frame = tk.Frame(root, bg="#1e1e2e")
canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

canvas = tk.Canvas(canvas_frame, bg="#000000", highlightthickness=0)
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

v_scroll = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=canvas.yview)
v_scroll.pack(side=tk.RIGHT, fill=tk.Y)

canvas.configure(yscrollcommand=v_scroll.set)

def show_image():
    global base_image
    img = Image.open(image_files[current_index])
    base_image = img.copy()
    fit_image()

def fit_image():
    canvas.delete("all")

    cw, ch = canvas.winfo_width(), canvas.winfo_height()
    if cw < 10 or ch < 10:
        return

    img = base_image.copy()
    w, h = img.size
    scale = min(cw / w, ch / h) * zoom_level

    img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    photo = ImageTk.PhotoImage(img)

    canvas.create_image(cw // 2, ch // 2, image=photo, anchor=tk.CENTER)
    canvas.image = photo
    canvas.config(scrollregion=canvas.bbox(tk.ALL))

    status_label.config(text=f"Image {current_index + 1} / {len(image_files)}")

def next_image():
    global current_index, zoom_level
    if current_index < len(image_files) - 1:
        current_index += 1
        zoom_level = 1.0
        show_image()

def prev_image():
    global current_index, zoom_level
    if current_index > 0:
        current_index -= 1
        zoom_level = 1.0
        show_image()

def zoom_in():
    global zoom_level
    zoom_level += 0.1
    fit_image()

def zoom_out():
    global zoom_level
    if zoom_level > 0.2:
        zoom_level -= 0.1
        fit_image()

def start_slideshow():
    global slideshow_running
    slideshow_running = True
    run_slideshow()

def stop_slideshow():
    global slideshow_running
    slideshow_running = False

def run_slideshow():
    if slideshow_running:
        next_image()
        root.after(2000, run_slideshow)

def stylish_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 11, "bold"),
        bg="#3b82f6",
        fg="white",
        activebackground="#2563eb",
        activeforeground="white",
        bd=0,
        padx=15,
        pady=8,
        cursor="hand2"
    )

control_panel = tk.Frame(root, bg="#111827")
control_panel.pack(fill=tk.X, pady=5)

stylish_button(control_panel, "⏮ Previous", prev_image).pack(side=tk.LEFT, padx=6, pady=8)
stylish_button(control_panel, "⏭ Next", next_image).pack(side=tk.LEFT, padx=6)
stylish_button(control_panel, "➕ Zoom In", zoom_in).pack(side=tk.LEFT, padx=6)
stylish_button(control_panel, "➖ Zoom Out", zoom_out).pack(side=tk.LEFT, padx=6)

stylish_button(control_panel, "▶ Slideshow", start_slideshow).pack(side=tk.LEFT, padx=15)
stylish_button(control_panel, "⏹ Stop", stop_slideshow).pack(side=tk.LEFT, padx=6)

tk.Button(
    control_panel,
    text="❌ Exit",
    command=root.destroy,
    font=("Segoe UI", 11, "bold"),
    bg="#ef4444",
    fg="white",
    bd=0,
    padx=15,
    pady=8,
    cursor="hand2"
).pack(side=tk.RIGHT, padx=10)

status_label = tk.Label(
    root,
    text="",
    font=("Segoe UI", 10),
    bg="#1e1e2e",
    fg="#9ca3af"
)
status_label.pack(pady=5)

canvas.bind("<Configure>", lambda e: fit_image())

show_image()
root.mainloop()
