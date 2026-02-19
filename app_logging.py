import json
import tkinter as tk

class LogManager:
    def __init__(self, text_widget):
        self.text_widget = text_widget

    def format_log(self, log_data):
        timestamp = log_data.get("timestamp", "")
        message = log_data.get("message", "")
        details = log_data.get("details", {})
        
        log_entry = f"[{timestamp}] {message}\n"
        
        if details:
            try:
                formatted_details = json.dumps(details, indent=2)
                formatted_details = "\n".join(["  " + line for line in formatted_details.split("\n")])
                log_entry += formatted_details + "\n"
            except:
                log_entry += f"  {str(details)}\n"
        
        log_entry += "-" * 40 + "\n"
        return log_entry

    def append_log(self, log_data):
        try:
            log_text = self.format_log(log_data)
            self.text_widget.config(state='normal')
            self.text_widget.insert(tk.END, log_text)
            self.text_widget.see(tk.END)
        finally:
            self.text_widget.config(state='disabled')
