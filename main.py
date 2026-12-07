import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import json
from datetime import datetime
import os
import uuid
from workout_planner import WorkoutPlanner
from calorie_estimator import CalorieEstimator
from exercise_log import ExerciseLogFrame
anchor = "center"

# -----------------------------
# Data file (keeps user upload path in mind)
# -----------------------------
DATA_FILE = "fitness_data.json"

# -----------------------------
# Mapping: workout category -> exercises
# -----------------------------
EXERCISE_OPTIONS = {
    "Cardio": ["Running", "Cycling", "Swimming", "Jump Rope"],
    "Strength": ["Push-ups", "Squats", "Deadlift", "Bench Press"],
    "Mind-body": ["Yoga", "Pilates", "Stretching"],
    "Fun": ["Dancing", "Hiking", "Rollerblading"]
}
# -----------------------------
# Utilities: load / save JSON
# -----------------------------
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"workouts": [], "exercise_log": [], "calorie_history": []}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {"workouts": [], "exercise_log": [], "calorie_history": []}

def save_data(data_obj):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data_obj, f, indent=4, ensure_ascii=False)

data = load_data()

# -----------------------------
# Main App
# -----------------------------
class FitnessApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Fitness & Workout Assistant")
        self.geometry("720x520")
        self.minsize(540, 380)
        
        self.container = ttk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.main_menu()

        style = ttk.Style(self)
        style.theme_use("default")


        style.configure(
            "Planner.TButton",
            padding=8,
            background="#FFFFFF",
            foreground="black"
        )
        style.map("Planner.TButton", background=[("active", "#7aa7c2")])

        style.configure(
            "Log.TButton",
            padding=8,
            background="#FFFFFF",
            foreground="black"
        )
        style.map("Log.TButton", background=[("active", "#7aa7c2")])

        style.configure(
            "Calorie.TButton",
            padding=8,
            background="#FFFFFF",
            foreground="black"
        )
        style.map("Calorie.TButton", background=[("active", "#7aa7c2")])

        style.configure(
            "WTable.TButton",
            padding=6,
            background="#FFFFFF",
            foreground="black"
        ) 
        style.map("WTable.TButton", background=[("active", "#7aa7c2")])
        
        style.configure(
            "ETable.TButton",
            padding=6,
            background="#FAFAFA",
            foreground="black"
        ) 
        style.map("ETable.TButton", background=[("active", "#7aa7c2")])

        style.configure(
            "CTable.TButton",
            padding=6,
            background="#FFFFFF",
            foreground="black"
        ) 
        style.map("CTable.TButton", background=[("active", "#7aa7c2")])




    # -------------------------
    # Main Menu
    # -------------------------
    def main_menu(self):
        self.clear_screen()
        frame = ttk.Frame(self.container)
        frame.pack(expand=True)

        ttk.Label(frame, text="Fitness & Workout Assistant",font=("Times New Roman", 20)).pack(pady=24)

        ttk.Button(frame, text="Workout Planner",width=36, style="Planner.TButton",command=self.screen_workout).pack(pady=8)
        ttk.Button(frame, text="Exercise Log",width=36, style="Log.TButton",command=self.screen_log).pack(pady=8)
        ttk.Button(frame, text="Calorie Estimator",width=36, style="Calorie.TButton",command=self.screen_calorie).pack(pady=8)

        ttk.Separator(frame, orient="horizontal").pack(fill="x", pady=12)

        ttk.Button(frame, text="View Workout Table",width=36, style="WTable.TButton",command=self.screen_workout_table).pack(pady=6)
        ttk.Button(frame, text="View Exercise Log Table",width=36, style="ETable.TButton",command=self.screen_exercise_table).pack(pady=6)
        ttk.Button(frame, text="View Calories Table",width=36, style="CTable.TButton",command=self.screen_calories_burnt).pack(pady=6)

    # -------------------------
    # Workout Planner
    # -------------------------
    def screen_workout(self):
        self.clear_screen()
        wp=WorkoutPlanner(
            self.container,
            self.main_menu,
            data,
            save_data
        )
        wp.pack(fill="both", expand=True)


    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    # -------------------------
    # Exercise Log
    # -------------------------
    def screen_log(self):
        self.clear_screen()
        log_frame = ExerciseLogFrame(
            self.container,
            self.main_menu,
            data,
            save_data
        )
        log_frame.pack(fill="both", expand=True)
        
    # -------------------------
    # Calorie Estimator
    # -------------------------
    def screen_calorie(self):
        self.clear_screen()
        ce = CalorieEstimator(
            self.container,
            self.main_menu,
            data,
            save_data
        )
        ce.pack(fill="both", expand=True)

    # -------------------------
    # Workout Table
    # -------------------------
    def screen_workout_table(self):
        self.clear_screen()

        frame = ttk.Frame(self.container)
        frame.pack(fill="both", expand=True, padx=8, pady=8)

        header = ttk.Frame(frame)
        header.pack(fill="x")
        ttk.Label(header, text="Workout Table", font=("Times New Roman", 16)).pack(side="left", pady=6)
        btn_frame = ttk.Frame(header)
        btn_frame.pack(side="right")
        ttk.Button(btn_frame, text="Refresh", command=self.refresh_workout_table).pack(side="left", padx=6)
        ttk.Button(btn_frame,text="Delete Selected",command=self.delete_selected_workout).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="⬅ Back to Menu", command=self.main_menu).pack(side="left", padx=6)

        table_frame = ttk.Frame(frame)
        table_frame.pack(fill="both", expand=True, pady=8)

        columns = ("category", "starting_date", "end_date", "creation_date")
        self.workout_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)

        self.workout_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)
        self.workout_table.heading("category", text="Workout Category")
        self.workout_table.heading("starting_date", text="Start Date")
        self.workout_table.heading("end_date", text="End Date")
        self.workout_table.heading("creation_date", text="Creation Date")
        
        for col in columns:
            self.workout_table.heading(col, text=col.replace("_", " ").title(), anchor="center")
            self.workout_table.column(col, anchor="center")


        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.workout_table.yview)
        self.workout_table.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")

        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.workout_table.xview)
        self.workout_table.configure(xscrollcommand=hsb.set)
        hsb.pack(side="bottom", fill="x")

        self.workout_table.pack(side="left", fill="both", expand=True)

        self.refresh_workout_table()

    def refresh_workout_table(self):
        global data
        data = load_data()  # reload latest JSON

        if not hasattr(self, "workout_table"):
            return

        for row in self.workout_table.get_children():
            self.workout_table.delete(row)

        for w in data.get("workouts", []):
            self.workout_table.insert("", tk.END,
                                  values=(w.get("workout_category", ""),
                                          w.get("starting_date", ""),
                                          w.get("end_date", ""),
                                          w.get("created_at", "")))
            
    def delete_selected_workout(self):
        selected = self.workout_table.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to delete.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete the selected workout?"
        )
        if not confirm:
            return

        item = selected[0]
        values = self.workout_table.item(item, "values")

        category, start, end, created = values

        global data
        data = load_data()

        # Remove matching record from JSON
        data["workouts"] = [
            w for w in data.get("workouts", [])
            if not (
                w.get("workout_category") == category and
                w.get("starting_date") == start and
                w.get("end_date") == end and
                w.get("created_at") == created
            )
        ]

        save_data(data)

        # Remove from table UI
        self.workout_table.delete(item)

        messagebox.showinfo("Deleted", "Workout record deleted successfully.")

    # -------------------------
    # Exercise Log Table
    # -------------------------
    def screen_exercise_table(self):
        self.clear_screen()

        frame = ttk.Frame(self.container)
        frame.pack(fill="both", expand=True, padx=8, pady=8)

        header = ttk.Frame(frame)
        header.pack(fill="x")

        ttk.Label(header, text="Exercise Log Table", font=("Times New Roman", 16)).pack(side="left", pady=6)

        btn_frame = ttk.Frame(header)
        btn_frame.pack(side="right")

        ttk.Button(btn_frame, text="Refresh", command=self.refresh_exercise_table).pack(side="left", padx=6)
        ttk.Button(btn_frame,text="Delete Selected",command=self.delete_exercise_table).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="⬅ Back to Menu", command=self.main_menu).pack(side="left", padx=6)

        table_frame = ttk.Frame(frame)
        table_frame.pack(fill="both", expand=True, pady=8)

        columns = ("category", "exercise", "duration","intensity",  "date")
        self.exercise_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)

        self.exercise_table.heading("category", text="Category")
        self.exercise_table.heading("exercise", text="Exercise")
        self.exercise_table.heading("duration", text="Duration (min)")
        self.exercise_table.heading("intensity", text="Intensity")
        self.exercise_table.heading("date", text="Date")

        for col in columns:
            self.exercise_table.heading(col, text=col.replace("_", " ").title(), anchor="center")
            self.exercise_table.column(col, anchor="center")
            
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.exercise_table.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.exercise_table.xview)

        self.exercise_table.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        vsb.pack(side="right", fill="y")
        hsb.pack(side="bottom", fill="x")

        self.exercise_table.pack(side="left", fill="both", expand=True)

        self.refresh_exercise_table()


    def refresh_exercise_table(self):
        if not hasattr(self, "exercise_table"):
            return

        self.exercise_table.delete(*self.exercise_table.get_children())

        sorted_logs = sorted(data.get("exercise_log", []), key=lambda x: x.get("category", "").lower())
        for log in sorted_logs:
            self.exercise_table.insert("", tk.END, values=(
                log.get("category", ""),
                log.get("exercise", ""),
                log.get("duration", ""),
                log.get("Intensity",""),
                log.get("timestamp", "")
            ))
            
    def delete_exercise_table(self):
        selected = self.exercise_table.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to delete.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete the selected exercise record?"
        )
        if not confirm:
            return

        item = selected[0]
        values = self.exercise_table.item(item, "values")

        category, exercise, duration, intensity, date = values

        global data
        data = load_data()

        # Remove matching record from JSON
        data["exercise_log"] = [
            log for log in data.get("exercise_log", [])
            if not (
                log.get("category", "") == category and
                log.get("exercise", "") == exercise and
                str(log.get("duration", "")) == str(duration) and
                log.get("Intensity", "") == intensity and
                log.get("timestamp", "") == date
            )
        ]

        save_data(data)

        # Remove from table UI
        self.exercise_table.delete(item)

        messagebox.showinfo("Deleted", "Exercise record deleted successfully.")

    # -------------------------
    # Calories Burnt Table
    # -------------------------
    def screen_calories_burnt(self):
        self.clear_screen()

        frame = ttk.Frame(self.container)
        frame.pack(fill="both", expand=True, padx=8, pady=8)

        header = ttk.Frame(frame)
        header.pack(fill="x")
        ttk.Label(header, text="Calories Burn History", font=("Times New Roman" ,16)).pack(side="left", pady=6)
        btn_frame = ttk.Frame(header)
        btn_frame.pack(side="right")
        ttk.Button(btn_frame, text="Refresh", command=self.refresh_calories_table).pack(side="left", padx=6)
        ttk.Button(btn_frame,text="Delete Selected",command=self.delete_calories_table).pack(side="left", padx=6)
        ttk.Button(btn_frame, text="⬅ Back to Menu", command=self.main_menu).pack(side="left", padx=6)
        


        table_frame = ttk.Frame(frame)
        table_frame.pack(fill="both", expand=True, pady=8)

        columns = ("exercise_type", "calories_burnt", "date")
        self.calorie_table = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)
        
        for col in columns:
            self.calorie_table.heading(col, text=col.replace("_", " ").title(), anchor="center")
            self.calorie_table.column(col, anchor="center")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.calorie_table.yview)
        self.calorie_table.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        self.calorie_table.pack(side="left", fill="both", expand=True)

        self.refresh_calories_table()

    def refresh_calories_table(self):
        if not hasattr(self, "calorie_table"):
            return

        # Clear existing rows
        for row in self.calorie_table.get_children():
            self.calorie_table.delete(row)

        # Sort the data alphabetically by exercise
        sorted_data = sorted(
            data.get("calorie_history", []),
            key=lambda x: x.get("exercise", "").lower()  # lowercase for case-insensitive sorting
        )
    # Insert sorted rows
        for rec in sorted_data:
            self.calorie_table.insert(
                "",
                tk.END,
                values=(
                rec.get("exercise", ""),
                f"{rec.get('calories', 0):.2f}",
                rec.get("timestamp", "")
                )
            )
            
    def delete_calories_table(self):
        selected = self.calorie_table.selection()

        if not selected:
            messagebox.showwarning("No Selection", "Please select a record to delete.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete the selected calorie record?"
        )
        if not confirm:
            return

        item = selected[0]
        values = self.calorie_table.item(item, "values")

        exercise, calories, date = values

        global data
        data = load_data()

        # Remove matching record from JSON
        data["calorie_history"] = [
            rec for rec in data.get("calorie_history", [])
            if not (
                rec.get("exercise", "") == exercise and
                f"{rec.get('calories', 0):.2f}" == calories and
                rec.get("timestamp", "") == date
            )
        ]

        save_data(data)

        # Remove from table UI
        self.calorie_table.delete(item)

        messagebox.showinfo("Deleted", "Calorie record deleted successfully.")


    # -------------------------
    # Utility: Clear screen
    # -------------------------
    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

# -----------------------------
# Run
# -----------------------------
if __name__ == "__main__":
    app = FitnessApp()
    app.mainloop()
