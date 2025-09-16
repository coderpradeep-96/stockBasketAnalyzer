import unittest
import os
import json
import tempfile
import sys

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.basket.stock import Stock
from src.basket.basket import Basket

class TestBasket(unittest.TestCase):

    def setUp(self):
        self.stock1 = Stock("AAPL", "NASDAQ")
        self.stock2 = Stock("GOOGL", "NASDAQ")
        self.stock3 = Stock("MSFT", "NASDAQ")
        self.basket = Basket("Test Basket")
        self.basket.add_stock(self.stock1)
        self.basket.add_stock(self.stock2)

    def test_basket_creation(self):
        self.assertEqual(self.basket.name, "Test Basket")
        self.assertEqual(len(self.basket.stocks), 2)

    def test_add_stock(self):
        self.basket.add_stock(self.stock3)
        self.assertIn(self.stock3, self.basket.stocks)
        # Test adding a duplicate stock
        self.basket.add_stock(self.stock1)
        self.assertEqual(len(self.basket.stocks), 3)

    def test_remove_stock(self):
        self.basket.remove_stock(self.stock1)
        self.assertNotIn(self.stock1, self.basket.stocks)
        self.assertEqual(len(self.basket.stocks), 1)
        with self.assertRaises(ValueError):
            self.basket.remove_stock(self.stock3) # Stock not in basket

    def test_set_equal_weights(self):
        self.basket.set_equal_weights()
        weights = self.basket.weights
        self.assertAlmostEqual(weights[self.stock1], 0.5)
        self.assertAlmostEqual(weights[self.stock2], 0.5)

    def test_set_equal_weights_empty_basket(self):
        empty_basket = Basket("Empty")
        with self.assertRaises(ValueError):
            empty_basket.set_equal_weights()

    def test_set_custom_weights(self):
        weights = {self.stock1: 0.7, self.stock2: 0.3}
        self.basket.set_custom_weights(weights)
        self.assertAlmostEqual(self.basket.weights[self.stock1], 0.7)
        self.assertAlmostEqual(self.basket.weights[self.stock2], 0.3)

    def test_set_custom_weights_invalid_sum(self):
        weights = {self.stock1: 0.7, self.stock2: 0.4} # Sums to 1.1
        with self.assertRaises(ValueError):
            self.basket.set_custom_weights(weights)

    def test_set_custom_weights_stock_not_in_basket(self):
        weights = {self.stock1: 0.7, self.stock3: 0.3} # stock3 not in basket
        with self.assertRaises(ValueError):
            self.basket.set_custom_weights(weights)

    def test_save_and_load_basket(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            self.basket.set_equal_weights()
            self.basket.save(directory=tmpdir)

            filepath = os.path.join(tmpdir, f"{self.basket.name}.json")
            self.assertTrue(os.path.exists(filepath))

            loaded_basket = Basket.load(filepath)
            self.assertEqual(self.basket.name, loaded_basket.name)
            self.assertEqual(self.basket.stocks, loaded_basket.stocks)
            self.assertEqual(self.basket.weights, loaded_basket.weights)

if __name__ == '__main__':
    unittest.main()
