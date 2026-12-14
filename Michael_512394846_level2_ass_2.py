import tkinter as tk
from tkinter import messagebox, simpledialog

class PharmacyInventorySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Inventory System")

        self.medicines = []
        self.prescription_medicines = []

        self.create_main_menu()

    def create_main_menu(self):
        self.clear_window()

        frame = tk.Frame(self.root)
        frame.pack(pady=20)

        tk.Label(frame, text="Pharmacy Inventory System", font=('Helvetica', 16)).pack(pady=10)

        tk.Button(frame, text="Medicine Sub-system", command=self.create_medicine_frame).pack(pady=5)
        tk.Button(frame, text="Prescription Medicine Sub-system", command=self.create_prescription_frame).pack(pady=5)
        tk.Button(frame, text="Exit System", command=self.root.quit).pack(pady=5)

    def create_medicine_frame(self):
        self.clear_window()
        self.medicine_frame = tk.Frame(self.root)
        self.medicine_frame.pack()

        tk.Label(self.medicine_frame, text="Medicine Sub-system", font=('Helvetica', 14)).grid(row=0, column=0, columnspan=2, pady=10)

        labels = ["Name", "Price", "Manufacturer", "Weight", "Expiry Date", "Year of Production"]
        self.medicine_entries = {}
        for i, label in enumerate(labels):
            tk.Label(self.medicine_frame, text=label).grid(row=i+1, column=0, sticky='e')
            entry = tk.Entry(self.medicine_frame)
            entry.grid(row=i+1, column=1)
            self.medicine_entries[label] = entry

        tk.Button(self.medicine_frame, text="Add New Medicine", command=self.add_medicine).grid(row=7, column=0, pady=5)
        tk.Button(self.medicine_frame, text="Display Medicine Details", command=self.display_medicine).grid(row=7, column=1, pady=5)
        tk.Button(self.medicine_frame, text="Edit Medicine ID", command=self.edit_medicine_id).grid(row=8, column=0, pady=5)
        tk.Button(self.medicine_frame, text="Exit to Main Menu", command=self.create_main_menu).grid(row=8, column=1, pady=5)

        self.medicine_text = tk.Text(self.medicine_frame, width=50, height=10)
        self.medicine_text.grid(row=9, column=0, columnspan=2, pady=10)

    def create_prescription_frame(self):
        self.clear_window()
        self.prescription_frame = tk.Frame(self.root)
        self.prescription_frame.pack()

        tk.Label(self.prescription_frame, text="Prescription Medicine Sub-system", font=('Helvetica', 14)).grid(row=0, column=0, columnspan=2, pady=10)

        labels = ["Name", "Price", "Manufacturer", "Weight", "Expiry Date", "Year of Production", "Dosage per Unit", "Active Ingredients"]
        self.prescription_entries = {}
        for i, label in enumerate(labels):
            tk.Label(self.prescription_frame, text=label).grid(row=i+1, column=0, sticky='e')
            entry = tk.Entry(self.prescription_frame)
            entry.grid(row=i+1, column=1)
            self.prescription_entries[label] = entry

        tk.Button(self.prescription_frame, text="Add Prescription Medicine", command=self.add_prescription_medicine).grid(row=9, column=0, pady=5)
        tk.Button(self.prescription_frame, text="Display Prescription Medicine Details", command=self.display_prescription).grid(row=9, column=1, pady=5)
        tk.Button(self.prescription_frame, text="Edit Dosage per Unit", command=self.edit_dosage).grid(row=10, column=0, pady=5)
        tk.Button(self.prescription_frame, text="Compute Total Dose", command=self.compute_total_dose).grid(row=10, column=1, pady=5)
        tk.Button(self.prescription_frame, text="Exit to Main Menu", command=self.create_main_menu).grid(row=11, column=0, columnspan=2, pady=5)

        self.prescription_text = tk.Text(self.prescription_frame, width=50, height=10)
        self.prescription_text.grid(row=12, column=0, columnspan=2, pady=10)

    def add_medicine(self):
        medicine = {label: entry.get() for label, entry in self.medicine_entries.items()}
        self.medicines.append(medicine)
        messagebox.showinfo("Success", "Medicine added successfully!")

    def display_medicine(self):
        self.medicine_text.delete('1.0', tk.END)
        for med in self.medicines:
            self.medicine_text.insert(tk.END, str(med) + '\n')

    def edit_medicine_id(self):
        messagebox.showinfo("Edit", "Functionality to edit medicine ID can be implemented here.")

    def add_prescription_medicine(self):
        prescription = {label: entry.get() for label, entry in self.prescription_entries.items()}
        self.prescription_medicines.append(prescription)
        messagebox.showinfo("Success", "Prescription medicine added successfully!")

    def display_prescription(self):
        self.prescription_text.delete('1.0', tk.END)
        for med in self.prescription_medicines:
            self.prescription_text.insert(tk.END, str(med) + '\n')

    def edit_dosage(self):
        messagebox.showinfo("Edit", "Functionality to edit dosage per unit can be implemented here.")

    def compute_total_dose(self):
        if not self.prescription_medicines:
            messagebox.showwarning("Warning", "No prescription medicines available.")
            return

        quantity = tk.simpledialog.askinteger("Input", "Enter quantity:")
        if quantity:
            try:
                dosage = float(self.prescription_entries["Dosage per Unit"].get())
                total = dosage * quantity
                self.prescription_text.insert(tk.END, f"Total Dose: {total}\n")
            except ValueError:
                messagebox.showerror("Error", "Invalid dosage value.")

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()


if __name__ == '__main__':
    root = tk.Tk()
    app = PharmacyInventorySystem(root)
    root.mainloop()
