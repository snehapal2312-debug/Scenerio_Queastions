class Product:
    def __init__(self, product_id, product_name, price):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.category = self.categorize_product()

    def categorize_product(self):
        if self.price >= 1000:
            return "Expensive"
        else:
            return "Affordable"

    def display(self):
        print(f"Product ID   : {self.product_id}")
        print(f"Product Name : {self.product_name}")
        print(f"Price        : ₹{self.price}")
        print(f"Category     : {self.category}")
        print("-" * 35)


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_products(self):
        print("\nAll Product Details")
        print("=" * 35)

        for product in self.products:
            product.display()


# Create Inventory object
inventory = Inventory()

# Create Product objects
product1 = Product(101, "Laptop", 55000)
product2 = Product(102, "Keyboard", 800)
product3 = Product(103, "Mobile Phone", 25000)
product4 = Product(104, "Mouse", 500)

# Add products to inventory
inventory.add_product(product1)
inventory.add_product(product2)
inventory.add_product(product3)
inventory.add_product(product4)

# Display all products
inventory.display_products()