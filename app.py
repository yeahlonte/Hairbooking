import tkinter as tk
from tkinter import ttk, messagebox

# Optional image imports
try:
    from PIL import Image, ImageTk, ImageDraw
except ImportError:
    Image = ImageTk = ImageDraw = None

# -----------------------------
# THEME COLORS
# -----------------------------
BG_LIGHT = "#F5F5F5"
TEXT_LIGHT = "#1C1C1C"

BG_DARK = "#181818"
TEXT_DARK = "#FFFFFF"

ACCENT = "#D4AF37"
PRIMARY = "#2E86C1"

LARGE_FONT = ("Helvetica", 22, "bold")
MEDIUM_FONT = ("Helvetica", 16)
SMALL_FONT = ("Helvetica", 13)

# -----------------------------
# FUNCTIONS
# -----------------------------
def get_times():
    return ["10:00 AM", "11:30 AM", "1:00 PM", "3:00 PM"]

def calculate_price(service):
    prices = {
        "Haircut": 25,
        "Fade": 30,
        "Braids": 80,
        "Twists": 60,
        "Line Up": 15
    }
    return prices.get(service, 0)

def confirm_booking(stylist, service, time, date):
    return f"Your appointment with {stylist} on {date} at {time} for a {service} is confirmed!"

# -----------------------------
# IMAGE HELPERS
# -----------------------------
def circular_image(path, size=(80, 80)):
    if Image is None:
        return None
    try:
        img = Image.open(path).resize(size).convert("RGBA")
        mask = Image.new("L", size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, size[0], size[1]), fill=255)
        img.putalpha(mask)
        return ImageTk.PhotoImage(img)
    except:
        return None

def load_img(path, size=(80, 80)):
    if Image is None:
        return None
    try:
        img = Image.open(path).resize(size)
        return ImageTk.PhotoImage(img)
    except:
        return None

# -----------------------------
# MAIN APP
# -----------------------------
class KenDelApp:
    def __init__(self, root):
        self.root = root
        self.root.title("KenDel Bookings")
        self.root.geometry("480x640")

        self.dark = False
        self.bg = BG_LIGHT
        self.fg = TEXT_LIGHT

        # State
        self.stylist = tk.StringVar()
        self.service = tk.StringVar()
        self.time = tk.StringVar()
        self.date = tk.StringVar(value="Today")

        self.imgs = {}

        self.theme()
        self.home()

    # ========================== THEME ==========================
    def theme(self):
        if self.dark:
            self.bg = BG_DARK
            self.fg = TEXT_DARK
        else:
            self.bg = BG_LIGHT
            self.fg = TEXT_LIGHT
        self.root.configure(bg=self.bg)

    def toggle(self):
        self.dark = not self.dark
        self.theme()
        self.home()

    # ========================== HOME PAGE ==========================
    def home(self):
        self.clear()

        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True)

        # Theme button
        tk.Button(
            self.root, text="🌙" if not self.dark else "☀️",
            bg=self.bg, fg=self.fg, font=("Helvetica", 14),
            bd=0, command=self.toggle
        ).place(x=430, y=10)

        # Logo
        logo = load_img("logo.png", (150, 150))
        if logo:
            self.imgs["logo"] = logo
            tk.Label(frame, image=logo, bg=self.bg).pack(pady=10)

        tk.Label(frame, text="KenDel Bookings", font=LARGE_FONT, bg=self.bg, fg=self.fg).pack(pady=10)
        tk.Label(frame, text="Fresh Cuts. Clean Styles. Fast Booking.", font=SMALL_FONT, bg=self.bg, fg=self.fg).pack(pady=5)

        ttk.Button(frame, text="Login", command=self.booking).pack(pady=15)
        ttk.Button(frame, text="Sign Up", command=self.booking).pack(pady=5)

    # ========================== BOOKING PAGE ==========================
    def booking(self):
        self.clear()
        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True)

        tk.Label(frame, text="Choose Your Stylist", font=LARGE_FONT, bg=self.bg, fg=self.fg).pack(pady=15)

        stylists = [
            ("Jay", "stylist_jay.png"),
            ("Maya", "stylist_maya.png"),
            ("Chris", "stylist_chris.png"),
            ("Tina", "stylist_tina.png")
        ]

        row = tk.Frame(frame, bg=self.bg)
        row.pack()

        for name, img_file in stylists:
            avatar = circular_image(img_file)
            if avatar:
                self.imgs[name] = avatar
                btn = tk.Button(row, image=avatar, bg=self.bg, bd=0, command=lambda n=name: self.select_stylist(n))
                btn.pack(side="left", padx=10)
            else:
                btn = tk.Button(row, text=name, bg=self.bg, fg=self.fg, command=lambda n=name: self.select_stylist(n))
                btn.pack(side="left", padx=10)

        tk.Label(frame, text="Pick Date", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack(pady=5)
        ttk.Combobox(frame, textvariable=self.date, values=["Today", "Tomorrow", "Next Week"], font=MEDIUM_FONT).pack(pady=5)

        tk.Label(frame, text="Pick Time", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack(pady=5)
        ttk.Combobox(frame, textvariable=self.time, values=get_times(), font=MEDIUM_FONT).pack(pady=5)

        tk.Label(frame, text="Pick Service", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack(pady=10)

        services = ["Haircut", "Fade", "Braids", "Twists", "Line Up"]

        grid = tk.Frame(frame, bg=self.bg)
        grid.pack()

        for i, svc in enumerate(services):
            tk.Button(
                grid, text=svc, bg=self.bg, fg=self.fg,
                font=SMALL_FONT, command=lambda s=svc: self.select_service(s)
            ).grid(row=i // 3, column=i % 3, padx=8, pady=8)

        ttk.Button(frame, text="Review Booking", command=self.confirm).pack(pady=20)
        ttk.Button(frame, text="Home", command=self.home).pack()

    # ========================== SELECTORS ==========================
    def select_stylist(self, name):
        self.stylist.set(name)
        messagebox.showinfo("Stylist Selected", f"You selected {name}")

    def select_service(self, svc):
        self.service.set(svc)
        messagebox.showinfo("Service Selected", f"You selected {svc}")

    # ========================== CONFIRM PAGE ==========================
    def confirm(self):
        if not all([self.stylist.get(), self.service.get(), self.time.get(), self.date.get()]):
            messagebox.showwarning("Missing Info", "Please select stylist, service, date, and time.")
            return

        self.clear()

        frame = tk.Frame(self.root, bg=self.bg)
        frame.pack(expand=True)

        tk.Label(frame, text="Review Your Booking", font=LARGE_FONT, bg=self.bg, fg=self.fg).pack(pady=20)

        tk.Label(frame, text=f"Stylist: {self.stylist.get()}", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack()
        tk.Label(frame, text=f"Service: {self.service.get()}", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack()
        tk.Label(frame, text=f"Date: {self.date.get()}", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack()
        tk.Label(frame, text=f"Time: {self.time.get()}", font=MEDIUM_FONT, bg=self.bg, fg=self.fg).pack()

        price = calculate_price(self.service.get())
        tk.Label(frame, text=f"Price: ${price}", font=("Helvetica", 20, "bold"), fg=ACCENT, bg=self.bg).pack(pady=10)

        ttk.Button(frame, text="Confirm Booking", command=self.finish).pack(pady=15)
        ttk.Button(frame, text="Cancel", command=self.home).pack()

    # ========================== FINISH ==========================
    def finish(self):
        msg = confirm_booking(self.stylist.get(), self.service.get(), self.time.get(), self.date.get())
        messagebox.showinfo("Confirmed", msg)
        self.home()

    # ========================== CLEAR PAGE ==========================
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# ====================== RUN APP ======================
root = tk.Tk()
app = KenDelApp(root)
root.mainloop()
