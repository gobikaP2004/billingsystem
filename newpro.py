from tkinter import *
from tkinter import messagebox

class HotelMenu:
    def __init__(self, root):   # ✅ corrected constructor
        self.root = root
        self.root.title("G.D.K HOTEL - Menu Card")
        self.root.geometry("1200x900")
        self.root.config(bg="#fdf6ec")

        left_frame = Frame(root, bg="#fdf6ec")
        left_frame.pack(side=LEFT, padx=20, pady=20)

        right_frame = Frame(root, bg="#fdf6ec")
        right_frame.pack(side=RIGHT, padx=20, pady=20)

        Label(left_frame, text=" G.D.K HOTEL", font=("Forte", 56, "italic"),
              bg="#fdf6ec", fg="purple").pack(pady=8)

        Label(left_frame, text="MENU CARD", font=("Arial", 14, "bold"),
              bg="#fdf6ec").pack()

        self.menu = {
            "Full Meals": 150,
            "Briyani": 250,
            "Fried Rice": 80,
            "Noodles": 60,
            "Egg Rice": 70,
            "Fish Fry": 150,
            "Mutton Chukka": 200,
            "Thanthuri": 350,
            "Chicken Lollipop": 100,
            "Curd rice": 40,
            "Parotta": 20,
            "Icecream": 30
        }

        Label(left_frame, text="Enter Member Name:",
              bg="#fdf6ec", font=("Arial", 11)).pack()
        self.member_name = Entry(left_frame, width=30)
        self.member_name.pack(pady=5)

        Label(left_frame, text="Select Dishes:",
              bg="#fdf6ec", font=("Arial", 11, "bold")).pack()

        # checkbox variables
        self.vars = {}
        for dish, price in self.menu.items():
            var = IntVar()
            Checkbutton(left_frame,
                        text=f"{dish} - Rs.{price}",
                        variable=var,
                        bg="#fdf6ec",
                        font=("Arial", 10)
                        ).pack(anchor="w", padx=20)
            self.vars[dish] = var

        Button(left_frame, text="Add Member Bill",
               command=self.add_member, bg="lightgreen",
               font=("Arial", 12, "bold"), width=16).pack(pady=10)

        Button(left_frame, text="Show Final Bill",
               command=self.display_all, bg="lightblue",
               font=("Arial", 12, "bold"), width=16).pack(pady=5)

        Button(left_frame, text="Clear Selection",
               command=self.clear_selection, bg="tomato",
               font=("Arial", 12, "bold"), width=16).pack(pady=5)

        Label(right_frame, text="FINAL BILL",
              font=("Arial", 24, "bold"), bg="#fdf6ec").pack()

        self.result = Text(right_frame, width=100, height=30,
                           font=("Arial", 11), relief="raised", borderwidth=4)
        self.result.pack()

        self.all_members = []

    def add_member(self):
        name = self.member_name.get().strip()
        if not name:
            messagebox.showwarning("Missing Name", "Please enter member name!")
            return

        selected_items = []
        total = 0

        for dish, var in self.vars.items():
            if var.get() == 1:
                price = self.menu[dish]
                gst = price * 0.18
                total_price = price + gst
                total += total_price
                selected_items.append((dish, price, gst, total_price))

        if not selected_items:
            messagebox.showwarning("No Items", "Please select at least one dish!")
            return

        member_data = {"name": name, "items": selected_items, "total": total}
        self.all_members.append(member_data)

        self.result.delete(1.0, END)
        self.result.insert(END, f"Added {name}'s order successfully!\n")
        self.clear_selection()

    def display_all(self):
        self.result.delete(1.0, END)
        if not self.all_members:
            self.result.insert(END, "No members added yet!\n")
            return

        grand_total = 0
        self.result.insert(END, "**** FINAL BILL ****\n\n")

        for member in self.all_members:
            self.result.insert(END, f"Member: {member['name']}\n")

            for dish, price, gst, total_price in member["items"]:
                self.result.insert(
                    END,
                    f"{dish}: Rs.{price:.2f} + GST Rs.{gst:.2f} = Rs.{total_price:.2f}\n"
                )

            self.result.insert(
                END,
                f"Member Total: Rs.{member['total']:.2f}\n\n"
            )
            grand_total += member["total"]

        self.result.insert(END, "--------------------------------------\n")
        self.result.insert(END, f"Grand Total: Rs.{grand_total:.2f}\n")
        self.result.insert(END, "--------------------------------------\n\n")
        self.result.insert(END, "THANK YOU! VISIT AGAIN..!! \n")

    def clear_selection(self):
        self.member_name.delete(0, END)
        for var in self.vars.values():
            var.set(0)

root = Tk()
app = HotelMenu(root)
root.mainloop()

