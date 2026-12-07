# exercise_log_frame.py
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import uuid


EXERCISE_OPTIONS = {
    "Cardio": ["Running", "Cycling", "Swimming", "Jump Rope"],
    "Strength": ["Push-ups", "Squats", "Deadlift", "Bench Press"],
    "Mind-body": ["Yoga", "Pilates", "Stretching"],
    "Fun": ["Dancing", "Hiking", "Rollerblading"]
}


class ExerciseLogFrame(tk.Frame):
    def __init__(self, parent, back_callback, data_ref, save_callback):
        super().__init__(parent)
        self.back_callback = back_callback
        self.data = data_ref
        self.save_data = save_callback
        self.create_widgets()


    def create_widgets(self):
        text = "Select category"
        text2 = "Select exercise"
        text3 = "Select intensity"
        ttk.Label(self, text="Add Exercise Log", font=("Times New Roman", 16)).pack(pady=10)

        form = ttk.Frame(self)
        form.pack(pady=10)

        ttk.Label(form, text="Workout Category:").grid(row=0, column=0, sticky="w", pady=6)
        self.category_cb = ttk.Combobox(
            form,
            values=list(EXERCISE_OPTIONS.keys()),
            state="readonly",
            width=30
        )
        self.category_cb.set(text)
        self.category_cb.grid(row=0, column=1, pady=6, padx=6)
        self.category_cb.bind("<<ComboboxSelected>>", self.update_exercise_list)

        ttk.Label(form, text="Exercise Name:").grid(row=1, column=0, sticky="w", pady=6)
        self.exercise_cb = ttk.Combobox(form, state="readonly", width=30)
        self.exercise_cb.set(text2)
        self.exercise_cb.grid(row=1, column=1, pady=6, padx=6)

        ttk.Label(form, text="Intensity:").grid(row=2, column=0, sticky="w", pady=6)
        self.intensity_cb = ttk.Combobox(
            form,
            values=["Low", "Medium", "High"],
            state="readonly",
            width=30
        )
        self.intensity_cb.set(text3)
        self.intensity_cb.grid(row=2, column=1, pady=6, padx=6)
        
        ttk.Label(form, text="Duration (minutes):").grid(row=3, column=0, sticky="w", pady=6)
        self.duration_entry = ttk.Entry(form, width=32)
        self.duration_entry.grid(row=3, column=1, pady=6, padx=6)

        btns = ttk.Frame(self)
        btns.pack(pady=12)
        ttk.Button(btns, text="Save Exercise", command=self.save_log).pack(side="left", padx=6)
        ttk.Button(btns, text="⬅ Back to Menu", command=self.back_callback).pack(side="left", padx=6)

    def update_exercise_list(self, event=None):
        category = self.category_cb.get()
        self.exercise_cb["values"] = EXERCISE_OPTIONS.get(category, [])
        self.exercise_cb.set("Select exercise")

    def save_log(self):
        category = self.category_cb.get()
        exercise = self.exercise_cb.get()
        intensity = self.intensity_cb.get()
        duration = self.duration_entry.get()

        if category.startswith("Select") or exercise.startswith("Select") or intensity.startswith("Select") or not duration:
            messagebox.showerror("Error", "Please complete all selections")
            return

        try:
            duration = float(duration)
        except ValueError:
            messagebox.showerror("Error", "Duration must be a number")
            return
        
        if float(duration) < 0:
            messagebox.showerror("Error", "Enter Duration Again")
            return

        entry = {
            "id":str(uuid.uuid4()),
            "category": category,
            "exercise": exercise,
            "Intensity": intensity,
            "duration": duration,
            "timestamp": datetime.now().strftime("%d-%m-%Y")
        }

        self.data.setdefault("exercise_log", []).append(entry)
        self.save_data(self.data) 

        messagebox.showinfo("Saved", "Exercise log added")

