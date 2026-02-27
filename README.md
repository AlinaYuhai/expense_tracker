Expense Tracker (Python)

A simple console-based Expense Tracker built with Python.  
The application allows users to track income and expenses, store data in a CSV file, calculate the balance, and visualize expenses by category.

---

Features

- ➕ Add income transactions  
- ➖ Add expense transactions  
- 📊 Calculate total balance  
- 📈 Visualize expenses by category (matplotlib)  
- 💾 Store data in a CSV file  
- 📂 Clean project structure with separated logic  

---

Technologies Used

- Python 3
- CSV (Python standard library)
- matplotlib
- Git & GitHub

---

Project Structure

Expense_Tracker/
│
├── main.py # Application menu
├── tracker.py # Transaction logic
├── stats.py # Balance calculation & charts
├── data.csv # Data storage
├── requirements.txt # Project dependencies
└── README.md


---

⚙ Installation & Setup

1. git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker

2. python3 -m venv .venv
source .venv/bin/activate  #MacOS/Linux
On Windows: .venv\Scripts\activate

3. pip install -r requirements.txt

4. python main.py

 Example
 
The program allows you to:
Add income and expense records
Automatically calculate your current balance
Generate a bar chart of expenses grouped by category

 Learning Goals
 
This project demonstrates:
Working with files (CSV)
Modular Python structure
Data processing
Basic data visualization
Virtual environments
Git workflow

 Future Improvements
 
Add filtering by date
Add monthly statistics
Store data in SQLite
Create a web version (Flask/FastAPI)
Build a GUI version
