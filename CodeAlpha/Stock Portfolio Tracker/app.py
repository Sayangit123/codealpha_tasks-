stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 320,
    "AMZN": 200
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

number = int(input("How many stocks do you want to add?: "))

for i in range(number):

    stock_name = input("Enter stock name: ").upper()

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        portfolio[stock_name] = quantity

    else:
        print("Stock not found")

print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]

    value = price * quantity

    total_investment += value

    print(stock, "=", quantity, "shares ×", price, "=", value)

print("\nTotal Investment Value = $", total_investment)

# Save total investment in txt file

file = open("investment_value.txt", "w")

file.write("Total Investment Value = $" + str(total_investment))

file.close()

print("Total investment saved in investment_value.txt")