import tkinter as tk
window = tk.Tk()
window.configure(bg = "#e8eef7")
window.geometry("320x260")

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="Play").pack(side="left", padx=5)
tk.Button(button_row, text="Pause").pack(side="right", padx=5)

window.mainloop()


pygame.mixer.music.load()
pygame.mixer.music.play()