from tkinter import *

# ============================== Settings ==============================
root = Tk()
root.geometry("400x200")
root.title("Calculator")
root.resizable(width=False, height=False)
color = 'gray'
root.configure(bg=color)

# ============================== Frames ==============================
top_first = Frame(root, width=400, height=50, bg='red')
top_first.pack(side=TOP)

top_second = Frame(root, width=400, height=50, bg='green')
top_second.pack(side=TOP)

top_third = Frame(root, width=400, height=50, bg='blue')
top_third.pack(side=TOP)

top_fourth = Frame(root, width=400, height=50, bg='yellow')
top_fourth.pack(side=TOP)

root.mainloop()



# --------------------------------------------------------------------------------------------------
# Frames: برای بخش بندی قسمت های مختلف صفحه استفاده می کنیم
# pack: تعیین محل قرار گیری