import csv

STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 320, "AMZN": 130}


def get_portfolio():
    portfolio = {}
    print("Available stocks:", ", ".join(STOCK_PRICES))

    while True:
        name = input("\nStock name (or 'done' to finish): ").strip().upper()
        if name == "DONE":
            return portfolio
        if name not in STOCK_PRICES:
            print("Stock not found.")
            continue

        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be more than 0.")
            continue

        portfolio[name] = portfolio.get(name, 0) + quantity


def show_portfolio(portfolio):
    total = 0
    print("\nStock  Qty  Price  Value")
    for name, quantity in portfolio.items():
        price = STOCK_PRICES[name]
        value = price * quantity
        total += value
        print(f"{name:<6} {quantity:<4} {price:<6} {value}")
    print("\nTotal investment:", total)
    return total


def save_to_csv(portfolio, total):
    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        for name, quantity in portfolio.items():
            price = STOCK_PRICES[name]
            writer.writerow([name, quantity, price, price * quantity])
        writer.writerow(["Total", "", "", total])
    print("Saved to portfolio.csv")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return
    total = show_portfolio(portfolio)
    if input("\nSave to CSV? (y/n): ").strip().lower() == "y":
        save_to_csv(portfolio, total)


if __name__ == "__main__":
    main()
