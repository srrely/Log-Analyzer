import tkinter as tk
from tkinter import filedialog, messagebox

def analyze_log():
    filepath = filedialog.askopenfilename(
        filetypes=[
            ("Log Files", "*.log"),
            ("Text Files", "*.txt"),
            ("All Files", "*.*")
        ]
    )

    if not filepath:
        return

    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as file:
            content = file.read()

        upper_content = content.upper()

        error_count = upper_content.count("ERROR")
        warning_count = upper_content.count("WARNING")
        failed_count = upper_content.count("FAILED")
        login_failed_count = upper_content.count("LOGIN FAILED")
        denied_count = upper_content.count("DENIED")
        unauthorized_count = upper_content.count("UNAUTHORIZED")

        suspicious_total = (
            error_count +
            warning_count +
            failed_count +
            login_failed_count +
            denied_count +
            unauthorized_count
        )

        result_box.delete("1.0", tk.END)

        result_box.insert(tk.END, "LOG ANALYSIS REPORT\n")
        result_box.insert(tk.END, "===================\n\n")
        result_box.insert(tk.END, f"ERROR Count        : {error_count}\n")
        result_box.insert(tk.END, f"WARNING Count      : {warning_count}\n")
        result_box.insert(tk.END, f"FAILED Count       : {failed_count}\n")
        result_box.insert(tk.END, f"LOGIN FAILED Count : {login_failed_count}\n")
        result_box.insert(tk.END, f"DENIED Count       : {denied_count}\n")
        result_box.insert(tk.END, f"UNAUTHORIZED Count : {unauthorized_count}\n\n")
        result_box.insert(tk.END, f"Total Suspicious Events: {suspicious_total}\n\n")

        if suspicious_total >= 10:
            result_box.insert(tk.END, "Risk Level: HIGH\n")
        elif suspicious_total >= 4:
            result_box.insert(tk.END, "Risk Level: MEDIUM\n")
        else:
            result_box.insert(tk.END, "Risk Level: LOW\n")

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Log Analyzer")
root.geometry("700x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Log Analyzer",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

select_button = tk.Button(
    root,
    text="Select Log File",
    font=("Arial", 12),
    command=analyze_log
)
select_button.pack(pady=10)

result_box = tk.Text(
    root,
    width=80,
    height=20,
    font=("Consolas", 10)
)
result_box.pack(pady=15)

root.mainloop()
