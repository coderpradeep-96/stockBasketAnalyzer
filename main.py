from src.basket.stock import Stock
from src.basket.basket import Basket

def main():
    """
    A simple script to demonstrate the basket functionality.
    """
    # 1. Create a new basket
    my_basket = Basket(name="My Tech Basket")
    print(f"Created basket: {my_basket.name}")

    # 2. Create some stocks
    apple = Stock(symbol="AAPL", exchange="NASDAQ")
    google = Stock(symbol="GOOGL", exchange="NASDAQ")
    microsoft = Stock(symbol="MSFT", exchange="NASDAQ")

    # 3. Add stocks to the basket
    my_basket.add_stock(apple)
    my_basket.add_stock(google)
    my_basket.add_stock(microsoft)
    print(f"Added stocks to the basket: {[s.symbol for s in my_basket.stocks]}")

    # 4. Set equal weights
    my_basket.set_equal_weights()
    print("Set equal weights:")
    for stock, weight in my_basket.weights.items():
        print(f"  - {stock.symbol}: {weight:.2f}")

    # 5. Save the basket to a file
    my_basket.save()
    print(f"Basket saved to data/{my_basket.name}.json")

    # 6. Load the basket from the file
    loaded_basket = Basket.load(f"data/{my_basket.name}.json")
    print(f"\nLoaded basket: {loaded_basket.name}")
    print("Weights of loaded basket:")
    for stock, weight in loaded_basket.weights.items():
        print(f"  - {stock.symbol}: {weight:.2f}")

    # 7. Demonstrate custom weights
    custom_weights_basket = Basket(name="My Custom Basket")
    custom_weights_basket.add_stock(apple)
    custom_weights_basket.add_stock(google)

    weights = {
        apple: 0.7,
        google: 0.3
    }
    custom_weights_basket.set_custom_weights(weights)
    print("\nDemonstrating custom weights:")
    for stock, weight in custom_weights_basket.weights.items():
        print(f"  - {stock.symbol}: {weight:.2f}")

    custom_weights_basket.save()
    print(f"Custom basket saved to data/{custom_weights_basket.name}.json")


if __name__ == "__main__":
    main()
