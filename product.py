"""
Product class for managing items in the sales application.
"""

class Product:
    """Represents a product with name, price, and quantity."""
    
    def __init__(self, name, price, quantity=0):
        """
        Initialize a Product.
        
        Args:
            name (str): Product name
            price (float): Product price
            quantity (int): Available quantity (default: 0)
        """
        if not name or not isinstance(name, str):
            raise ValueError("Product name must be a non-empty string")
        if price < 0:
            raise ValueError("Product price cannot be negative")
        if quantity < 0:
            raise ValueError("Product quantity cannot be negative")
            
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def __str__(self):
        """String representation of the product."""
        return f"{self.name} - ${self.price:.2f} (Stock: {self.quantity})"
    
    def __repr__(self):
        """Detailed representation of the product."""
        return f"Product(name='{self.name}', price={self.price}, quantity={self.quantity})"
    
    def is_available(self, quantity=1):
        """Check if the requested quantity is available."""
        return self.quantity >= quantity
    
    def add_stock(self, quantity):
        """Add stock to the product."""
        if quantity < 0:
            raise ValueError("Cannot add negative quantity")
        self.quantity += quantity
    
    def remove_stock(self, quantity):
        """Remove stock from the product."""
        if quantity < 0:
            raise ValueError("Cannot remove negative quantity")
        if not self.is_available(quantity):
            raise ValueError(f"Insufficient stock. Available: {self.quantity}, Requested: {quantity}")
        self.quantity -= quantity
