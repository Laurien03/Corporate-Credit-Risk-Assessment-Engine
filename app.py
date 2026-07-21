import customtkinter as ctK
from tkinter import messagebox
from data_loader import BankruptcyDatasetLoader
import numpy as np
from main import main


class RiskAssessmentApp:
    def __init__(self, feature_names):
        self.window = ctK.CTk()
        self.window.title("Corporate Credit Risk Assessment")
        self.window.geometry("1400x900")
        # data
        self.feature_names = feature_names
        self.entries = {}
        self.answers = {}
        # Pagination
        self.questions_per_page = 5
        self.current_page = 0
        # Main container
        self.main_frame = ctK.CTkFrame(
            master=self.window,
            fg_color="#111827"
        )
        self.main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=30
        )
        self.create_form()

    def run(self):
        self.window.mainloop()  # keeps the window open

    def create_form(self):

        # Clear the previous page
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        start = self.current_page * self.questions_per_page
        end = start + self.questions_per_page

        page_features = self.feature_names[start:end]

        title = ctK.CTkLabel(
            master=self.main_frame,
            text=f"Corporate Credit Risk Assessment\n\nPage {self.current_page + 1}",
            font=("Arial", 24, "bold"),
            text_color="white"
        )

        title.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(20, 15)
        )

        subtitle = ctK.CTkLabel(
            master=self.main_frame,
            text="Please complete all financial information accurately.\nAll fields are required and numeric values only.",
            font=("Arial", 14),
            text_color="#C9D1D9",
            justify="center"
        )

        subtitle.grid(
            row=1,
            column=0,
            columnspan=2,
            pady=(0, 30)
        )
        for row, feature in enumerate(page_features, start=2):

            label = ctK.CTkLabel(
                master=self.main_frame,
                text=feature,
                text_color="white"
            )

            label.grid(
                row=row,
                column=0,
                padx=20,
                pady=15,
                sticky="w"
            )

            entry = ctK.CTkEntry(
                master=self.main_frame,
                width=300
            )

# Restore previously entered answer
            if feature in self.answers:
                entry.insert(0, self.answers[feature])

            entry.grid(
                row=row,
                column=1,
                padx=20,
                pady=15
            )

            self.entries[feature] = entry
            button_row = len(page_features) + 2

        if self.current_page > 0:

            previous_button = ctK.CTkButton(
                master=self.main_frame,
                text="Previous",
                command=self.previous_page
            )

            previous_button.grid(
                row=button_row,
                column=0,
                pady=30
            )

        last_page = (
            (self.current_page + 1) * self.questions_per_page
            >= len(self.feature_names)
        )

        if last_page:

            submit_button = ctK.CTkButton(
                master=self.main_frame,
                text="Submit",
                command=self.submit_form
            )

            submit_button.grid(
                row=button_row,
                column=1,
                pady=30
            )

        else:

            next_button = ctK.CTkButton(
                master=self.main_frame,
                text="Next",
                command=self.next_page
            )

            next_button.grid(
                row=button_row,
                column=1,
                pady=30
            )

    def submit_form(self):

        # Save answers from the current page
        for feature, entry in self.entries.items():
            self.answers[feature] = entry.get().strip()

        company_features = []

        for feature in self.feature_names:

            value = self.answers.get(feature, "").strip()

            if value == "":
                messagebox.showerror(
                    "Incomplete Form",
                    "Please make sure all questions are completed before submitting."
                )
                return

            try:
                company_features.append(float(value))

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Please make sure every answer is numeric."
                )
                return

        company_features = np.array(company_features).reshape(1, -1)

        main(company_features)

        messagebox.showinfo(
            "Application Submitted",
            "Thank you.\n\nYour application has been received.\n\nOur credit analysts will review the information provided and communicate the lending decision after the assessment has been completed."
        )

        self.window.destroy()

    def next_page(self):

        start = self.current_page * self.questions_per_page
        end = start + self.questions_per_page

        for feature in self.feature_names[start:end]:

            value = self.entries[feature].get().strip()

            if value == "":
                messagebox.showerror(
                    "Incomplete Page",
                    "Please complete all questions on this page before continuing."
                )
                return

            try:
                float(value)

            except ValueError:
                messagebox.showerror(
                    "Invalid Input",
                    "Please make sure every answer is numeric."
                )
                return

            # Save the user's answer
            self.answers[feature] = value

        self.current_page += 1

    # Clear the old widgets dictionary
        self.entries.clear()

        self.create_form()

    def previous_page(self):

        start = self.current_page * self.questions_per_page
        end = start + self.questions_per_page

    # Save answers from the current page before leaving it
        for feature in self.feature_names[start:end]:
            self.answers[feature] = self.entries[feature].get().strip()

        if self.current_page > 0:
            self.current_page -= 1

            # Remove the old page's widgets
            self.entries.clear()

            # Build the previous page
            self.create_form()


if __name__ == "__main__":
    loader = BankruptcyDatasetLoader()
    loader.load_dataset()
    loader.split_features_target()

    app = RiskAssessmentApp(loader.X.columns.tolist())
    app.run()
