import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.ttk import Style
import random
import math
import os

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)

def closest_pair(points):
    min_dist = float('inf')
    closest_points = (None, None)
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dist = distance(points[i], points[j])
            if dist < min_dist:
                min_dist = dist
                closest_points = (points[i], points[j])
    return min_dist, closest_points

def karatsuba(x, y):
    if x < 10 or y < 10:
        return x * y
    max_len = max(len(str(x)), len(str(y)))
    half_len = max_len // 2
    
    high1, low1 = divmod(x, 10**half_len)
    high2, low2 = divmod(y, 10**half_len)
    
    z0 = karatsuba(low1, low2)
    z1 = karatsuba((low1 + high1), (low2 + high2))
    z2 = karatsuba(high1, high2)
    
    return (z2 * 10**(2 * half_len)) + ((z1 - z2 - z0) * 10**half_len) + z0

def load_points_from_file(file_path):
    points = []
    with open(file_path, 'r') as f:
        for line in f:
            try:
                x, y = map(float, line.split())
                points.append((x, y))
            except ValueError:
                print(f"Skipping invalid line: {line.strip()}")
    return points


class AlgorithmVisualizerApp:
    
    def __init__(self, root):
        self.root = root
        self.root.title("DAA Project")
        self.root.geometry("900x750")
        self.root.minsize(800, 700)
        
        self.COLOR_BG_PRIMARY = "#171616"
        self.COLOR_BG_SECONDARY = "#373737"
        self.COLOR_TEXT = "#FFFFFF"
        self.COLOR_ACCENT_1 = "#7B1FA2"
        self.COLOR_ACCENT_1_ACTIVE = "#7B1FA2"
        self.COLOR_ACCENT_1_SECONDARY = "#7B1FA2"
        self.COLOR_ACCENT_1_SECONDARY_ACTIVE = "#7B1FA2"
        self.COLOR_ACCENT_2 = "#F6F3F7"
        self.COLOR_ERROR = "#F44336"
        self.COLOR_BTN_FG = "#FFFFFF"
        self.COLOR_BTN_BACK = "#616161"
        self.COLOR_BTN_BACK_ACTIVE = "#424242"
        self.COLOR_BTN_EXIT = "#E53935"
        self.COLOR_BTN_EXIT_ACTIVE = "#C62828"

        self.FONT_TITLE = ("Poppins", 28, "bold")
        self.FONT_HEADING = ("Poppins", 18, "bold")
        self.FONT_BODY = ("Poppins", 12)
        self.FONT_BUTTON = ("Poppins", 12, "bold")
        self.FONT_SMALL = ("Poppins", 10)

        self.root.configure(bg=self.COLOR_BG_PRIMARY)
        
        self.style = Style()
        self.style.theme_use('clam')

        self.style.configure('TFrame', background=self.COLOR_BG_PRIMARY)
        self.style.configure('Card.TFrame', background=self.COLOR_BG_SECONDARY, relief='flat', borderwidth=0, borderradius=10)
        
        self.style.configure('TLabel', font=self.FONT_BODY, background=self.COLOR_BG_PRIMARY, foreground=self.COLOR_TEXT)
        self.style.configure('Title.TLabel', font=self.FONT_TITLE, background=self.COLOR_BG_PRIMARY, foreground=self.COLOR_ACCENT_1)
        self.style.configure('Heading.TLabel', font=self.FONT_HEADING, background=self.COLOR_BG_SECONDARY, foreground=self.COLOR_TEXT)
        self.style.configure('Result.TLabel', font=self.FONT_BODY, background=self.COLOR_BG_SECONDARY, foreground=self.COLOR_TEXT)
        self.style.configure('Goodbye.TLabel', font=self.FONT_HEADING, background=self.COLOR_BG_PRIMARY, foreground=self.COLOR_TEXT)
        self.style.configure('Group.TLabel', font=self.FONT_BODY, background=self.COLOR_BG_PRIMARY, foreground=self.COLOR_ACCENT_1_SECONDARY)

        self.style.configure('TButton', font=self.FONT_BUTTON, padding=12, relief='flat', borderwidth=0)
        self.style.map('TButton',
            background=[('!active', self.COLOR_ACCENT_1), ('active', self.COLOR_ACCENT_1_ACTIVE)],
            foreground=[('!disabled', self.COLOR_BTN_FG)]
        )
        
        self.style.configure('Secondary.TButton', font=self.FONT_BUTTON, padding=10)
        self.style.map('Secondary.TButton',
            background=[('!active', self.COLOR_ACCENT_1_SECONDARY), ('active', self.COLOR_ACCENT_1_SECONDARY_ACTIVE)],
            foreground=[('!disabled', self.COLOR_BTN_FG)]
        )
        
        self.style.configure('Back.TButton', font=self.FONT_BUTTON, padding=10)
        self.style.map('Back.TButton',
            background=[('!active', self.COLOR_BTN_BACK), ('active', self.COLOR_BTN_BACK_ACTIVE)],
            foreground=[('!disabled', self.COLOR_BTN_FG)]
        )
        
        self.style.configure('Exit.TButton', font=self.FONT_BUTTON, padding=12)
        self.style.map('Exit.TButton',
            background=[('!active', self.COLOR_BTN_EXIT), ('active', self.COLOR_BTN_EXIT_ACTIVE)],
            foreground=[('!disabled', self.COLOR_BTN_FG)]
        )
        
        self.style.configure('TCombobox', font=self.FONT_BODY, padding=5)
        self.style.map('TCombobox',
            fieldbackground=[('!focus', self.COLOR_BG_SECONDARY), ('focus', self.COLOR_BG_SECONDARY)],
            background=[('!focus', self.COLOR_ACCENT_1), ('focus', self.COLOR_ACCENT_1)],
            foreground=[('!focus', self.COLOR_TEXT), ('focus', self.COLOR_TEXT)],
            arrowcolor=[('!focus', self.COLOR_TEXT), ('focus', self.COLOR_TEXT)],
            selectbackground=[('!focus', self.COLOR_ACCENT_1), ('focus', self.COLOR_ACCENT_1)],
            selectforeground=[('!focus', self.COLOR_TEXT), ('focus', self.COLOR_TEXT)]
        )

        self.main_menu_frame = ttk.Frame(self.root, style='TFrame', padding=40)
        self.nearest_distance_frame = ttk.Frame(self.root, style='TFrame', padding=40)
        self.integer_multiplication_frame = ttk.Frame(self.root, style='TFrame', padding=40)
        self.goodbye_frame = ttk.Frame(self.root, style='TFrame', padding=40)

        self._create_main_menu()
        self._create_nearest_distance_ui()
        self._create_integer_multiplication_ui()
        self._create_goodbye_screen()

        self.show_main_menu()

    def _create_main_menu(self):
        frame = self.main_menu_frame
        
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
        frame.rowconfigure(2, weight=1)
        frame.rowconfigure(3, weight=1)

        ttk.Label(frame, text="DAA Project", style='Title.TLabel').grid(row=0, column=0, pady=(20, 40))

        ttk.Button(
            frame, 
            text="📍 Nearest Distance", 
            command=self.show_nearest_distance_ui,
            style='TButton',
            width=25
        ).grid(row=1, column=0, pady=15, ipady=10)

        ttk.Button(
            frame, 
            text="✖ Karatsuba Multiplication", 
            command=self.show_integer_multiplication_ui,
            style='TButton',
            width=25
        ).grid(row=2, column=0, pady=15, ipady=10)
        
        ttk.Button(
            frame, 
            text="Exit Program", 
            command=self.on_exit,
            style='Exit.TButton',
            width=25
        ).grid(row=3, column=0, pady=(30, 15), ipady=10)

    def _create_nearest_distance_ui(self):
        frame = self.nearest_distance_frame
        frame.columnconfigure(0, weight=1)
        
        # --- New Header Frame ---
        header_frame = ttk.Frame(frame, style='TFrame')
        header_frame.grid(row=0, column=0, sticky='ew', pady=(0, 30))
        header_frame.columnconfigure(0, weight=0) # Back button
        header_frame.columnconfigure(1, weight=1) # Title
        
        ttk.Button(
            header_frame, 
            text="⬅ Back to Menu", 
            command=self.show_main_menu,
            style='Back.TButton',
            width=15 
        ).grid(row=0, column=0, sticky='w')

        ttk.Label(header_frame, text="📍 Nearest Distance Finder", style='Title.TLabel').grid(row=0, column=1, sticky='n')
        # --- End Header Frame ---

        card = ttk.Frame(frame, style='Card.TFrame', padding=30)
        card.grid(row=1, column=0, sticky='ew')
        card.columnconfigure(0, weight=1)

        ttk.Button(
            card, 
            text="Select Points File (.txt)", 
            command=self.on_select_file,
            style='TButton',
        ).grid(row=0, column=0, pady=10, sticky='ew', ipady=5)
        
        ttk.Button(
            card, 
            text="Generate 10 Random Point Files", 
            command=lambda: self.create_random_files(10, 100),
            style='Secondary.TButton'
        ).grid(row=1, column=0, pady=10, sticky='ew', ipady=5)

        ttk.Separator(card, orient='horizontal').grid(row=2, column=0, pady=20, sticky='ew')

        ttk.Label(card, text="Result:", style='Heading.TLabel').grid(row=3, column=0, pady=(0, 10))
        
        self.result_label = ttk.Label(
            card, 
            text="Please select a file to begin.", 
            style='Result.TLabel',
            wraplength=600, 
            justify="center",
            font=self.FONT_BODY
        )
        self.result_label.grid(row=4, column=0, pady=10, ipady=20)

    def _create_integer_multiplication_ui(self):
        frame = self.integer_multiplication_frame
        frame.columnconfigure(0, weight=1)
        
        header_frame = ttk.Frame(frame, style='TFrame')
        header_frame.grid(row=0, column=0, sticky='ew', pady=(0, 30))
        header_frame.columnconfigure(0, weight=0) 
        header_frame.columnconfigure(1, weight=1) 
        
        ttk.Button(
            header_frame, 
            text="⬅ Back to Menu", 
            command=self.show_main_menu,
            style='Back.TButton',
            width=15 
        ).grid(row=0, column=0, sticky='w')

        ttk.Label(header_frame, text="✖ Karatsuba Multiplication", style='Title.TLabel').grid(row=0, column=1, sticky='n')

        card = ttk.Frame(frame, style='Card.TFrame', padding=30)
        card.grid(row=1, column=0, sticky='ew')
        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=1)

        ttk.Label(card, text="Select File 1:", style='Heading.TLabel', font=self.FONT_BODY, background=self.COLOR_BG_SECONDARY).grid(row=0, column=0, sticky='w', pady=(0, 5))
        self.file1_combo = ttk.Combobox(card, state="readonly", font=self.FONT_BODY, width=30)
        self.file1_combo.grid(row=1, column=0, sticky='ew', padx=(0, 10))

        ttk.Label(card, text="Select File 2:", style='Heading.TLabel', font=self.FONT_BODY, background=self.COLOR_BG_SECONDARY).grid(row=0, column=1, sticky='w', pady=(0, 5))
        self.file2_combo = ttk.Combobox(card, state="readonly", font=self.FONT_BODY, width=30)
        self.file2_combo.grid(row=1, column=1, sticky='ew', padx=(10, 0))
        
        ttk.Button(
            card, 
            text="Generate 10 Random Input Files", 
            command=self.generate_random_inputs,
            style='Secondary.TButton'
        ).grid(row=2, column=0, pady=20, sticky='ew', ipady=5, padx=(0, 10))
        
        ttk.Button(
            card, 
            text="Multiply Selected Files", 
            command=self.multiply_files,
            style='TButton'
        ).grid(row=2, column=1, pady=20, sticky='ew', ipady=5, padx=(10, 0))

        ttk.Separator(card, orient='horizontal').grid(row=3, column=0, columnspan=2, pady=20, sticky='ew')

        ttk.Label(card, text="Result:", style='Heading.TLabel').grid(row=4, column=0, columnspan=2, pady=(0, 10))
        
        self.result_display = tk.Text(
            card, 
            height=10, 
            width=70, 
            font=self.FONT_BODY, 
            wrap=tk.WORD, 
            bg=self.COLOR_BG_PRIMARY, 
            fg=self.COLOR_TEXT,
            relief='solid',
            borderwidth=1,
            padx=10,
            pady=10,
            insertbackground=self.COLOR_TEXT,
            selectbackground=self.COLOR_ACCENT_1
        )
        self.result_display.grid(row=5, column=0, columnspan=2, sticky='ew')
        self.result_display.insert(tk.END, "Results will appear here...")
        self.result_display.config(state=tk.DISABLED)
        self.list_available_files()

    def _create_goodbye_screen(self):
        frame = self.goodbye_frame
        frame.columnconfigure(0, weight=1)
        frame.rowconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
        frame.rowconfigure(2, weight=1)
        
        container = ttk.Frame(frame, style='TFrame')
        container.grid(row=1, column=0)

        ttk.Label(
            container, 
            text="Thanks For Using Our Program", 
            style='Goodbye.TLabel'
        ).pack(pady=(0, 30))
        
        ttk.Label(
            container, 
            text="Group Members:", 
            style='Group.TLabel', 
            font=self.FONT_HEADING
        ).pack(pady=(20, 10))
        
        members = [
            "Roshaan Haider (23K-0724)",
            "Affan Rehman (23K-0562)",
            "Moazzam Junaid (23K-0630)",
            "Mujtaba Khan (23K-0668)"
        ]
        
        for member in members:
            ttk.Label(
                container, 
                text=member, 
                style='Group.TLabel'
            ).pack()

    
    def _hide_all_frames(self):
        self.main_menu_frame.pack_forget()
        self.nearest_distance_frame.pack_forget()
        self.integer_multiplication_frame.pack_forget()
        self.goodbye_frame.pack_forget()

    def show_main_menu(self):
        self._hide_all_frames()
        self.main_menu_frame.pack(fill='both', expand=True)

    def show_nearest_distance_ui(self):
        self._hide_all_frames()
        self.nearest_distance_frame.pack(fill='both', expand=True)

    def show_integer_multiplication_ui(self):
        self._hide_all_frames()
        self.list_available_files()
        self.integer_multiplication_frame.pack(fill='both', expand=True)

    def on_exit(self):
        self._hide_all_frames()
        self.goodbye_frame.pack(fill='both', expand=True)
        self.root.after(5000, self.root.destroy)

    def create_random_files(self, num_files, num_points):
        created_files = []
        for i in range(1, num_files + 1):
            filename = f'points_file_{i}.txt'
            with open(filename, 'w') as f:
                for _ in range(num_points):
                    x = random.randint(0, 10000)
                    y = random.randint(0, 10000)
                    f.write(f'{x} {y}\n')
            created_files.append(filename)
        
        messagebox.showinfo(
            "Files Created", 
            f"Successfully created {num_files} files:\n\n" + "\n".join(created_files)
        )

    def on_select_file(self):
        file_path = filedialog.askopenfilename(
            title='Select a points file', 
            filetypes=[('Text Files', '*.txt')]
        )
        if not file_path:
            return

        try:
            points = load_points_from_file(file_path)
            if len(points) < 2:
                self.result_label.config(text="Not enough points to find a closest pair.", foreground=self.COLOR_ERROR)
                return

            min_dist, (p1, p2) = closest_pair(points)
            
            result_text = f"File: {os.path.basename(file_path)}\n"
            result_text += f"Total Points: {len(points)}\n\n"
            result_text += f"The shortest distance is: {min_dist:.4f}\n"
            result_text += f"Closest points: {p1} and {p2}"
            
            self.result_label.config(text=result_text, foreground=self.COLOR_ACCENT_2)
            
        except Exception as e:
            messagebox.showerror("Error", f"Could not load or process file: {e}")
            self.result_label.config(text=f"Error: {e}", foreground=self.COLOR_ERROR)

    def generate_random_inputs(self):
        for i in range(1, 11):
            num = random.randint(10**99, 10**100 - 1)
            with open(f'random_input_{i}.txt', 'w') as f:
                f.write(f"{num}\n")
        
        messagebox.showinfo("Files Created", "Successfully created 10 random input files (random_input_1.txt to 10.txt).")
        self.list_available_files()

    def list_available_files(self):
        try:
            files = [f for f in os.listdir() if f.startswith('random_input_') and f.endswith('.txt')]
            files.sort(key=lambda x: int(x.split('_')[2].split('.')[0]))
            
            if not files:
                files = ["No files found. Please generate inputs."]
                self.file1_combo.set("")
                self.file2_combo.set("")
            
            self.file1_combo['values'] = files
            self.file2_combo['values'] = files
            
            if files and "No files" not in files[0]:
                self.file1_combo.current(0)
                if len(files) > 1:
                    self.file2_combo.current(1)
                else:
                    self.file2_combo.current(0)
                    
        except Exception as e:
            messagebox.showerror("File Error", f"Error listing files: {e}")

    def multiply_files(self):
        file1 = self.file1_combo.get()
        file2 = self.file2_combo.get()

        if not file1 or not file2 or "No files" in file1:
            messagebox.showerror("Input Error", "Please select two valid files. Generate inputs if list is empty.")
            return
            
        try:
            with open(file1, 'r') as f1, open(file2, 'r') as f2:
                x = int(f1.readline().strip())
                y = int(f2.readline().strip())

            result = karatsuba(x, y)
            
            x_str = f"{x:,}"
            y_str = f"{y:,}"
            result_str = f"{result:,}"

            result_text = f"Integer 1 from {file1}\n{x_str}\n\n"
            result_text += f"Integer 2 from {file2}\n{y_str}\n\n"
            result_text += f"Karatsuba Result\n{result_str}"
            
            self.result_display.config(state=tk.NORMAL)
            self.result_display.delete(1.0, tk.END)
            self.result_display.insert(tk.END, result_text)
            self.result_display.config(state=tk.DISABLED)

        except ValueError:
            messagebox.showerror("Input Error", "Please ensure the files contain valid large integers.")
        except FileNotFoundError:
            messagebox.showerror("File Error", f"Could not find one of the files: {file1} or {file2}")
        except Exception as e:
            messagebox.showerror("Error", f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = AlgorithmVisualizerApp(root)
    root.mainloop()