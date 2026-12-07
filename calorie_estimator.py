import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import uuid

class CalorieEstimator(tk.Frame):
    def __init__(self, parent, back_callback, data_ref, save_callback):
        super().__init__(parent)
        self.back_callback = back_callback
        self.data = data_ref
        self.save_data = save_callback
        self.create_widgets()


    def create_widgets(self, prefill_exercise=None):
        frame = ttk.Frame(self)
        frame.pack(pady=8, padx=12, fill="both", expand=True)

        ttk.Label(frame, text="Calorie Estimator", font=("Times New Roman", 16)).pack(pady=6)

        form = ttk.Frame(frame)
        form.pack(pady=6)
        
        Box = "Select Workout Exercise"
        Box2 = "Select intensity"

        # Exercise dropdown
        ttk.Label(form, text="Enter an exercise:").grid(row=0, column=0, sticky="w", pady=6)
        default_options = [
            "Bench Press",
            "Cycling",
            "Dancing",
            "Deadlift",
            "Hiking",
            "Jump Rope",
            "Pilates",
            "Push-ups",
            "Rollerblading",
            "Running",
            "Squats",
            "Stretching",
            "Swimming",
            "Walking",
            "Yoga"
        ]

        all_options = list(dict.fromkeys(default_options))
        self.exercise_entry = ttk.Combobox(
            form,
            values=all_options,
            width=38,
            state="readonly"  
            )
        self.exercise_entry.set(Box)
        self.exercise_entry.grid(row=0, column=1, pady=6, padx=6)
        # Intensity dropdown
        ttk.Label(form, text="Enter the intensity").grid(row=1, column=0, sticky="w", pady=6)
        intensity_options = ["Low", "Medium", "High"]
        self.intensity_entry = ttk.Combobox(
            form, 
            values=intensity_options, 
            width=34, 
            state="readonly")
        self.intensity_entry.set(Box2)
        self.intensity_entry.grid(row=1, column=1, pady=6, padx=6)

        # Duration entry
        ttk.Label(form, text="Duration (minutes):").grid(row=2, column=0, sticky="w", pady=6)
        self.duration_entry = ttk.Entry(form, width=36)
        self.duration_entry.grid(row=2, column=1, pady=6, padx=6)

        # Buttons
        buttons = ttk.Frame(frame)
        buttons.pack(pady=12)
        ttk.Button(buttons, text="Estimate Calories", command=self.estimate_calories).pack(side="left", padx=6)
        ttk.Button(buttons, text="⬅ Back to Menu", command=self.back_callback).pack(side="left", padx=6)

        # Result label
        self.calorie_result = ttk.Label(frame, text="", font=("Arial", 12))
        self.calorie_result.pack(pady=8)

        # Prefill exercise if given
        if prefill_exercise:
            self.exercise_entry.set(prefill_exercise)

    def estimate_calories(self):
        Box = "Select Workout Exercise"
        Box2 = "Select intensity"
        
        CALORIE_RATES = {
            "running": 12.0, "cycling": 8.0, "hiking": 10.0,
            "push ups": 7.0, "pushups": 7.0, "swimming": 11.0,
            "jump rope": 13.0, "jumprope": 13.0, "squats": 6.0,
            "yoga": 3.0, "walking": 4.0, "dancing": 6.5,
            "bench press": 6.5, "deadlift": 8.0, "pilates": 4.0,
            "stretching": 2.5
        }

        exercise_raw = (self.exercise_entry.get() or "").strip()
        duration_str = (self.duration_entry.get() or "").strip()
        intensity = (self.intensity_entry.get() or "").strip()

        
        if exercise_raw == Box:
            messagebox.showerror("Error", "Please select an exercise.")
            return

        if intensity == Box2:
            messagebox.showerror("Error", "Please select an intensity.")
            return
        
        if not duration_str:
           messagebox.showerror("Error", "Please enter duration.")
           return
 
        if float(duration_str) <0:
            messagebox.showerror("Error", "Please enter duration again.")
            return
        
        try:
            duration = float(duration_str)
        except ValueError:
            messagebox.showerror("Error", "Duration must be a number.")
            return

        key = exercise_raw.lower().replace("_", " ").replace("-", " ").strip()
        rate = CALORIE_RATES.get(key)
        if rate is None:
            # check for partial match
            for k in CALORIE_RATES:
                if key.startswith(k):
                    rate = CALORIE_RATES[k]
                    break

        if rate is None:
            known = ", ".join(sorted(CALORIE_RATES.keys()))
            messagebox.showerror("Unknown exercise", f"Exercise not recognized. Known examples: {known}")
            return

        multiplier = 1
        if intensity.lower() == "medium":
            multiplier = 1.5
        elif intensity.lower() == "high":
            multiplier = 2.5

        calories = rate * duration * multiplier
        self.calorie_result.config(text=f"Calories burned: {calories:.2f} kcal")

        # save to data
        entry = {
            "id":str(uuid.uuid4()),
            "exercise": exercise_raw,
            "duration": duration,
            "intensity": intensity,
            "calories": calories,
            "timestamp": datetime.now().strftime("%d-%m-%Y")
        }
        self.data.setdefault("calorie_history", []).append(entry)
        self.save_data(self.data) 
        # save file if your data manager has a save method
        
        self.data_manager.save()
