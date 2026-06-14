# 📈 Stock Portfolio Tracker — CodeAlpha Python Internship Task 2

A simple command-line stock portfolio tracker that calculates the total investment value based on user-entered stock quantities and predefined prices.

## 📌 About the Project

This project is part of the **CodeAlpha Python Programming Internship**. The goal was to build a stock tracker using dictionaries, user input, basic arithmetic, and optional file handling.

## 🚀 Features

- Supports 7 popular stocks: AAPL, TSLA, GOOGL, AMZN, MSFT, NVDA, META
- User inputs stock name and number of shares
- Calculates individual stock value and total portfolio value
- Displays a clean portfolio summary table
- Optional: Save portfolio result to a `.txt` file

## 🧠 Concepts Used

- Dictionaries
- Input/Output
- Basic Arithmetic
- File Handling (optional save feature)
- Loops and Conditionals

## ▶️ How to Run

1. Make sure Python 3 is installed on your system.
2. Clone this repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/CodeAlpha_StockPortfolioTracker
   cd CodeAlpha_StockPortfolioTracker
   ```
3. Run the script:
   ```bash
   python task2_stock_tracker.py
   ```

## 💹 Available Stocks & Prices

| Stock  | Price (USD) |
|--------|-------------|
| AAPL   | $180        |
| TSLA   | $250        |
| GOOGL  | $175        |
| AMZN   | $200        |
| MSFT   | $415        |
| NVDA   | $870        |
| META   | $500        |

## 🖥️ Sample Output

```
=== Stock Portfolio Tracker ===
Available stocks: ['AAPL', 'TSLA', 'GOOGL', 'AMZN', 'MSFT', 'NVDA', 'META']

Enter stock name (or 'done' to finish): AAPL
How many shares of AAPL? 10
Added AAPL x10

--- Your Portfolio ---
AAPL | Qty: 10 | Price: $180 | Value: $1800
----------------------
Total Investment: $1800
```

## 📁 Project Structure

```
CodeAlpha_StockPortfolioTracker/
│
├── task2_stock_tracker.py   # Main tracker script
├── portfolio_result.txt     # Generated on save (optional)
└── README.md                # Project documentation
```

## 🏢 Internship

**Organization:** [CodeAlpha](https://www.codealpha.tech)  
**Domain:** Python Programming  
**Task:** Task 2 — Stock Portfolio Tracker

---

> Made with ❤️ using Python during the CodeAlpha Internship Program.
