"""
Sale class for managing sales transactions.
"""
from datetime import datetime

class SaleItem:
    """Represents a single item in a sale."""
    
    def __init__(self, product, quantity):
        """
        Initialize a SaleItem.
        
        Args:
            product: Product object
            quantity (int): Quantity sold
        """
        if quantity <= 0:
            raise ValueError("Sale quantity must be positive")
        
        self.product = product
        self.quantity = quantity
        self.unit_price = product.price
    
    def get_total(self):
        """Calculate total price for this item."""
        return self.unit_price * self.quantity
    
    def __str__(self):
        """String representation of the sale item."""
        return f"{self.product.name} x {self.quantity} @ ${self.unit_price:.2f} = ${self.get_total():.2f}"


class Sale:
    """Represents a complete sale transaction."""
    
    def __init__(self):
        """Initialize a new sale."""
        self.items = []
        self.timestamp = datetime.now()
    
    def add_item(self, product, quantity):
        """
        Add an item to the sale.
        
        Args:
            product: Product object
            quantity (int): Quantity to sell
        """
        if not product.is_available(quantity):
            raise ValueError(f"Insufficient stock for {product.name}. Available: {product.quantity}")
        
        sale_item = SaleItem(product, quantity)
        self.items.append(sale_item)
        product.remove_stock(quantity)
    
    def get_subtotal(self):
        """Calculate subtotal of all items."""
        return sum(item.get_total() for item in self.items)
    
    def get_tax(self, tax_rate=0.08):
        """Calculate tax on the sale."""
        return self.get_subtotal() * tax_rate
    
    def get_total(self, tax_rate=0.08):
        """Calculate total including tax."""
        return self.get_subtotal() + self.get_tax(tax_rate)
    
    def __str__(self):
        """String representation of the sale."""
        lines = [f"Sale at {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"]
        lines.append("-" * 50)
        
        for item in self.items:
            lines.append(str(item))
        
        lines.append("-" * 50)
        lines.append(f"Subtotal: ${self.get_subtotal():.2f}")
        lines.append(f"Tax (8%): ${self.get_tax():.2f}")
        lines.append(f"Total: ${self.get_total():.2f}")
        
        return "\n".join(lines)
