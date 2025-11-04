"""
Unit tests for the Sales Application.
"""
import unittest
from product import Product
from sale import Sale, SaleItem


class TestProduct(unittest.TestCase):
    """Test cases for Product class."""
    
    def test_product_creation(self):
        """Test creating a product."""
        product = Product("Test Item", 10.99, 5)
        self.assertEqual(product.name, "Test Item")
        self.assertEqual(product.price, 10.99)
        self.assertEqual(product.quantity, 5)
    
    def test_product_invalid_name(self):
        """Test product with invalid name."""
        with self.assertRaises(ValueError):
            Product("", 10.99, 5)
    
    def test_product_negative_price(self):
        """Test product with negative price."""
        with self.assertRaises(ValueError):
            Product("Item", -10, 5)
    
    def test_product_negative_quantity(self):
        """Test product with negative quantity."""
        with self.assertRaises(ValueError):
            Product("Item", 10.99, -5)
    
    def test_add_stock(self):
        """Test adding stock to product."""
        product = Product("Item", 10.99, 5)
        product.add_stock(3)
        self.assertEqual(product.quantity, 8)
    
    def test_remove_stock(self):
        """Test removing stock from product."""
        product = Product("Item", 10.99, 5)
        product.remove_stock(2)
        self.assertEqual(product.quantity, 3)
    
    def test_remove_stock_insufficient(self):
        """Test removing more stock than available."""
        product = Product("Item", 10.99, 5)
        with self.assertRaises(ValueError):
            product.remove_stock(10)
    
    def test_is_available(self):
        """Test checking product availability."""
        product = Product("Item", 10.99, 5)
        self.assertTrue(product.is_available(3))
        self.assertTrue(product.is_available(5))
        self.assertFalse(product.is_available(6))


class TestSaleItem(unittest.TestCase):
    """Test cases for SaleItem class."""
    
    def test_sale_item_creation(self):
        """Test creating a sale item."""
        product = Product("Item", 10.99, 5)
        sale_item = SaleItem(product, 2)
        self.assertEqual(sale_item.product, product)
        self.assertEqual(sale_item.quantity, 2)
        self.assertEqual(sale_item.unit_price, 10.99)
    
    def test_sale_item_total(self):
        """Test calculating sale item total."""
        product = Product("Item", 10.99, 5)
        sale_item = SaleItem(product, 3)
        self.assertAlmostEqual(sale_item.get_total(), 32.97, places=2)
    
    def test_sale_item_invalid_quantity(self):
        """Test creating sale item with invalid quantity."""
        product = Product("Item", 10.99, 5)
        with self.assertRaises(ValueError):
            SaleItem(product, 0)


class TestSale(unittest.TestCase):
    """Test cases for Sale class."""
    
    def test_sale_creation(self):
        """Test creating a sale."""
        sale = Sale()
        self.assertEqual(len(sale.items), 0)
        self.assertIsNotNone(sale.timestamp)
    
    def test_add_item_to_sale(self):
        """Test adding item to sale."""
        product = Product("Item", 10.99, 5)
        sale = Sale()
        sale.add_item(product, 2)
        
        self.assertEqual(len(sale.items), 1)
        self.assertEqual(product.quantity, 3)  # Stock reduced
    
    def test_add_item_insufficient_stock(self):
        """Test adding item with insufficient stock."""
        product = Product("Item", 10.99, 5)
        sale = Sale()
        
        with self.assertRaises(ValueError):
            sale.add_item(product, 10)
    
    def test_sale_subtotal(self):
        """Test calculating sale subtotal."""
        product1 = Product("Item1", 10.00, 10)
        product2 = Product("Item2", 20.00, 10)
        
        sale = Sale()
        sale.add_item(product1, 2)  # 20.00
        sale.add_item(product2, 3)  # 60.00
        
        self.assertAlmostEqual(sale.get_subtotal(), 80.00, places=2)
    
    def test_sale_tax(self):
        """Test calculating sale tax."""
        product = Product("Item", 100.00, 10)
        sale = Sale()
        sale.add_item(product, 1)
        
        # 8% tax on $100
        self.assertAlmostEqual(sale.get_tax(), 8.00, places=2)
    
    def test_sale_total(self):
        """Test calculating sale total."""
        product = Product("Item", 100.00, 10)
        sale = Sale()
        sale.add_item(product, 1)
        
        # $100 + 8% tax = $108
        self.assertAlmostEqual(sale.get_total(), 108.00, places=2)
    
    def test_multiple_items(self):
        """Test sale with multiple items."""
        product1 = Product("Item1", 50.00, 10)
        product2 = Product("Item2", 30.00, 10)
        product3 = Product("Item3", 20.00, 10)
        
        sale = Sale()
        sale.add_item(product1, 2)  # 100.00
        sale.add_item(product2, 1)  # 30.00
        sale.add_item(product3, 3)  # 60.00
        
        # Subtotal: $190.00
        # Tax (8%): $15.20
        # Total: $205.20
        self.assertAlmostEqual(sale.get_subtotal(), 190.00, places=2)
        self.assertAlmostEqual(sale.get_tax(), 15.20, places=2)
        self.assertAlmostEqual(sale.get_total(), 205.20, places=2)


if __name__ == '__main__':
    unittest.main()
