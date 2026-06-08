from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow frontend to connect
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global State Accumulator (Outisde the loop logic)
total = 0.0
transactions = []

class ExpenseInput(BaseModel):
    amount: str

@app.post("/add-expense")
def add_expense(expense: ExpenseInput):
    global total
    global transactions
    
    try:
        # Gatekeeper phase: strictly validates numeric input
        new_expense = float(expense.amount)
        if new_expense <= 0:
            raise ValueError("Amount must be positive")
    except ValueError:
        return {"success": False, "error": "Invalid Data — non-numeric input rejected"}
        
    # Accumulator logic
    total += new_expense
    transactions.append(new_expense)
    
    return {
        "success": True, 
        "amount_added": new_expense, 
        "current_total": total
    }

@app.get("/total")
def get_total():
    return {
        "total": total,
        "transaction_count": len(transactions)
    }

@app.post("/reset")
def reset_session():
    global total
    global transactions
    
    final_total = total
    
    # Reset state to zero
    total = 0.0
    transactions = []
    
    return {
        "message": "Session ended",
        "final_total": final_total
    }

@app.get("/transactions")
def get_transactions():
    return {
        "transactions": transactions
    }
