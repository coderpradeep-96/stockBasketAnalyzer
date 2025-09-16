import json
import os
from typing import Dict, List
from .stock import Stock

class Basket:
    """
    Represents a basket of stocks with their corresponding weights.
    """
    def __init__(self, name: str):
        """
        Initializes a Basket object.

        Args:
            name (str): The name of the basket.
        """
        if not name or not isinstance(name, str):
            raise ValueError("Basket name must be a non-empty string.")
        self.name = name
        self._stocks: Dict[Stock, float] = {}

    def add_stock(self, stock: Stock):
        """
        Adds a stock to the basket with an initial weight of 0.
        If the stock already exists, this method does nothing.
        """
        if not isinstance(stock, Stock):
            raise TypeError("Only Stock objects can be added to the basket.")
        if stock not in self._stocks:
            self._stocks[stock] = 0.0

    def remove_stock(self, stock: Stock):
        """
        Removes a stock from the basket.
        Raises a ValueError if the stock is not in the basket.
        """
        if stock not in self._stocks:
            raise ValueError(f"Stock {stock.symbol} not found in the basket.")
        del self._stocks[stock]

    def set_custom_weights(self, weights: Dict[Stock, float]):
        """
        Sets custom weights for stocks in the basket.

        Args:
            weights (Dict[Stock, float]): A dictionary mapping Stock objects to their weights.

        Raises:
            ValueError: If the weights do not sum to 1.0 or if a stock in the weights
                        dictionary is not in the basket.
        """
        if not all(isinstance(s, Stock) for s in weights.keys()):
            raise TypeError("All keys in the weights dictionary must be Stock objects.")

        # Check if all stocks in weights are in the basket
        for stock in weights.keys():
            if stock not in self._stocks:
                raise ValueError(f"Stock {stock.symbol} is not in the basket.")

        total_weight = sum(weights.values())
        # Use a tolerance for floating point comparison
        if not (1.0 - 1e-9 <= total_weight <= 1.0 + 1e-9):
             raise ValueError(f"The sum of weights must be close to 1.0, but it is {total_weight}.")

        # First, set all current stock weights to 0
        for stock in self._stocks:
            self._stocks[stock] = 0.0

        # Then, update with the new weights
        for stock, weight in weights.items():
            self._stocks[stock] = weight

    def set_equal_weights(self):
        """
        Assigns equal weights to all stocks currently in the basket.
        Raises a ValueError if the basket is empty.
        """
        if not self._stocks:
            raise ValueError("Cannot set equal weights for an empty basket.")

        num_stocks = len(self._stocks)
        equal_weight = 1.0 / num_stocks
        for stock in self._stocks:
            self._stocks[stock] = equal_weight

    @property
    def stocks(self) -> List[Stock]:
        """Returns a list of stocks in the basket."""
        return list(self._stocks.keys())

    @property
    def weights(self) -> Dict[Stock, float]:
        """Returns the dictionary of stocks and their weights."""
        return self._stocks.copy()

    def to_dict(self) -> Dict:
        """Converts the basket to a dictionary for serialization."""
        return {
            "name": self.name,
            "stocks": [
                {
                    "symbol": stock.symbol,
                    "exchange": stock.exchange,
                    "weight": weight,
                }
                for stock, weight in self._stocks.items()
            ],
        }

    def save(self, directory: str = "data"):
        """
        Saves the basket to a JSON file in the specified directory.
        The filename will be f"{self.name}.json".
        """
        if not os.path.exists(directory):
            os.makedirs(directory)

        filepath = os.path.join(directory, f"{self.name}.json")
        with open(filepath, "w") as f:
            json.dump(self.to_dict(), f, indent=4)

    @classmethod
    def from_dict(cls, data: Dict) -> "Basket":
        """Creates a Basket object from a dictionary."""
        basket = cls(name=data["name"])
        for stock_data in data["stocks"]:
            stock = Stock(symbol=stock_data["symbol"], exchange=stock_data["exchange"])
            basket.add_stock(stock)
            # Directly set the weight
            basket._stocks[stock] = stock_data["weight"]
        return basket

    @classmethod
    def load(cls, filepath: str) -> "Basket":
        """
        Loads a basket from a JSON file.
        """
        with open(filepath, "r") as f:
            data = json.load(f)
        return cls.from_dict(data)

    def __repr__(self) -> str:
        """
        Returns a string representation of the Basket object.
        """
        return f"Basket(name='{self.name}', stocks_count={len(self._stocks)})"
