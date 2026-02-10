import tkinter as tk
import calendar

def show_calendar():
    year = int(year_entry.get())
    cal_text.delete("1.0", tk.END)
    cal_text.insert(tk.END, calendar.calendar(year))

# Create window
root = tk.Tk()
root.title("Full Year Calendar")
root.geometry("900x600")

# Year input
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

tk.Label(top_frame, text="2026:", font=("Arial", 12)).pack(side=tk.LEFT)
year_entry = tk.Entry(top_frame, width=10, font=("Arial", 12))
year_entry.pack(side=tk.LEFT, padx=5)

tk.Button(top_frame, text="Show Calendar", command=show_calendar).pack(side=tk.LEFT)

# Calendar display
cal_text = tk.Text(root, font=("Courier", 10))
cal_text.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()
