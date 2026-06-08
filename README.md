# @babel/helpers

> Collection of helper functions used by Babel transforms.

See our website [@babel/helpers](https://babeljs.io/docs/babel-helpers) for more information.

## Install

Using npm:

```sh
npm install --save-dev @babel/helpers
```

or using yarn:

```sh
yarn add @babel/helpers --dev
```
# 💸 Expense Tracker

A full-stack **Expense Tracker** web application built as part of the **DecodeLabs Python Programming Industrial Training Kit — Project 2 (Batch 2026)**.

This project demonstrates core backend engineering concepts: data accumulation, input validation, state preservation, and the IPO (Input → Process → Output) model.

---

## 🚀 Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | React.js + Tailwind CSS |
| Backend | Python + FastAPI |
| Server | Uvicorn |
| State | In-Memory (Accumulator Pattern) |

---

## 🧠 Core Concepts Demonstrated

- **Accumulator Pattern** — `total += new_expense` (state persists across transactions)
- **The Gatekeeper** — Input type conversion with `int()`/`float()`, rejecting non-numeric data via `ValueError`
- **Defensive Coding (Poka-Yoke)** — try/except blocks prevent invalid data from corrupting the total
- **Sentinel Value / Kill Switch** — Reset endpoint gracefully ends a session and returns the final total
- **IPO Model** — Clear separation of Input, Process, and Output layers
- **Decoupled Architecture** — Logic (backend) is separated from Display (frontend)

---

## 📁 Project Structure

```
Expense-Tracker/
├── backend/
│   ├── main.py          # FastAPI app with all endpoints
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.jsx      # Main React component
│   │   └── index.css    # Styles
│   ├── package.json
│   └── index.html
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites

- [Python 3.12+](https://www.python.org/downloads/) — make sure to check **"Add Python to PATH"** during installation
- [Node.js](https://nodejs.org/) (for the frontend)

---

### 🔧 Backend Setup

```bash
# Navigate to the backend folder
cd backend

# Install dependencies
pip install fastapi uvicorn

# Start the server
python -m uvicorn main:app --reload
```

The backend will run at: `http://127.0.0.1:8000`

---

### 🎨 Frontend Setup

```bash
# Navigate to the frontend folder
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend will run at: `http://localhost:5173`

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/add-expense` | Add a new expense (validates input) |
| `GET` | `/total` | Get current running total |
| `GET` | `/transactions` | Get all transactions in the session |
| `POST` | `/reset` | End session, return final total, reset to zero |

### Example Request & Response

**POST** `/add-expense`
```json
// Request
{ "amount": "100" }

// Success Response
{ "success": true, "amount_added": 100, "current_total": 250 }

// Invalid Input Response
{ "success": false, "error": "Invalid Data — non-numeric input rejected" }
```

---

## ✅ Quality Checklist (Audit Standard)

- [x] Handles 5+ transactions without breaking
- [x] `total` variable initialized outside the loop/request cycle
- [x] `ValueError` caught on every input — invalid data never corrupts state
- [x] Reset endpoint returns final total before clearing session

---

## 📸 Features

- ➕ Add expenses with real-time total update
- 🧾 Live transaction log (ledger view)
- ❌ Inline error messages for invalid inputs
- 🔴 Reset / Kill Switch button with final total confirmation
- 💰 Formatted currency display

---

## 🏫 About This Project

This project was built as **Project 2** of the DecodeLabs Python Programming Industrial Training Kit (Batch 2026). The goal was to master data processing and accumulation — the foundation of all backend financial logic.

> *"Before you build complex financial software, you must master how to store, update, and process numerical data in real-time."*
> — DecodeLabs

---

## 👨‍💻 Author

Built with 💻 by **Muhammad Mukarram**
Part of the DecodeLabs Internship Program — Batch 2026
