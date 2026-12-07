import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
from datetime import datetime, timedelta
import json
import os
import uuid


category_list = ["Cardio", "Strength", "Mind-body", "Fun"]


# ---------------- Workout Planner Frame ----------------
class WorkoutPlanner(tk.Frame):
    def __init__(self, parent, back_callback, data_ref, save_callback):
        super().__init__(parent)
        self.back_callback = back_callback
        self.data = data_ref
        self.save_data = save_callback
        self.create_widgets()


    def create_widgets(self):
        ttk.Label(self, text="Workout Planner", font=("Times New Roman", 16)).pack(pady=6)

        form = ttk.Frame(self)
        form.pack(pady=6)

        # Workout category
        ttk.Label(form, text="Workout category:").grid(row=0, column=0, sticky="w", pady=6)

        # Sort the category list alphabetically
        sorted_categories = sorted(category_list)

        self.workout_category_entry = ttk.Combobox(
        form,
        values=sorted_categories,
        width=38,
        state="readonly"  
        )
        self.workout_category_entry.set("Select Workout Category")
        self.workout_category_entry.grid(row=0, column=1, pady=6, padx=6)


        # Start date
        ttk.Label(form, text="Starting Date:").grid(row=1, column=0, sticky="w", pady=6)
        self.workout_date_picker = DateEntry(
            form,
            width=20,
            date_pattern="dd-mm-yyyy",
            state="readonly",       
            mindate=datetime.today()
        )
        self.workout_date_picker.grid(row=1, column=1, pady=6, padx=6)

        # End date
        ttk.Label(form, text="End Date:").grid(row=2, column=0, sticky="w", pady=6)
        self.workout_end_date_picker = DateEntry(
            form,
            width=20,
            date_pattern="dd-mm-yyyy",
            state="readonly",    
            mindate=datetime.today()
            )
        self.workout_end_date_picker.grid(row=2, column=1, pady=6, padx=6)

     

        # Buttons
        buttons = ttk.Frame(self) 
        buttons.pack(pady=12)

        ttk.Button(buttons, text="Add Workout", command=self.add_workout).pack(side="left", padx=6)
        ttk.Button(buttons, text="⬅ Back to Menu", command=self.back_callback).pack(side="left", padx=6)

    def add_workout(self):
        PLACEHOLDER = "Select Workout Category"
        category_list = ["Cardio", "Strength", "Mind-body", "Fun"]

        category = self.workout_category_entry.get().strip()
        start_date = self.workout_date_picker.get_date()
        end_date = self.workout_end_date_picker.get_date()

        # Validate category
        if category == PLACEHOLDER:
            messagebox.showerror("Error", "Please select a workout category.")
            return
        

        
        
        # Save workout
        entry = {
            "id":str(uuid.uuid4()),
            "workout_category": category,
            "starting_date": start_date.strftime("%d-%m-%Y"),
            "end_date": end_date.strftime("%d-%m-%Y"),
            "created_at": datetime.now().strftime("%d-%m-%Y")
        }

        self.data.setdefault("workouts", []).append(entry)
        self.save_data(self.data)


        messagebox.showinfo(
            "Workout Added",
            "Motivational Quote of the Day\nThe only bad workout is the one that didn't happen."
        )

        # Reset fields
        self.workout_category_entry.set(PLACEHOLDER)
        self.workout_date_picker.set_date(datetime.today())
        self.workout_end_date_picker.set_date(datetime.today())



