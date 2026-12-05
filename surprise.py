"""
For Shana, my favourite Chuhiya 🐭💗
A little photo memory book made with Python.

Run:
    py -m pip install pillow
    py surprise.py
"""

from pathlib import Path
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageOps
import random
import math

# ===================== YOUR PERSONAL MESSAGE =====================
FRIEND_NAME = "Shana"
NICKNAME = "Chuhiya"
OPENING_LINE = ("MOST PRECIOUS PERSON IN MY LIFE GIFTED BY ALLAH ON 17 SEPTEMBER 2024 ON 4:30PM APPROX",)
FINAL_MESSAGE = (
    "there is a very special place in my heart for you chuhiya  🐭💗\n\n"
    "You are a little bit of madness, a whole lot of happiness,\n"
    "and one of those people who make ordinary days special.\n\n"
    "Thank you for every laugh, every silly moment,\n"
    "and every memory that makes me smile.\n\n"
    "Stay the same adorable Chuhiya.\n"
    "Here's to countless more memories together. 🌷\n\n"
    "Lots of love, always. ♡"
)
# ================================================================

ROOT = Path(__file__).resolve().parent
PHOTO_DIR = ROOT / "photos"
PHOTO_FILES = sorted(
    [p for p in PHOTO_DIR.iterdir()
     if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}]
) if PHOTO_DIR.exists() else []

BG = "#170769"
PANEL = "#6F55B8"
PINK = "#ffb6d5"
PALE = "#afc832"
LILAC = "#dc0cca"
MUTED = "#1fe940"
BUTTON = "#75119C"

class MemoryBook:
    def __init__(self, root):
        self.root = root
        self.root.title("For YOU Chuhiya 🐭💗\n NOTHING IS SCRIPTED EVERYTHING IS FROM MY HEART")
        self.root.configure(bg=BG)
        self.root.geometry("1200x900")
        self.root.minsize(1200, 900)

        self.index = -1
        self.photo = None
        self.slideshow = False
        self.after_id = None
        self.sparkles = []
        self.sparkle_job = None

        header = tk.Frame(root, bg=BG)
        header.pack(fill="x", pady=(18, 3))

        tk.Label(
            header, text="♡  A LITTLE BOOK OF MEMORIES  ♡",
            bg=BG, fg=LILAC, font=("Georgia", 10, "bold")
        ).pack()

        tk.Label(
            header, text=f"For {FRIEND_NAME} 💗",
            bg=BG, fg=PINK, font=("Georgia", 30, "bold")
        ).pack(pady=(5, 1))

        tk.Label(
            header, text=f"my favourite {NICKNAME} 🐭",
            bg=BG, fg=PALE, font=("Georgia", 15, "italic")
        ).pack()

        self.subtitle = tk.Label(
            root, text=OPENING_LINE, bg=BG, fg=MUTED,
            font=("Georgia", 11, "italic"), wraplength=850
        )
        self.subtitle.pack(pady=(9, 10))

        self.photo_frame = tk.Frame(
            root, bg=PANEL, padx=7, pady=7,
            highlightthickness=1, highlightbackground="#755778"
        )
        self.photo_frame.pack(fill="both", expand=True, padx=34, pady=5)

        self.image_label = tk.Label(
            self.photo_frame, bg=PANEL, fg=PALE,
            text="✨  Six little windows into our memories  ✨",
            font=("Georgia", 19), justify="center"
        )
        self.image_label.pack(fill="both", expand=True)

        self.caption = tk.Label(
            root, text="Every photo has a story. These ones have you in them. ♡",
            bg=BG, fg=PINK, font=("Georgia", 12, "italic")
        )
        self.caption.pack(pady=(10, 5))

        self.counter = tk.Label(
            root, text="", bg=BG, fg=MUTED, font=("Arial", 9)
        )
        self.counter.pack(pady=(0, 5))

        controls = tk.Frame(root, bg=BG)
        controls.pack(pady=(5, 8))
        self.make_button(controls, "← Previous", self.previous).pack(side="left", padx=5)
        self.play_btn = self.make_button(controls, "▶ Play our memories", self.toggle_slideshow)
        self.play_btn.pack(side="left", padx=5)
        self.make_button(controls, "Next →", self.next).pack(side="left", padx=5)

        bottom = tk.Frame(root, bg=BG)
        bottom.pack(pady=(0, 15))
        self.make_button(bottom, "💌 Open my letter", self.show_final).pack(side="left", padx=5)
        self.make_button(bottom, "⛶ Full screen", self.fullscreen).pack(side="left", padx=5)

        if PHOTO_FILES:
            self.show_welcome()
        else:
            messagebox.showwarning(
                "Photos not found",
                "Please keep the 'photos' folder next to surprise.py."
            )

        self.root.bind("<Right>", lambda event: self.next())
        self.root.bind("<Left>", lambda event: self.previous())
        self.root.bind("<space>", lambda event: self.toggle_slideshow())
        self.root.bind("<Escape>", lambda event: self.root.attributes("-fullscreen", False))
        self.root.bind("<Configure>", self.on_resize)

    def make_button(self, parent, text, command):
        return tk.Button(
            parent, text=text, command=command,
            bg=BUTTON, fg=PALE, activebackground="#79517b",
            activeforeground="white", relief="flat", bd=0,
            padx=17, pady=10, cursor="hand2",
            font=("Arial", 10, "bold")
        )

    def show_welcome(self):
        self.image_label.configure(
            image="",
            text=(
                "🐭  HEY, chuhiya! Suno na i have something for please check it once 💗\n\n"
                "I collected a few moments that make me smile.\n"
                "And yes, Chuhiya, this little surprise is all yours!\n\n"
                "Press  “Play our memories”  to begin ✨"
            ),
            fg=PALE, font=("Georgia", 17), justify="center"
        )
        self.caption.configure(text="The only skill i have through which i can impress you,very special Chuhiya. ♡")
        self.counter.configure(text=f"{len(PHOTO_FILES)} memories waiting for you")

    def on_resize(self, event):
        if event.widget == self.root and self.index >= 0:
            self.root.after_idle(self.display)

    def display(self):
        if not PHOTO_FILES or self.index < 0:
            return
        self.index %= len(PHOTO_FILES)
        self.root.update_idletasks()
        width = max(420, self.photo_frame.winfo_width() - 18)
        height = max(300, self.photo_frame.winfo_height() - 18)
        try:
            img = Image.open(PHOTO_FILES[self.index]).convert("RGB")
            img = ImageOps.contain(
                img, (width, height), method=Image.Resampling.LANCZOS
            )
            self.photo = ImageTk.PhotoImage(img)
            self.image_label.configure(image=self.photo, text="")
        except Exception as exc:
            messagebox.showerror("Photo error", f"Couldn't open this photo:\n{exc}")
            return

        captions = [
            "SUNO NA! HMARI LADHAI KA EK END HAI  LEKIN JO EK DUSRE KE LIYE PYAAR HAI SHAYAD USKA KOI END NHI "
            "The moments that we have spend with each other are the best moments. 🐭",
            "A little laughter, a lot of love. ♡",
            "Proof that the simplest days become special.",
            "Some memories deserve to be kept forever. ✨",
            "Keep smiling, my favourite troublemaker!",
            "More adventures and silly memories, please. 🌷",
        ]
        self.caption.configure(text=captions[self.index % len(captions)])
        self.counter.configure(
            text=f"♡  Memory {self.index + 1} of {len(PHOTO_FILES)}  ♡"
        )

    def next(self):
        if PHOTO_FILES:
            self.index = 0 if self.index < 0 else self.index + 1
            self.display()

    def previous(self):
        if PHOTO_FILES:
            self.index = len(PHOTO_FILES) - 1 if self.index < 0 else self.index - 1
            self.display()

    def toggle_slideshow(self):
        if not PHOTO_FILES:
            return
        self.slideshow = not self.slideshow
        self.play_btn.configure(text="Ⅱ Pause memories" if self.slideshow else "▶ Play our memories")
        if self.slideshow:
            if self.index < 0:
                self.index = 0
            self.display()
            self.schedule_next()
        elif self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def schedule_next(self):
        if self.slideshow:
            self.after_id = self.root.after(4000, self.advance_slideshow)

    def advance_slideshow(self):
        if self.slideshow:
            self.index = (self.index + 1) % len(PHOTO_FILES)
            self.display()
            self.schedule_next()

    def show_final(self):
        self.stop_slideshow()
        self.image_label.configure(
            image="",
            text="💌\n\n" + FINAL_MESSAGE,
            fg=PALE, font=("Georgia", 15), justify="center",
            wraplength=max(420, self.photo_frame.winfo_width() - 70)
        )
        self.caption.configure(text="A little letter, from my heart to my Chuhiya. ♡")
        self.counter.configure(text="THE END? Never. More memories coming soon... ✨")

    def stop_slideshow(self):
        self.slideshow = False
        self.play_btn.configure(text="▶ Play our memories")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def fullscreen(self):
        self.root.attributes("-fullscreen", True)

if __name__ == "__main__":
    root = tk.Tk()
    app = MemoryBook(root)
    root.mainloop()
