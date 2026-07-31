from fastapi import FastAPI, HTTPException
from src.models import Expense
from src.storage import load_expenses, save_expenses

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker API"}


@app.post("/expenses", status_code=201)
def add_expense(expense: Expense):
    expenses = load_expenses()

    if any(e["id"] == expense.id for e in expenses):
        raise HTTPException(
            status_code=400,
            detail="Expense ID already exists"
        )

    expenses.append(expense.model_dump())
    save_expenses(expenses)

    return expense


@app.get("/expenses")
def get_expenses(category: str = None):
    expenses = load_expenses()

    if category:
        expenses = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return expenses


@app.get("/expenses/total")
def get_total(category: str = None):
    expenses = load_expenses()

    if category:
        total = sum(
            expense["amount"]
            for expense in expenses
            if expense["category"].lower() == category.lower()
        )
        return {"category": category, "total": total}

    total = sum(expense["amount"] for expense in expenses)
    return {"total": total}


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    expense_exists = any(expense["id"] == expense_id for expense in expenses)

    if not expense_exists:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    updated_expenses = [
        expense for expense in expenses
        if expense["id"] != expense_id
    ]

    save_expenses(updated_expenses)

    return {"message": "Expense deleted successfully"}