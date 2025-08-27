from tkinter import Frame, Label, Entry, Button, Canvas, Scale, HORIZONTAL
import matplotlib.pyplot as plt
import matplotlib.animation as anm
from numpy import linspace
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from oscillator import Oscillator

class GUI:
    def __init__(self, master):
        self.master = master
        master.title("LRC Oscillator Simulation")
        # Add window close handler
        master.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.frame = Frame(master)
        self.frame.pack()

        self.label_L = Label(self.frame, text="Inductance (L in H):")
        self.label_L.grid(row=0, column=0)
        self.entry_L = Entry(self.frame)
        self.entry_L.grid(row=0, column=1)
        self.scale_L = Scale(self.frame, from_=0.001, to=0.1, resolution=0.001, 
                           orient=HORIZONTAL, length=200, showvalue=0,
                           command=lambda v: self.update_entry('L', v))
        self.scale_L.grid(row=0, column=2)


        self.label_R = Label(self.frame, text="Resistance (R in Ω):")
        self.label_R.grid(row=1, column=0)
        self.entry_R = Entry(self.frame)
        self.entry_R.grid(row=1, column=1)
        self.scale_R = Scale(self.frame, from_=0.1, to=2.0, resolution=0.1, 
                           orient=HORIZONTAL, length=200, showvalue=0,
                           command=lambda v: self.update_entry('R', v))
        self.scale_R.grid(row=1, column=2)

        self.label_C = Label(self.frame, text="Capacitance (C in mF):")
        self.label_C.grid(row=2, column=0)
        self.entry_C = Entry(self.frame)
        self.entry_C.grid(row=2, column=1)
        self.scale_C = Scale(self.frame, from_=0.01, to=1.0, resolution=0.01, 
                           orient=HORIZONTAL, length=200, showvalue=0,
                           command=lambda v: self.update_entry('C', v))
        self.scale_C.grid(row=2, column=2)

        self.label_V0 = Label(self.frame, text="Initial Voltage (V0 in V):")
        self.label_V0.grid(row=3, column=0)
        self.entry_V0 = Entry(self.frame)
        self.entry_V0.grid(row=3, column=1)
        self.scale_V0 = Scale(self.frame, from_=0, to=10, resolution=0.1, 
                            orient=HORIZONTAL, length=200, showvalue=0,
                            command=lambda v: self.update_entry('V0', v))
        self.scale_V0.grid(row=3, column=2)

        self.label_I0 = Label(self.frame, text="Initial Current (I0 in A):")
        self.label_I0.grid(row=4, column=0)
        self.entry_I0 = Entry(self.frame)
        self.entry_I0.grid(row=4, column=1)
        self.scale_I0 = Scale(self.frame, from_=-5, to=5, resolution=0.1, 
                            orient=HORIZONTAL, length=200, showvalue=0,
                            command=lambda v: self.update_entry('I0', v))
        self.scale_I0.grid(row=4, column=2)

        self.label_t = Label(self.frame, text="Final Time (t in ms):")
        self.label_t.grid(row=5, column=0)
        self.entry_t = Entry(self.frame)
        self.entry_t.grid(row=5, column=1)
        self.scale_t = Scale(self.frame, from_=10, to=500, resolution=10, 
                           orient=HORIZONTAL, length=200, showvalue=0,
                           command=lambda v: self.update_entry('t', v))
        self.scale_t.grid(row=5, column=2)

        # Set default values for entries
        self.entry_L.insert(0, "0.01")    # 10mH
        self.entry_R.insert(0, "0.4")     # 0.4Ω
        self.entry_C.insert(0, "0.1")     # 100uF
        self.entry_V0.insert(0, "5")      # 5V
        self.entry_I0.insert(0, "0")      # 0A
        self.entry_t.insert(0, "100")     # 100ms

        # Set slider values to match entries
        self.scale_L.set(0.01)
        self.scale_R.set(0.4)
        self.scale_C.set(0.1)
        self.scale_V0.set(5)
        self.scale_I0.set(0)
        self.scale_t.set(100)        
    

        self.button_run = Button(self.frame, 
                               text="Begin!",
                               command=self.run_simulation,
                               bg='#4CAF50',  # Green background
                               fg='white',    # White text
                               font=('Arial', 12, 'bold'),
                               relief='raised',
                               width=20,
                               height=2,
                               cursor='hand2',  # Hand cursor on hover
                               activebackground='#45a049')  # Darker green when clicked
        self.button_run.grid(row=6, columnspan=3, pady=20, sticky="nsew")
         # Configure column weights to center the button
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)
        self.frame.grid_columnconfigure(2, weight=1)

        master.geometry("800x800")

        self.canvas = Canvas(master, width=800, height=800)
        self.canvas.pack()

    # Add method to update entries when sliders change
    def update_entry(self, parameter, value):
        if parameter == 'L':
            self.entry_L.delete(0, 'end')
            self.entry_L.insert(0, value)
        elif parameter == 'R':
            self.entry_R.delete(0, 'end')
            self.entry_R.insert(0, value)
        elif parameter == 'C':
            self.entry_C.delete(0, 'end')
            self.entry_C.insert(0, value)
        elif parameter == 'V0':
            self.entry_V0.delete(0, 'end')
            self.entry_V0.insert(0, value)
        elif parameter == 'I0':
            self.entry_I0.delete(0, 'end')
            self.entry_I0.insert(0, value)
        elif parameter == 't':
            self.entry_t.delete(0, 'end')
            self.entry_t.insert(0, value)

    def run_simulation(self):
        L = float(self.entry_L.get())
        R = float(self.entry_R.get())
        C = float(self.entry_C.get())/1000
        V0 = float(self.entry_V0.get())
        I0 = float(self.entry_I0.get())
        t_final = float(self.entry_t.get()) 


        osc = Oscillator(L=L, R=R, C=C, V0=V0, I0=I0)
        ts = linspace(0.0, t_final/1000, 1000)
        i_t = osc.time_evolution(ts)[2]

        self.animate_results(ts, i_t)
    
    def on_closing(self):
        """Handle window closing event"""
        self.master.quit()     # Quit the mainloop
        self.master.destroy()  # Destroy the window

    def animate_results(self, ts, i_t):
        # Clear previous canvas
        self.canvas.delete("all")
        t_final = float(self.entry_t.get()) 

        fig, ax = plt.subplots(figsize=(8, 6))
        line, = ax.plot(1000*ts[0], i_t[0], '-', label="Current (i)")
        ax.set_xlim(0, t_final)
        ax.set_ylim(1.2 * min(i_t), 1.2 * max(i_t))
        ax.set_xlabel("$t$ (ms)")
        ax.set_ylabel("$i$ (A)")
        ax.set_title("Current in an RLC Circuit")
        ax.grid()
        ax.legend()

        def update(frame):
            line.set_data(1000 * ts[:frame], i_t[:frame])
            return line,

        # Store animation as instance variable to prevent garbage collection
        self.ani = anm.FuncAnimation(
            fig, update, frames=len(ts), interval=0, blit=True, repeat=False
        )
        # Embed animation in Tkinter
        canvas_widget = FigureCanvasTkAgg(fig, master=self.canvas)
        canvas_widget.draw()
        self.canvas.create_window(400, 250, window=canvas_widget.get_tk_widget())

        # Add event handler for animation completion
        #self.ani.event_source.add_callback(self.on_animation_complete)
        
