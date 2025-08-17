import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
import pyautogui
import keyboard
import threading
import time
import json
import os


class BotApp:

    PERSISTENCE_FILE = "sequences.json"


    def __init__(self, root):
        self.root = root
        self.root.title("AFK Player")
        self.root.geometry("600x400")  # Width x Height in pixels
        self.root.configure(bg="#1e1e1e")  # Use any color: hex, name, etc.


        self.sequences = {}  # name: list of (action, value, delay)

        self.current_sequence_name = None
        self.running_thread = None
        self.stop_flag = threading.Event()

        self.build_gui()
        self.load_sequences()


    def build_gui(self):
        # Sequence selector
        top_frame = tk.Frame(self.root)
        top_frame.configure(bg="#1e1e1e")
        top_frame.pack(pady=5)

        self.sequence_var = tk.StringVar()
        self.sequence_menu = ttk.Combobox(top_frame, textvariable=self.sequence_var, state="readonly", width=30)
        self.sequence_menu.pack(side=tk.LEFT, padx=5)

        ttk.Button(top_frame, text="New Sequence", command=self.create_sequence).pack(side=tk.LEFT, padx=5)
        ttk.Button(top_frame, text="Delete", command=self.delete_sequence).pack(side=tk.LEFT)

        # Action listbox
        self.action_listbox = tk.Listbox(self.root, width=60, height=10)
        self.action_listbox.pack(pady=5)

        # Add action
        entry_frame = tk.Frame(self.root)
        entry_frame.configure(bg="#1e1e1e")
        entry_frame.pack(pady=5)

        self.action_type = ttk.Combobox(entry_frame, values=["move", "click", "type", "key"], width=10)
        self.action_type.set("move")
        self.action_type.pack(side=tk.LEFT)

        self.action_value = tk.Entry(entry_frame, width=25)
        self.action_value.pack(side=tk.LEFT, padx=5)

        self.delay_entry = tk.Entry(entry_frame, width=5)
        self.delay_entry.insert(0, "0.5")
        self.delay_entry.pack(side=tk.LEFT)

        ttk.Button(entry_frame, text="Add Action", command=self.add_action).pack(side=tk.LEFT, padx=5)

        # Play / Stop buttons
        button_frame = tk.Frame(self.root)
        button_frame.configure(bg="#1e1e1e")

        button_frame.pack(pady=10)

        self.play_button = ttk.Button(button_frame, text="▶ Play", command=self.play_sequence)
        self.play_button.pack(side=tk.LEFT, padx=15)

        self.stop_button = ttk.Button(button_frame, text="■ Stop", command=self.stop_sequence)
        self.stop_button.pack(side=tk.LEFT)

        # Events
        self.sequence_menu.bind("<<ComboboxSelected>>", self.select_sequence)

        style = ttk.Style()
        style.configure("Playing.TButton", background="green", foreground="white")

    def create_sequence(self):
        name = simpledialog.askstring("Sequence Name", "Enter a name for the new sequence:")
        if not name:
            return
        if name in self.sequences:
            messagebox.showerror("Error", "Sequence name already exists.")
            return

        self.sequences[name] = []
        self.sequence_menu['values'] = list(self.sequences.keys())
        self.sequence_menu.set(name)
        self.select_sequence()
        self.save_sequences()

    def delete_sequence(self):
        name = self.sequence_var.get()
        if not name:
            return
        if self.running_thread and self.running_thread.is_alive() and name == self.current_sequence_name:
            self.stop_sequence()
        del self.sequences[name]
        self.sequence_menu['values'] = list(self.sequences.keys())
        self.sequence_menu.set("")
        self.action_listbox.delete(0, tk.END)
        self.save_sequences()

    def select_sequence(self, event=None):
        name = self.sequence_var.get()
        self.current_sequence_name = name
        self.action_listbox.delete(0, tk.END)
        if name in self.sequences:
            for action, value, delay in self.sequences[name]:
                self.action_listbox.insert(tk.END, f"{action} | {value} | {delay}s")

    def add_action(self):
        name = self.sequence_var.get()
        if not name:
            messagebox.showerror("Error", "Please select or create a sequence first.")
            return
        action = self.action_type.get()
        value = self.action_value.get()
        try:
            delay = float(self.delay_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid delay.")
            return
        self.sequences[name].append((action, value, delay))
        self.action_listbox.insert(tk.END, f"{action} | {value} | {delay}s")
        self.action_value.delete(0, tk.END)
        self.save_sequences()

    def run_sequence(self, actions):
        while not self.stop_flag.is_set():
            for action, value, delay in actions:
                if self.stop_flag.is_set():
                    break
                if action == 'move':
                    try:
                        x, y = map(int, value.split(','))
                        pyautogui.moveTo(x, y)
                    except:
                        print(f"Invalid move coordinates: {value}")
                elif action == 'click':
                    pyautogui.click(button=value)
                elif action == 'type':
                    pyautogui.write(value)
                elif action == 'key':
                    pyautogui.press(value)
                time.sleep(delay)
        self.running_thread = None


    def play_sequence(self):
        if self.running_thread and self.running_thread.is_alive():
            self.stop_sequence()
            time.sleep(0.2)

        name = self.sequence_var.get()
        if not name or name not in self.sequences:
            return
        self.stop_flag.clear()

         # 🔵 Highlight Play Button
        self.play_button.configure(style="Playing.TButton")

        self.running_thread = threading.Thread(target=self.run_sequence, args=(self.sequences[name],))
        self.running_thread.start()

    def stop_sequence(self):
        self.stop_flag.set()
        if self.running_thread:
            self.running_thread.join(timeout=1)
        self.running_thread = None

         # 🔙 Reset Play Button Style
        self.play_button.configure(style="TButton")


    def save_sequences(self):
        with open(self.PERSISTENCE_FILE, 'w') as f:
            json.dump(self.sequences, f)

    def load_sequences(self):
        if os.path.exists(self.PERSISTENCE_FILE):
            with open(self.PERSISTENCE_FILE, 'r') as f:
                self.sequences = json.load(f)
                self.sequence_menu['values'] = list(self.sequences.keys())


if __name__ == "__main__":
    root = tk.Tk()
    app = BotApp(root)
    root.mainloop()
