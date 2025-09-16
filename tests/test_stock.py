import unittest
import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.basket.stock import Stock

class TestStock(unittest.TestCase):

    def test_stock_creation(self):
        stock = Stock("AAPL", "NASDAQ")
        self.assertEqual(stock.symbol, "AAPL")
        self.assertEqual(stock.exchange, "NASDAQ")

    def test_stock_creation_uppercase(self):
        stock = Stock("aapl", "nasdaq")
        self.assertEqual(stock.symbol, "AAPL")
        self.assertEqual(stock.exchange, "NASDAQ")

    def test_invalid_symbol(self):
        with self.assertRaises(ValueError):
            Stock("", "NASDAQ")
        with self.assertRaises(ValueError):
            Stock(None, "NASDAQ")

    def test_invalid_exchange(self):
        with self.assertRaises(ValueError):
            Stock("AAPL", "")
        with self.assertRaises(ValueError):
            Stock("AAPL", None)

    def test_stock_repr(self):
        stock = Stock("AAPL", "NASDAQ")
        self.assertEqual(repr(stock), "Stock(symbol='AAPL', exchange='NASDAQ')")

    def test_stock_equality(self):
        stock1 = Stock("AAPL", "NASDAQ")
        stock2 = Stock("AAPL", "NASDAQ")
        stock3 = Stock("GOOGL", "NASDAQ")
        self.assertEqual(stock1, stock2)
        self.assertNotEqual(stock1, stock3)
        self.assertNotEqual(stock1, "some_string")

    def test_stock_hash(self):
        stock1 = Stock("AAPL", "NASDAQ")
        stock2 = Stock("AAPL", "NASDAQ")
        stock_set = {stock1, stock2}
        self.assertEqual(len(stock_set), 1)

if __name__ == '__main__':
    unittest.main()
