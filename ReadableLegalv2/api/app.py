import tkinter as tk
from states.table import MasterTable
from states.bill import BillInfo
from states.talking_points import TalkingPoints

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ReadableLegal")
        self.geometry("1000x400")
        self.resizable(False, False)  

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (MasterTable, BillInfo, TalkingPoints):
            frame = F(parent=container, controller=self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(MasterTable)

    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()
