import tkinter as tk
from tkinter import font
import math
import random

class TeddyDayApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Happy Teddy Day 💕")
        self.root.geometry("800x600")
        self.root.configure(bg="#FFF5F0")
        
        self.current_frame = None
        self.show_welcome_page()
    
    def clear_frame(self):
        """Clear current frame"""
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = tk.Frame(self.root, bg="#FFF5F0")
        self.current_frame.pack(fill=tk.BOTH, expand=True)
    
    def show_welcome_page(self):
        """Welcome page with animated teddy"""
        self.clear_frame()
        
        # Title with animation
        title_font = font.Font(family="Arial", size=32, weight="bold")
        title = tk.Label(self.current_frame, text="Happy Teddy Day 💕", 
                        font=title_font, fg="#8B6F6F", bg="#FFF5F0")
        title.pack(pady=20)
        
        # Canvas for teddy bear
        canvas = tk.Canvas(self.current_frame, width=300, height=300, 
                          bg="#FFF5F0", highlightthickness=0)
        canvas.pack(pady=20)
        
        self.draw_teddy(canvas, 150, 150)
        self.animate_teddy_blink(canvas)
        
        # Navigation buttons
        button_frame = tk.Frame(self.current_frame, bg="#FFF5F0")
        button_frame.pack(pady=20)
        
        self.create_button(button_frame, "Message", self.show_message_page)
        self.create_button(button_frame, "Gallery", self.show_gallery)
        self.create_button(button_frame, "Interact", self.show_interaction)
    
    def draw_teddy(self, canvas, x, y, scale=1):
        """Draw a cute teddy bear"""
        # Body
        canvas.create_oval(x-40*scale, y-20*scale, x+40*scale, y+80*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        
        # Head
        canvas.create_oval(x-35*scale, y-80*scale, x+35*scale, y-10*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        
        # Ears
        canvas.create_oval(x-50*scale, y-85*scale, x-30*scale, y-60*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        canvas.create_oval(x+30*scale, y-85*scale, x+50*scale, y-60*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        
        # Eyes
        canvas.create_oval(x-15*scale, y-50*scale, x-5*scale, y-40*scale, 
                          fill="black")
        canvas.create_oval(x+5*scale, y-50*scale, x+15*scale, y-40*scale, 
                          fill="black")
        
        # Nose
        canvas.create_oval(x-5*scale, y-25*scale, x+5*scale, y-15*scale, 
                          fill="#8B6F6F")
        
        # Paws
        canvas.create_oval(x-30*scale, y+60*scale, x-10*scale, y+85*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        canvas.create_oval(x+10*scale, y+60*scale, x+30*scale, y+85*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        
        # Arms
        canvas.create_oval(x-50*scale, y+10*scale, x-35*scale, y+50*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
        canvas.create_oval(x+35*scale, y+10*scale, x+50*scale, y+50*scale, 
                          fill="#D4A574", outline="#8B6F6F", width=2)
    
    def animate_teddy_blink(self, canvas):
        """Animate teddy blinking"""
        canvas.create_oval(150-15, 100-50, 150-5, 100-40, fill="black", tags="eye_left")
        canvas.create_oval(150+5, 100-50, 150+15, 100-40, fill="black", tags="eye_right")
        
        def blink():
            canvas.delete("eye_left", "eye_right")
            canvas.create_line(150-15, 100-45, 150-5, 100-45, fill="black", width=2)
            canvas.create_line(150+5, 100-45, 150+15, 100-45, fill="black", width=2)
            self.root.after(200, lambda: self.open_eyes(canvas))
        
        self.root.after(3000, blink)
    
    def open_eyes(self, canvas):
        """Open teddy's eyes"""
        canvas.delete("eye_left", "eye_right")
        canvas.create_oval(150-15, 100-50, 150-5, 100-40, fill="black", tags="eye_left")
        canvas.create_oval(150+5, 100-50, 150+15, 100-40, fill="black", tags="eye_right")
        self.root.after(2500, lambda: self.animate_teddy_blink(canvas))
    
    def show_message_page(self):
        """Message revelation page"""
        self.clear_frame()
        
        title = tk.Label(self.current_frame, text="Dear Friend 💌", 
                        font=("Arial", 24, "bold"), fg="#8B6F6F", bg="#FFF5F0")
        title.pack(pady=20)
        
        text_box = tk.Text(self.current_frame, height=8, width=60, 
                          font=("Arial", 11), bg="#FFE4E1", fg="#8B6F6F", 
                          relief=tk.FLAT, bd=0)
        text_box.pack(pady=20, padx=20)
        text_box.insert(tk.END, "You're as cuddly as a teddy bear! 🧸\nThank you for being amazing.\nHappy Teddy Day! 💕")
        text_box.config(state=tk.DISABLED)
        
        button_frame = tk.Frame(self.current_frame, bg="#FFF5F0")
        button_frame.pack(pady=20)
        
        self.create_button(button_frame, "Back", self.show_welcome_page)
    
    def show_gallery(self):
        """Teddy gallery with different designs"""
        self.clear_frame()
        
        title = tk.Label(self.current_frame, text="Teddy Gallery 🎨", 
                        font=("Arial", 24, "bold"), fg="#8B6F6F", bg="#FFF5F0")
        title.pack(pady=20)
        
        canvas_frame = tk.Frame(self.current_frame, bg="#FFF5F0")
        canvas_frame.pack()
        
        for i in range(3):
            canvas = tk.Canvas(canvas_frame, width=200, height=200, 
                              bg="#" + "".join([hex(random.randint(200, 255))[2:] for _ in range(3)]),
                              highlightthickness=0)
            canvas.grid(row=0, column=i, padx=10)
            self.draw_teddy(canvas, 100, 100, scale=0.8)
        
        button_frame = tk.Frame(self.current_frame, bg="#FFF5F0")
        button_frame.pack(pady=20)
        
        self.create_button(button_frame, "Back", self.show_welcome_page)
    
    def show_interaction(self):
        """Interactive teddy with particle effects"""
        self.clear_frame()
        
        canvas = tk.Canvas(self.current_frame, width=600, height=400, 
                          bg="#FFF5F0", highlightthickness=0)
        canvas.pack(pady=20)
        
        self.draw_teddy(canvas, 300, 200)
        
        def click_teddy(event):
            """Create hearts and sparkles on click"""
            for _ in range(15):
                x = 300 + random.randint(-50, 50)
                y = 200 + random.randint(-80, 80)
                canvas.create_text(x, y, text="💕", font=("Arial", 20))
                self.root.after(500, lambda: canvas.delete("all"))
                self.draw_teddy(canvas, 300, 200)
        
        canvas.bind("<Button-1>", click_teddy)
        
        instruction = tk.Label(self.current_frame, text="Click the teddy for a hug! 🤗", 
                              font=("Arial", 12), fg="#D4A574", bg="#FFF5F0")
        instruction.pack()
        
        self.create_button(self.current_frame, "Back", self.show_welcome_page)
    
    def create_button(self, parent, text, command):
        """Create styled button"""
        button = tk.Button(parent, text=text, command=command, 
                          bg="#D4A574", fg="white", font=("Arial", 11, "bold"),
                          padx=20, pady=10, relief=tk.FLAT, cursor="hand2")
        button.pack(side=tk.LEFT, padx=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = TeddyDayApp(root)
    root.mainloop()