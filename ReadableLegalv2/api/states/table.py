import tkinter as tk
from tkinter import ttk
import json
from legi_scan_api.client import call_legiscan_api
from config.filters import status_progress
from states.bill import BillInfo

class MasterTable(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)

        filters_frame = ttk.Frame(self)
        filters_frame.grid(row=0, column=0, sticky="nsew")

        self.bill_filter = ttk.Combobox(filters_frame,values=["HB","SB"],state="readonly")
        self.bill_filter.grid(row=0, column=0, sticky="nsew")
        # self.bill_filter.bind("<<ComboboxSelected>>", filter_selected(self.bill_filter))

        self.status_filter = ttk.Combobox(filters_frame,values=status_progress,state="readonly")
        self.status_filter.grid(row=0, column=1, sticky="nsew")
        # self.status_filter.bind("<<ComboboxSelected>>", filter_selected(self.status_filter))

        self.tree = ttk.Treeview(self, columns=("number","status", "title", "last_action_date"), show="headings")
        self.tree.heading("number", text="Number",command=lambda: self.sort_column("number"))
        self.tree.column("number",width=75,minwidth=75,anchor="center",stretch=False)
        self.tree.heading("status", text="Status",command=lambda: self.sort_column("status"))
        self.tree.column("status",width=75,minwidth=75,anchor="center",stretch=False)
        self.tree.heading("title", text="Title",command=lambda: self.sort_column("title"))
        self.tree.column("title",stretch=True)
        self.tree.heading("last_action_date", text="Last Action Date",command=lambda: self.sort_column("last_action_date"))
        self.tree.column("last_action_date",width=90,minwidth=90,anchor="center",stretch=False)
        self.tree.bind("<ButtonRelease-1>", self.on_row_click)
        self.tree.selection_remove(self.tree.selection())  # Deselect
        self.tree.focus("")                                # Clear focus
        self.tree.yview_moveto(0)   
        self.tree.grid(row=1, column=0, sticky="nsew")
        self.init_master_list()

    def reset_view(self):
        self.tree.selection_remove(self.tree.selection())  # Clear selection
        self.tree.focus("")                                # Remove focus
        self.tree.yview_moveto(0)                          # Scroll to top

    def init_master_list(self):
        data = call_legiscan_api("getMasterList", state="US")
        session = data['masterlist'].pop("session")
        bills=list(data['masterlist'].values())
        print(session)
        try:
            with open("json/master.json", "w") as file:
                json.dump(bills, file, indent=2)
                self.print_bills(bills)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(e)

    def sort_column(self,sort,reverse=False):
        try:
            with open("json/master.json", "r") as file:
                billDatas = json.load(file)
                self.print_bills(billDatas,sort,reverse)
        except Exception as e:
            print("bad sort",e)

        self.tree.heading(sort,command=lambda: self.sort_column(sort, not reverse))

    def print_bills(self,billDatas,sort="number",reverse=False):
        for item in self.tree.get_children():
                self.tree.delete(item)
        billDatas=sorted(billDatas, key=lambda item:item[sort],reverse=reverse)
        for b in billDatas:
            self.tree.insert("", "end", values=(b["number"],status_progress[b["status"]],b["title"],b["last_action_date"]))

    def on_row_click(self,event):
        selected_item = self.tree.focus()  # ID of selected row
        if selected_item:
            values = self.tree.item(selected_item, "values")
            print("Row clicked:", values)
            bill_info_frame=self.controller.frames[BillInfo]
            bill_info_frame.load_data(values[0])
            self.reset_view()
            self.controller.show_frame(BillInfo)