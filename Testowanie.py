import tkinter as tk
import unittest

class SumApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sum App")
        
        self.entry1 = tk.Entry(self)
        self.entry1.pack()
        
        self.entry2 = tk.Entry(self)
        self.entry2.pack()
        
        self.btn = tk.Button(self, text="Oblicz", command=self.calculate)
        self.btn.pack()
        
        self.label = tk.Label(self, text="")
        self.label.pack()

    def calculate(self):
        try:
            num1 = float(self.entry1.get())
            num2 = float(self.entry2.get())
            result = num1 + num2
            self.label.config(text=f"Wynik: {result}")
        except ValueError:
            self.label.config(text="Błąd danych")

class TestSumApp(unittest.TestCase):
    def setUp(self):
        self.app = SumApp()
        self.app.withdraw()
        
    def tearDown(self):
        self.app.destroy()
        
    def test_addition(self):
        self.app.entry1.insert(0, "5")
        self.app.entry2.insert(0, "10")
        
        self.app.btn.invoke()
        result = self.app.label.cget("text")
        self.assertEqual(result, "Wynik: 15.0")
        
    def test_invalid_input(self):
        self.app.entry1.insert(0, "abc")
        self.app.entry2.insert(0, "5")
        
        self.app.btn.invoke()
        result = self.app.label.cget("text")
        self.assertEqual(result, "Błąd danych")
        
    def test_empty_input(self):
        self.app.entry1.insert(0, "")
        self.app.entry2.insert(0, "")
        
        self.app.btn.invoke()
        result = self.app.label.cget("text")
        self.assertEqual(result, "Błąd danych")

if __name__ == "__main__":
    unittest.main()
