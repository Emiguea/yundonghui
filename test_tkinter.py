import tkinter as tk
from tkinter import ttk

print("Testing tkinter...")
try:
    root = tk.Tk()
    root.title("Test Window")
    root.geometry("300x200")
    
    label = ttk.Label(root, text="Tkinter is working!")
    label.pack(pady=20)
    
    button = ttk.Button(root, text="Close", command=root.destroy)
    button.pack(pady=10)
    
    print("Tkinter window created successfully")
    root.after(2000, root.destroy)  # 2秒后自动关闭
    root.mainloop()
    print("Test completed successfully")
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()