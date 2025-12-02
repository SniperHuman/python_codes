import tkinter as tk
from PIL import Image, ImageTk
import math
import os

class VectorApp:
    def __init__(self, root, img_folder):
        self.root = root
        self.root.title("V_vector and Angle")

        
        self.img_folder = img_folder
        self.img_files = sorted([f for f in os.listdir(img_folder) if f.lower().endswith((".png", ".jpg", ".jpeg"))])
        self.current_index = 0

        
        self.load_image(self.img_files[self.current_index])

        
        self.canvas = tk.Canvas(root, width=self.w, height=self.h)
        self.canvas.pack()

        
        self.bg_item = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        
        self.canvas.bind("<Button-1>", self.add_point)

        
        self.origin = None

        
        self.rel_x = []
        self.rel_y = []

        
        self.mid_x = []
        self.mid_y = []

        
        self.angles = []

        
        self.first_length = None

        
        self.label = tk.Label(root, text="Angle: -")
        self.label.pack()

        
        self.length_label = tk.Label(root, text="First line length: -")
        self.length_label.pack()

        
        self.reset_button = tk.Button(root, text="reset", command=self.reset)
        self.reset_button.pack()

    def load_image(self, filename):
        path = os.path.join(self.img_folder, filename)
        img = Image.open(path)
        self.w, self.h = img.size
        self.bg_photo = ImageTk.PhotoImage(img)

    def add_point(self, event):
        x, y = event.x, event.y

        
        if self.origin is None:
            self.origin = (x, y)
            print(f"Origin set at: {self.origin}")
            self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="blue")
            return  

        
        rel_x_val = x - self.origin[0]
        rel_y_val = -(y - self.origin[1])
        self.rel_x.append(rel_x_val)
        self.rel_y.append(rel_y_val)

        
        self.canvas.create_oval(x-5, y-5, x+5, y+5, fill="red")

        
        if len(self.rel_x) % 2 == 0:
            
            p1_screen = (self.origin[0] + self.rel_x[-2], self.origin[1] + self.rel_y[-2])
            p2_screen = (self.origin[0] + self.rel_x[-1], self.origin[1] + self.rel_y[-1])
            vx, vy = p2_screen[0] - p1_screen[0], p2_screen[1] - p1_screen[1]
            self.canvas.create_line(p1_screen[0], p1_screen[1], p2_screen[0], p2_screen[1], arrow=tk.BOTH)

            
            theta = math.degrees(math.atan2(-vy, vx))
            if theta > 90:
                theta -= 180
            elif theta < -90:
                theta += 180
            self.angles.append(theta)

            
            mid_x_val = (self.rel_x[-2] + self.rel_x[-1]) / 2
            mid_y_val = (self.rel_y[-2] + self.rel_y[-1]) / 2
            self.mid_x.append(mid_x_val)
            self.mid_y.append(mid_y_val)

            
            if self.first_length is None:
                dx = self.rel_x[-1] - self.rel_x[-2]
                dy = self.rel_y[-1] - self.rel_y[-2]
                self.first_length = math.hypot(dx, dy)
                self.length_label.config(text=f"First line length: {self.first_length:.2f}")
                print(f"First line length: {self.first_length:.2f}")

            
            self.label.config(text=f"Angle: {theta:.2f}°")
            print("Relative X:", self.rel_x)
            print("Relative Y:", self.rel_y)
            print("Angles:", self.angles)
            print("Mid X:", self.mid_x)
            print("Mid Y:", self.mid_y)

            
            self.current_index = (self.current_index + 1) % len(self.img_files)
            self.load_image(self.img_files[self.current_index])
            self.canvas.delete("all")
            self.bg_item = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
            
            self.canvas.create_oval(self.origin[0]-5, self.origin[1]-5, self.origin[0]+5, self.origin[1]+5, fill="blue")

    def reset(self, event=None):
        self.canvas.delete("all")
        self.bg_item = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        self.origin = None
        self.rel_x = []
        self.rel_y = []
        self.mid_x = []
        self.mid_y = []
        self.angles = []
        self.first_length = None
        self.label.config(text="Angle: -")
        self.length_label.config(text="First line length: -")

    def Delete(self, event=None):
        if self.angles:
            self.angles.pop()
        if self.rel_x:
            self.rel_x.pop()
        if self.rel_y:
            self.rel_y.pop()
        if self.mid_x:
            self.mid_x.pop()
        if self.mid_y:
            self.mid_y.pop()
        if self.first_length is not None and len(self.angles) == 0:
            self.first_length = None
            self.length_label.config(text="First line length: -")

if __name__ == "__main__":
    root = tk.Tk()
    folder_path = "frames"  
    app = VectorApp(root, folder_path)
    root.bind("<space>", app.reset)
    root.bind("z", app.Delete)
    root.mainloop()
