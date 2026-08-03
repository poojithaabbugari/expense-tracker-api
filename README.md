

# 💰 Expense Tracker API

A RESTful Expense Tracker API built using **FastAPI** for managing personal expenses. This project allows users to add, view, filter, calculate totals, and delete expense records through REST endpoints.

---

## 🚀 Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense
- JSON-based data storage
- RESTful API design

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- JSON
- Git & GitHub

---

## 📂 Project Structure

```
expense-tracker-api/
│
├── src/
├── tests/
├── expenses.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/poojithaabbugari/expense-tracker-api.git
```

Go into the project

```bash
cd expense-tracker-api
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
uvicorn src.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

This opens the interactive Swagger UI.

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Welcome message |
| POST | /expenses | Add an expense |
| GET | /expenses | View all expenses |
| GET | /expenses?category=Food | Filter expenses |
| GET | /expenses/total | Total expenses |
| DELETE | /expenses/{id} | Delete expense |

---
## Example Request

### POST /expenses

```json
{
  "id": 1,
  "title": "Groceries",
  "amount": 500,
  "category": "Food",
  "date": "2026-07-31"
}
```

### Example Response

```json
{
  "id": 1,
  "title": "Groceries",
  "amount": 500,
  "category": "Food",
  "date": "2026-07-31"
}
```

---

## 🧪 Testing

Run all tests using:

```bash
pytest
```

---

## 🔮 Future Improvements

- Database integration (MongoDB/MySQL)
- User authentication
- Expense update functionality
- Monthly analytics dashboard
- Export expenses to CSV

---

## 👩‍💻 Author

**Poojitha Abbugari**

- GitHub: https://github.com/poojithaabbugari
- LinkedIn: https://www.linkedin.com/in/poojitha-abbugari-1a384234a/
