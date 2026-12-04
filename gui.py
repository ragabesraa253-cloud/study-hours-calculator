
import tkinter as tk

def per_day(hours,days):
    return hours/days

def calc():
    hours=int(hours_entry.get())
    days=int(days_entry.get())
    result=round(per_day(hours,days),2)
    result_label.config(text=result)

window=tk.Tk()
window.title("حاسبة المذاكرة")
window.geometry("400x300")

tk.Label(window,text="عدد الساعات").pack()
hours_entry=tk.Entry(window)
hours_entry.pack()
tk.Label(window,text="عدد الأيام").pack()
days_entry=tk.Entry(window)
days_entry.pack()
tk.Button(window,text="احسب",command=calc).pack()
result_label=tk.Label(window,text="")
result_label.pack()
window.mainloop()
