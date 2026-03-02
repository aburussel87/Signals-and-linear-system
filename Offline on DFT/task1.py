import tkinter as tk
import numpy as np
import math
from discrete_framework import DiscreteSignal, DFTAnalyzer, FFTAnalyzer

class DoodlingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fourier Epicycles Doodler")
        
        # --- UI Layout ---
        self.canvas = tk.Canvas(root, width=800, height=600, bg="white")
        self.canvas.pack()
        
        control_frame = tk.Frame(root)
        control_frame.pack(pady=10)
        
        # Buttons
        tk.Button(control_frame, text="Clear Canvas", command=self.clear).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Draw Epicycles", command=self.run_transform).pack(side=tk.LEFT, padx=5)
        
        # Toggle Switch (Radio Buttons)
        self.use_fft = tk.BooleanVar(value=False)
        tk.Label(control_frame, text=" |  Algorithm: ").pack(side=tk.LEFT, padx=5)
        tk.Radiobutton(control_frame, text="Naive DFT", variable=self.use_fft, value=False).pack(side=tk.LEFT)
        tk.Radiobutton(control_frame, text="FFT", variable=self.use_fft, value=True).pack(side=tk.LEFT)

        # State Variables
        self.points = []
        self.drawing = False
        self.fourier_coeffs = None
        self.is_animating = False
        self.after_id = None

        # Bindings
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", self.end_draw)

    def start_draw(self, event):
        self.is_animating = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
        self.canvas.delete("all")
        self.points = []
        self.drawing = True

    def draw(self, event):
        if self.drawing:
            x, y = event.x, event.y
            self.points.append((x, y))
            r = 2
            self.canvas.create_oval(x-r, y-r, x+r, y+r, fill="black", outline="black")

    def end_draw(self, event):
        self.drawing = False

    def clear(self):
        self.canvas.delete("all")
        self.points = []
        self.is_animating = False
        if self.after_id:
            self.root.after_cancel(self.after_id)

    def draw_epicycle(self, x, y, radius):
        """
        Helper method for students to draw a circle (epicycle).
        x, y: Center coordinates
        radius: Radius of the circle
        """
        self.canvas.create_oval(x-radius, y-radius, x+radius, y+radius, outline="blue", tags="epicycle")

    def run_transform(self):
        if not self.points: return
        
        # TODO: Implementation
        # 1. Convert (x,y) points to Complex Signal
        sum_x = 0
        sum_y = 0
        n = len(self.points)

        for x, y in self.points:
            sum_x += x
            sum_y += y
        #centroid calculation
        cx = sum_x / n
        cy = sum_y / n


        complex_points = []

        for x, y in self.points:
            shifted_x = x - cx
            shifted_y = y - cy
            z = complex(shifted_x, shifted_y)   # same as (shifted_x + 1j*shifted_y)
            complex_points.append(z)
        
        signal = DiscreteSignal(complex_points)


        # 2. Select Algorithm 
        if self.use_fft.get():
            N = len(signal)
            next_pow2 = 1 << math.ceil(math.log2(max(N, 1)))
            if next_pow2 != N:
                signal = signal.interpolate(next_pow2)
            analyzer = FFTAnalyzer()
        else:
            analyzer = DFTAnalyzer()


        # 3. Compute Transform
        self.fourier_circles = analyzer.compute_dft(signal)
        self.N = len(self.fourier_circles)

        self.freq = []
        for k in range(self.N):
            circle = self.fourier_circles[k]
            radius = abs(circle) / self.N
            angle = np.angle(circle)
            
        
            if k <= self.N // 2:
                freq_index = k
            else:
                freq_index = k - self.N

            self.freq.append((freq_index, radius, angle))

        def get_radius(item):
            return item[1]

        self.freq.sort(key=get_radius, reverse=True)

        
        # self.canvas.delete("all")
        # self.path_points = []
        
        # self.animate_epicycles(mean_point)
        self.animate_epicycles(center_offset=(cx, cy))

    def animate_epicycles(self, center_offset):
        self.is_animating = True
        self.time_step = 0
        self.num_frames = self.N
        
        self.center_offset = center_offset
        self.update_frame()

    def update_frame(self):
        if not self.is_animating: return
        
        self.canvas.delete("epicycle") 
        
        # TODO: Implementation
        # 1. Calculate the current time 't' based on self.time_step
        t = self.time_step / self.num_frames

        # 2. Reconstruct the signal value 'z' at time 't' 
        x = self.center_offset[0]
        y = self.center_offset[1]

        for freq_index, amplitude, phase in self.freq:
            if amplitude < 0.5:      
                continue

            prev_x, prev_y = x, y

            angle = 2 * math.pi * freq_index * t + phase
            x += amplitude * math.cos(angle)
            y += amplitude * math.sin(angle)

        # 3. Draw the epicycles:
            self.draw_epicycle(prev_x, prev_y, amplitude)
            self.canvas.create_line(prev_x, prev_y, x, y,
                                    fill="red", tags="epicycle")
        
        
        self.time_step = (self.time_step + 1)
        # 4. Draw the tips
        self.canvas.create_oval(x-3, y-3, x+3, y+3,
                        fill="green", tags="epicycle")
        # Loop animation
        
        self.after_id = self.root.after(50, self.update_frame)

if __name__ == "__main__":
    root = tk.Tk()
    app = DoodlingApp(root)
    root.mainloop()