class Stock:
    """
    Represents a stock with its symbol and exchange.
    """
    def __init__(self, symbol: str, exchange: str):
        """
        Initializes a Stock object.

        Args:
            symbol (str): The stock symbol (e.g., "RELIANCE").
            exchange (str): The exchange where the stock is listed (e.g., "NSE").
        """
        if not symbol or not isinstance(symbol, str):
            raise ValueError("Stock symbol must be a non-empty string.")
        if not exchange or not isinstance(exchange, str):
            raise ValueError("Exchange must be a non-empty string.")

        self.symbol = symbol.upper()
        self.exchange = exchange.upper()

    def __repr__(self) -> str:
        """
        Returns a string representation of the Stock object.
        """
        return f"Stock(symbol='{self.symbol}', exchange='{self.exchange}')"

    def __eq__(self, other) -> bool:
        """
        Checks if two Stock objects are equal.
        """
        if not isinstance(other, Stock):
            return NotImplemented
        return self.symbol == other.symbol and self.exchange == other.exchange

    def __hash__(self) -> int:
        """
        Returns the hash of the Stock object.
        """
        return hash((self.symbol, self.exchange))
