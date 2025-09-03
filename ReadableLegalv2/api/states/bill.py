from tkinter import ttk
import tkinter as tk
import json, webbrowser,os
from config.filters import status_progress,bill_types

from legi_scan_api.client import call_legiscan_api

class BillInfo(ttk.Frame):
    doc_id=""
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=0)
        self.rowconfigure(2, weight=0)
        self.rowconfigure(3, weight=1)
        self.rowconfigure(4, weight=0)
        self.columnconfigure(0, weight=1)

        # Bill Title Label
        self.summary_label = ttk.Label(
                self,
                text="Bill Summary",
                font=("Arial", 12),
                justify="left",
                anchor="nw"
        )
        self.summary_label.grid(row=0, column=0, sticky="w")

        # Bill URL Label (hyperlink)
        # self.url_label = ttk.Label(
        #         self,
        #         text="URL",
        #         font=("Arial", 12),
        #         justify="left",
        #         anchor="n"
        # )
        # self.url_label.grid(row=1, column=0,columnspan=1,sticky="nsew")
        # self.url_label.bind(
        #     "<Button-1>", 
        #     lambda e: webbrowser.open_new(self.url_label.cget("text").split(": ")[1])
        # )

        # Bill State Link Label (hyperlink)
        # self.state_link_label = ttk.Label(
        #         self,
        #         text="State Link",
        #         font=("Arial", 12),
        #         justify="left",
        #         anchor="w"
        # )
        # self.state_link_label.grid(row=1, column=1,sticky="nsew")
        # self.state_link_label.bind(
        #     "<Button-1>", 
        #     lambda e: webbrowser.open_new(self.state_link_label.cget("text").split(": ")[1])
        # )

        # Bill Info Frame
        bill_info_frame = ttk.Frame(self,padding=0)
        bill_info_frame.grid(row=1, column=0, sticky="nsew")
        bill_info_frame.columnconfigure(0, weight=1)
        bill_info_frame.columnconfigure(1, weight=1)
        bill_info_frame.columnconfigure(2, weight=1)
        bill_info_frame.columnconfigure(3, weight=1)
        bill_info_frame.columnconfigure(4, weight=1)
        bill_info_frame.rowconfigure(0, weight=1)

        # Type Label
        self.type_label = ttk.Label(
                bill_info_frame,
                text="Type: ",
                font=("Arial", 12),
                justify="left",
                anchor="w"
        )
        self.type_label.grid(row=1, column=0, sticky="nsew")

        # Status Label
        self.status_label = ttk.Label(
                bill_info_frame,
                text="Status: ",
                font=("Arial", 12),
                justify="left",
                anchor="w"
        )
        self.status_label.grid(row=1, column=1, sticky="nsew")

        # Completed Label
        self.completed_label = ttk.Label(
                bill_info_frame,
                text="Completed: ",
                font=("Arial", 12),
                justify="left",
                anchor="w"
        )
        self.completed_label.grid(row=1, column=2, sticky="nsew")

        # Last Action Date Label
        self.lst_act_dt_label = ttk.Label(
                bill_info_frame,
                text="Last Action Date: ",
                font=("Arial", 12),
                justify="left",
                anchor="w"
        )
        self.lst_act_dt_label.grid(row=1, column=3, sticky="nsew")

        # URL Label
        self.url_label = ttk.Label(
                bill_info_frame,
                text="Last Action Date: ",
                font=("Arial", 12),
                justify="left",
                anchor="w"
        )
        self.url_label.grid(row=1, column=4, sticky="nsew")

        # Sponsors Frame    
        self.sponsor_box = tk.Text(self, wrap="word", font=("Courier", 14),padx=0,pady=0,height=5)
        self.sponsor_box.grid(row=2, column=0, sticky="nsew")
        self.sponsor_box.config(state="disabled")

        # Bill Description Frame
        self.info_box = tk.Text(self, wrap="word", font=("Courier", 14),padx=0,pady=0)
        self.info_box.grid(row=3, column=0,sticky="nsew")
        self.info_box.config(state="disabled")

        # Button Frames
        end_button_frame = ttk.Frame(self,padding=0)
        end_button_frame.grid(row=4, column=0, sticky="nsew")
        end_button_frame.columnconfigure(0, weight=1)
        end_button_frame.columnconfigure(1, weight=1)
        end_button_frame.rowconfigure(0, weight=1)

        # Revert to Master Table State
        ttk.Button(end_button_frame, text="Back",command=self.go_back).grid(
            row=0,column=0,sticky="n")   
        
        # Advance to Talking Points State
        ttk.Button(end_button_frame, text="Talking Point",command=self.run_tp).grid(
            row=0,column=1,sticky="n")   

    def load_data(self, bill_number):   
        with open("json/master.json", "r") as file:

            if os.path.exists(file_path):
                print(f"The file '{file_path}' exists.")
            else:
                print(f"The file '{file_path}' does not exist.")



            billDatas = json.load(file)
            
            for b in billDatas:
                if b["number"]==bill_number:
                    data = call_legiscan_api("getBill", id=b["bill_id"])
                    self.bill_data=data['bill']
                    doc_id=self.doc_id= self.bill_data['texts'][0]["doc_id"]
                    self.bill_text=call_legiscan_api("getBillText", id=doc_id)
                    break

            title=self.bill_data['title']
            description=self.bill_data['description']
            number=self.bill_data['bill_number']
            completed=self.bill_data['completed']
            status=status_progress[self.bill_data['status']]
            type=bill_types[int(self.bill_data['bill_type_id'])]
            url= self.bill_data['texts'][0]["url"]

            sponsor_array=[]
            for index, item in enumerate(self.bill_data['sponsors']):
                sponsor_array.append(f"{item['name']}({item['party']})")
        
            self.summary_label.config(text=f"{number}: {title}")

            self.type_label.config(text=f"Type: {type}")
            self.status_label.config(text=f"Status: {status}")
            self.completed_label.config(text=f"Completed: {completed}")
            self.lst_act_dt_label.config(text=f"Last Action Date: ")
            self.url_label.config(text=f"URL Link: {url}")

            self.sponsor_box.config(state="normal")
            self.sponsor_box.delete("1.0", "end")
            self.sponsor_box.insert("end", f"Sponsors: {", ".join(sponsor_array)}")
            self.sponsor_box.config(state="disabled")

            self.info_box.config(state="normal")
            self.info_box.delete("1.0", "end")
            self.info_box.insert("end", description)
            self.info_box.config(state="disabled")

    def go_back(self):
        from states.table import MasterTable  # ✅ lazy import to avoid circular crash
        self.controller.show_frame(MasterTable)

    def run_tp(self):
        from states.talking_points import TalkingPoints 
        tp_info_frame=self.controller.frames[TalkingPoints]
        tp_info_frame.load_data(self.bill_data,self.bill_text)
        self.controller.show_frame(TalkingPoints)