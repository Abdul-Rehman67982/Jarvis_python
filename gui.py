import tkinter as tk

windows=tk.Tk()
windows.title("..JARVIS..")
windows.geometry("800x500")
windows.configure(bg="navyblue")
windows.resizable(False,False)

#creating a canvas
canvas = tk.Canvas(windows, width=800, height=500, bg="black", highlightthickness=0)
canvas.pack()# its tell about alligment like grid etc

#now we are creating cirlce for our chatbot
circle=canvas.create_oval(300, 100, 500, 300, outline="cyan", width=16)
inner_circle = canvas.create_oval(350, 150, 450, 250, fill="cyan", outline="cyan")
inner2_circle = canvas.create_oval(360, 160, 440, 240, fill="skyblue", outline="navyblue")
outer_circle = canvas.create_oval(250, 250, 550, 350, outline="cyan",width=15)


def animate():
    # Pulse effect
    canvas.itemconfig(inner_circle, fill="cyan")
    canvas.after(500, lambda: canvas.itemconfig(inner_circle, fill="black"))
    canvas.after(1000, animate)


animate()

windows.mainloop()
    