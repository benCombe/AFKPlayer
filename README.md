# 🎮 AFK Player (Python GUI Bot)

AFK Player is a Python GUI application that lets you create and run programmable **mouse and keyboard sequences**, ideal for simple automation tasks in games or repetitive tasks like clicking, typing, or holding keys.

Designed with an intuitive `tkinter` interface, this app allows you to:
- Create multiple named sequences
- Add actions like key presses, typing, clicks, and cursor movement
- Loop a sequence continuously until stopped
- Save and load sequences automatically
- Start/stop execution with a single click

> 🛡️ Use responsibly. Intended for personal use and automation in offline or non-restrictive environments. Not for use in online games that prohibit automation.

---

## 🖼️ Interface Preview

- ✅ Dropdown to select named sequences
- ➕ Add new sequences or delete existing ones
- 🧩 Add actions with type, value, and delay
- ▶️ Play a sequence (only one at a time)
- ⏹️ Stop a running sequence
- 💾 Sequences are persisted in a JSON file

---

## 📦 Requirements

Install dependencies using:

```bash
python -m pip install -r dependencies.txt
