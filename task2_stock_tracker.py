# Stock Portfolio Tracker - Task 2
# CodeAlpha Python Internship
# user enters stock name and how many shares they have
# program calculates total value using hardcoded prices

# I hardcoded some stock prices as a dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "AMZN": 200,
    "MSFT": 415,
    "NVDA": 870,
    "META": 500
}

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", list(stock_prices.keys()))
print()

portfolio = {}

# keep asking user to enter stocks until they type done
while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Sorry that stock is not available. Try again.")
        continue

    qty = input("How many shares of " + stock + "? ")

    # make sure qty is a number
    if not qty.isdigit():
        print("Please enter a valid number")
        continue

    qty = int(qty)
    portfolio[stock] = qty
    print("Added " + stock + " x" + str(qty))
    print()

if len(portfolio) == 0:
    print("No stocks entered. Exiting.")
else:
    # calculate total
    print("\n--- Your Portfolio ---")
    total = 0
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total = total + value
        print(stock + " | Qty: " + str(qty) + " | Price: $" + str(price) + " | Value: $" + str(value))

    print("----------------------")
    print("Total Investment: $" + str(total))

    # save to file - optional feature
    save = input("\nDo you want to save the result to a file? (yes/no): ").lower()
    if save == "yes":
        file = open("portfolio_result.txt", "w")
        file.write("My Stock Portfolio\n")
        file.write("------------------\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(stock + " - " + str(qty) + " shares = $" + str(value) + "\n")
        file.write("------------------\n")
        file.write("Total: $" + str(total) + "\n")
        file.close()
        print("Saved to portfolio_result.txt")
