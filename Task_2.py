# Stock Portfolio Tracker

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "MSFT": 310
}

portfolio = {}

# User input for stocks and quantities
print("Available stocks:", ", ".join(stock_prices.keys()))
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock not in stock_prices:
        print("Stock not available. Try again.")
        continue
    try:
        qty = int(input(f"Enter quantity for {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + qty
    except ValueError:
        print("Invalid input. Enter a number.")

# Calculate total investment
print("\nYour Portfolio:")
total_value = 0
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    print(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}")
    total_value += value

print("\nTotal Investment Value:", total_value)

# Optionally save to file
save = input("Do you want to save the result to a file? (yes/no): ").lower()
if save == 'yes':
    with open("portfolio.txt", "w") as f:
        f.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            value = qty * stock_prices[stock]
            f.write(f"{stock}: {qty} shares x ${stock_prices[stock]} = ${value}\n")
        f.write(f"\nTotal Investment Value: {total_value}\n")
    print("Portfolio saved to portfolio.txt")