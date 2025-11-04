"""
Main sales application demonstrating the functionality.
"""
from product import Product
from sale import Sale


def main():
    """Main function to demonstrate sales application."""
    print("=" * 60)
    print("Welcome to the Sales Application")
    print("=" * 60)
    print()
    
    # Create some products
    print("Creating products...")
    laptop = Product("Laptop", 999.99, 10)
    mouse = Product("Wireless Mouse", 29.99, 50)
    keyboard = Product("Mechanical Keyboard", 79.99, 30)
    monitor = Product("24-inch Monitor", 199.99, 20)
    
    products = [laptop, mouse, keyboard, monitor]
    
    print("\nAvailable Products:")
    print("-" * 60)
    for product in products:
        print(product)
    print()
    
    # Create a sale
    print("Processing a sale...")
    sale1 = Sale()
    
    try:
        sale1.add_item(laptop, 2)
        sale1.add_item(mouse, 3)
        sale1.add_item(keyboard, 1)
        
        print("\n" + str(sale1))
        print()
        
        # Show updated inventory
        print("\nUpdated Inventory:")
        print("-" * 60)
        for product in products:
            print(product)
        print()
        
    except ValueError as e:
        print(f"Error: {e}")
    
    # Create another sale
    print("\nProcessing another sale...")
    sale2 = Sale()
    
    try:
        sale2.add_item(monitor, 1)
        sale2.add_item(mouse, 2)
        
        print("\n" + str(sale2))
        print()
        
        # Show final inventory
        print("\nFinal Inventory:")
        print("-" * 60)
        for product in products:
            print(product)
        print()
        
    except ValueError as e:
        print(f"Error: {e}")
    
    # Demonstrate error handling
    print("\nDemonstrating error handling...")
    print("-" * 60)
    sale3 = Sale()
    
    try:
        print("Attempting to sell 100 laptops (only 8 available)...")
        sale3.add_item(laptop, 100)
    except ValueError as e:
        print(f"Error caught: {e}")
    
    print()
    print("=" * 60)
    print("Sales Application Demo Complete")
    print("=" * 60)


if __name__ == "__main__":
    main()
