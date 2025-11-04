# Sales Application

A Python-based sales management application for tracking products, processing sales transactions, and managing inventory.

## Features

- **Product Management**: Create and manage products with names, prices, and inventory quantities
- **Sales Processing**: Record sales transactions with multiple items
- **Inventory Tracking**: Automatically update inventory when sales are processed
- **Tax Calculation**: Calculate taxes on sales (default 8% tax rate)
- **Error Handling**: Validate stock availability and prevent invalid transactions

## Project Structure

```
Sales-application/
├── product.py       # Product class for managing items
├── sale.py          # Sale and SaleItem classes for transactions
├── main.py          # Main application demonstrating functionality
├── requirements.txt # Python dependencies (none required)
└── README.md        # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/IRam4242/Sales-application.git
cd Sales-application
```

2. No additional dependencies are required - the application uses only Python standard library.

## Usage

### Running the Demo Application

```bash
python3 main.py
```

This will run a demonstration of the sales application showing:
- Product creation and inventory management
- Processing multiple sales transactions
- Automatic inventory updates
- Tax calculations
- Error handling for insufficient stock

### Using the Classes in Your Code

#### Creating Products

```python
from product import Product

# Create a product with name, price, and initial quantity
laptop = Product("Laptop", 999.99, 10)
mouse = Product("Wireless Mouse", 29.99, 50)

# Add stock
laptop.add_stock(5)

# Check availability
if laptop.is_available(3):
    print("Product is available")
```

#### Processing Sales

```python
from sale import Sale
from product import Product

# Create products
laptop = Product("Laptop", 999.99, 10)
mouse = Product("Wireless Mouse", 29.99, 50)

# Create a sale
sale = Sale()

# Add items to the sale
sale.add_item(laptop, 2)  # Sell 2 laptops
sale.add_item(mouse, 3)   # Sell 3 mice

# Get sale information
print(f"Subtotal: ${sale.get_subtotal():.2f}")
print(f"Tax: ${sale.get_tax():.2f}")
print(f"Total: ${sale.get_total():.2f}")

# Print complete receipt
print(sale)
```

## API Reference

### Product Class

**Constructor**: `Product(name, price, quantity=0)`
- `name` (str): Product name
- `price` (float): Product price (must be non-negative)
- `quantity` (int): Initial stock quantity (default: 0)

**Methods**:
- `is_available(quantity=1)`: Check if requested quantity is in stock
- `add_stock(quantity)`: Add stock to inventory
- `remove_stock(quantity)`: Remove stock from inventory

### Sale Class

**Constructor**: `Sale()`
- Creates a new sale with timestamp

**Methods**:
- `add_item(product, quantity)`: Add item to sale and update inventory
- `get_subtotal()`: Get sum of all items before tax
- `get_tax(tax_rate=0.08)`: Calculate tax (default 8%)
- `get_total(tax_rate=0.08)`: Get total including tax

### SaleItem Class

**Constructor**: `SaleItem(product, quantity)`
- `product`: Product object
- `quantity` (int): Quantity sold

**Methods**:
- `get_total()`: Calculate total price for this item

## Example Output

```
Welcome to the Sales Application
============================================================

Available Products:
------------------------------------------------------------
Laptop - $999.99 (Stock: 10)
Wireless Mouse - $29.99 (Stock: 50)
Mechanical Keyboard - $79.99 (Stock: 30)

Processing a sale...

Sale at 2025-11-04 23:04:37
--------------------------------------------------
Laptop x 2 @ $999.99 = $1999.98
Wireless Mouse x 3 @ $29.99 = $89.97
--------------------------------------------------
Subtotal: $2169.94
Tax (8%): $173.60
Total: $2343.54
```

## Error Handling

The application includes validation and error handling:

- Products cannot have negative prices or quantities
- Sales cannot process more items than available in stock
- Product names must be non-empty strings
- Sale quantities must be positive

Example:
```python
try:
    sale.add_item(laptop, 100)  # More than available
except ValueError as e:
    print(f"Error: {e}")  # "Insufficient stock for Laptop. Available: 10"
```

## Requirements

- Python 3.6 or higher
- No external dependencies

## License

This project is open source and available for educational purposes.