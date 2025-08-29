import tkinter as tk
from types_fl import types, tcolors
from tkinter import font
import random
import time

Types = (
    "Normal", "Fire", "Water", "Electric", "Grass", "Ice",
    "Fighting", "Poison", "Ground", "Flying", "Psychic", "Bug",
    "Rock", "Ghost", "Dragon", "Dark", "Steel", "Fairy"
)

DEXSIZE = 1025

class PkmnScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Guess the Pokemon's Type")
        self.tf = tk.Frame(master=self)
        self.tf.pack(fill=tk.X)
        self.title_lbl = tk.Label(master=self.tf)
        self.title_lbl.pack()
        self._create_buttons()
        self.guess = []
        self._reset()




    def _create_buttons(self):
        self.buttons_frm = tk.Frame(master=self)
        self.buttons_frm.pack(side="top", fill=tk.X)
        for pos, t in enumerate(Types):
            btn = tk.Button(
                master=self.buttons_frm,
                text=t,
                font = font.Font(size=10),
                fg = "black",
                bg= "white",
                width=10,
                height=2
            )
            btn.bind("<ButtonPress-1>", self._btn_clicked)
            btn.grid(
                row = int(pos/6),
                column=pos%6,
                padx=1,
                pady=1,
                sticky="nesw"
            )

        for row in range(3):
            self.buttons_frm.grid_rowconfigure(row, weight=1)
        for col in range(6):
            self.buttons_frm.grid_columnconfigure(col, weight=1)

        self.sbmt_frm = tk.Frame(master=self)
        self.sbmt_frm.pack(fill = tk.X, ipady= 10)
        sbmt_btn = tk.Button(
            master = self.sbmt_frm,
            text = "Submit",
            font = font.Font(size=10),
            fg = "black",
            width = 40,
            height = 2
            )
        sbmt_btn.bind("<ButtonPress-1>", self._sbmt_clicked)
        sbmt_btn.pack(expand=True)



    def _btn_clicked(self, event):
            clicked_btn = event.widget
            ntype = clicked_btn
            if ntype in self.guess:
                clicked_btn["bg"] = "white"
                self.guess.remove(clicked_btn)
            elif len(self.guess) < 2:
                clicked_btn["bg"] = tcolors[ntype["text"]]
                self.guess.append(clicked_btn)
                
            
    
    def _sbmt_clicked(self, event):
        ans = types[self.curr]
        tguess = [t["text"] for t in self.guess]
        if set(tguess) == set(ans):
            self._update_display(msg="Correct!")
            self.after(1000,lambda: self._reset())
        else:
            temp = self.title_lbl["text"]
            self._update_display(msg="Wrong!")
            self.after(1000,lambda: self._update_display(msg=temp))

    def _update_display(self, msg):
        self.title_lbl["text"] = msg
        

    def _reset(self):
        self.curr = random.choice(list(types.items()))
        self.curr = self.curr[0]
        self._update_display(msg= "What type is " + self.curr + "?")
        while self.guess:
            self.guess[0]["bg"] = "white"
            self.guess.pop(0)


def main():
    screen = PkmnScreen()
    screen.mainloop()

if __name__ == "__main__":
    main()