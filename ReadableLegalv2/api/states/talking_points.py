import tkinter as tk
from tkinter import ttk
import base64,fitz
from legi_scan_api.client import call_legiscan_api
from transformer.pipeline import Pipeline

class TalkingPoints(tk.Frame):    
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=0)
        self.rowconfigure(2, weight=0)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.columnconfigure(2, weight=1)

        self.summary_label = ttk.Label(
                self,
                text="Bill Summary",
                font=("Arial", 12),
                justify="left",
                anchor="nw"
        )
        self.summary_label.grid(row=0, column=0, columnspan=3, sticky="nsew")

        ttk.Button(self, text="Back",command=self.go_back).grid(
            row=0,column=2,columnspan=2,sticky="e")  
        
        ttk.Label(self,text="Liberal",font=("Arial", 12),justify="center",anchor="n").grid(
            row=1, column=0, sticky="nsew"
        )

        ttk.Label(self,text="Neutral",font=("Arial", 12),justify="center",anchor="n").grid(
            row=1, column=1, sticky="nsew"
        )

        ttk.Label(self,text="Conservative",font=("Arial", 12),justify="center",anchor="n").grid(
            row=1, column=2, sticky="nsew"
        )

        left_frame = ttk.Frame(self,padding=0)
        left_frame.grid(row=2, column=0, sticky="nsew")
        left_frame.columnconfigure(0, weight=1)
        left_frame.rowconfigure(0, weight=1)

        middle_frame = ttk.Frame(self,padding=0)
        middle_frame.grid(row=2, column=1, sticky="nsew")
        middle_frame.columnconfigure(0, weight=1)
        middle_frame.rowconfigure(0, weight=1)

        right_frame = ttk.Frame(self,padding=0)
        right_frame.grid(row=2, column=2, sticky="nsew")
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)

        # self.summary_tree_left = ttk.Treeview(left_frame, columns=("key", "value"), show="")
        # self.summary_tree_left.column("key", anchor="e",width=75,stretch=False)
        # self.summary_tree_left.column("value", anchor="w",width=75,stretch=False)
        # self.summary_tree_left.grid(row=0, column=0, sticky="nsew")

        # self.summary_tree_middle = ttk.Treeview(middle_frame, columns=("key", "value"), show="")
        # self.summary_tree_middle.column("key", anchor="e",width=75,stretch=False)
        # self.summary_tree_middle.column("value", anchor="w",width=75,stretch=False)
        # self.summary_tree_middle.grid(row=0, column=0, sticky="nsew")

        # self.summary_tree_right = ttk.Treeview(right_frame, columns=("key", "value"), show="")
        # self.summary_tree_right.column("key", anchor="e",width=75,stretch=False)
        # self.summary_tree_right.column("value", anchor="w",width=500,stretch=False)
        # self.summary_tree_right.grid(row=0, column=0, sticky="nsew")

        self.info_box_lib = tk.Text(left_frame, wrap="word", font=("Courier", 14))
        self.info_box_lib.grid(row=0, column=0, sticky="nsew")
        self.info_box_lib.config(state="disabled")

        self.info_box_neut = tk.Text(middle_frame, wrap="word", font=("Courier", 14))
        self.info_box_neut.grid(row=0, column=0, sticky="nsew")
        self.info_box_neut.config(state="disabled")

        self.info_box_cons = tk.Text(right_frame, wrap="word", font=("Courier", 14))
        self.info_box_cons.grid(row=0, column=0, sticky="nsew")
        self.info_box_cons.config(state="disabled")
        
    def go_back(self):
        from states.table import BillInfo  # ✅ lazy import to avoid circular crash
        self.controller.show_frame(BillInfo)

    def load_data(self, bill_data,bill_text_data):
        bill_id=bill_text_data['text']['bill_id']
        text_base64=bill_text_data['text']['doc']
        mime=bill_text_data['text']['mime']
        type=bill_text_data['text']['type']

        print()
        print(bill_data)
        print()
        decoded_bytes = base64.b64decode(text_base64)
        with open("temp.pdf", "wb") as f:
            f.write(decoded_bytes)

        # Extract text
        doc = fitz.open("temp.pdf")
        all_text = ""
        for page in doc:
            all_text += page.get_text()

        s=Pipeline(all_text)
        responses=s.analyze_data()

        self.summary_label.config(text=f"{bill_data["bill_number"]}: {bill_data["title"]}")

        self.info_box_lib.config(state="normal")
        self.info_box_lib.delete("1.0", "end")
        self.info_box_lib.insert("end", responses["liberal_summary"])
        self.info_box_lib.config(state="disabled")

        # self.info_box_neut.config(state="normal")
        # self.info_box_neut.delete("1.0", "end")
        # self.info_box_neut.insert("end", responses["final_summary"])
        # self.info_box_neut.config(state="disabled")

        self.info_box_cons.config(state="normal")
        self.info_box_cons.delete("1.0", "end")
        self.info_box_cons.insert("end", responses["conservative_summary"])
        self.info_box_cons.config(state="disabled")